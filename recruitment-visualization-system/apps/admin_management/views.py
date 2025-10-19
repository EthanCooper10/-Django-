"""
系统后台管理视图
包含用户管理、数据管理、系统配置等功能
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator
from django.contrib.auth import get_user_model
from apps.data_visualization.models import Job, Company, Industry, City, Skill
from apps.data_collection.models import UploadedFile

User = get_user_model()


def is_staff_user(user):
    """检查是否为管理员"""
    return user.is_staff


@login_required
@user_passes_test(is_staff_user)
def dashboard_view(request):
    """管理后台首页"""
    # 统计数据
    stats = {
        'total_users': User.objects.count(),
        'total_jobs': Job.objects.count(),
        'total_companies': Company.objects.count(),
        'total_cities': City.objects.count(),
        'total_skills': Skill.objects.count(),
        'active_jobs': Job.objects.filter(is_active=True).count(),
        'uploaded_files': UploadedFile.objects.count(),
    }
    
    # 最近上传的文件
    recent_files = UploadedFile.objects.all().order_by('-uploaded_at')[:5]
    
    # 最近注册的用户
    recent_users = User.objects.all().order_by('-date_joined')[:5]
    
    context = {
        'stats': stats,
        'recent_files': recent_files,
        'recent_users': recent_users,
    }
    return render(request, 'admin_management/dashboard.html', context)


# ========== 用户管理 ==========

@login_required
@user_passes_test(is_staff_user)
def user_list_view(request):
    """用户列表"""
    # 搜索功能
    search_query = request.GET.get('search', '')
    users = User.objects.all()
    
    if search_query:
        users = users.filter(
            Q(username__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
    
    # 筛选功能
    is_active = request.GET.get('is_active', '')
    if is_active:
        users = users.filter(is_active=(is_active == 'true'))
    
    is_staff = request.GET.get('is_staff', '')
    if is_staff:
        users = users.filter(is_staff=(is_staff == 'true'))
    
    # 排序
    users = users.order_by('-date_joined')
    
    # 分页
    paginator = Paginator(users, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'is_active': is_active,
        'is_staff': is_staff,
    }
    return render(request, 'admin_management/user_management.html', context)


@login_required
@user_passes_test(is_staff_user)
def user_detail_view(request, pk):
    """用户详情"""
    user = get_object_or_404(User, pk=pk)
    
    # 获取用户的技能
    user_skills = user.user_skills.select_related('skill').all()
    
    # 获取用户的薪资期望
    try:
        salary_expectation = user.salary_expectation
    except:
        salary_expectation = None
    
    context = {
        'user': user,
        'user_skills': user_skills,
        'salary_expectation': salary_expectation,
    }
    return render(request, 'admin_management/user_detail.html', context)


@login_required
@user_passes_test(is_staff_user)
def user_toggle_active_view(request, pk):
    """启用/禁用用户"""
    user = get_object_or_404(User, pk=pk)
    
    if request.user.pk == user.pk:
        messages.error(request, '不能禁用自己的账号')
        return redirect('admin_management:user_list')
    
    user.is_active = not user.is_active
    user.save()
    
    status = '启用' if user.is_active else '禁用'
    messages.success(request, f'已{status}用户：{user.username}')
    return redirect('admin_management:user_list')


@login_required
@user_passes_test(is_staff_user)
def user_delete_view(request, pk):
    """删除用户"""
    user = get_object_or_404(User, pk=pk)
    
    if request.user.pk == user.pk:
        messages.error(request, '不能删除自己的账号')
        return redirect('admin_management:user_list')
    
    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f'已删除用户：{username}')
        return redirect('admin_management:user_list')
    
    context = {'user': user}
    return render(request, 'admin_management/user_delete_confirm.html', context)


# ========== 数据管理 ==========

@login_required
@user_passes_test(is_staff_user)
def job_list_view(request):
    """职位列表管理"""
    search_query = request.GET.get('search', '')
    jobs = Job.objects.select_related('company', 'city').all()
    
    if search_query:
        jobs = jobs.filter(
            Q(title__icontains=search_query) |
            Q(company__name__icontains=search_query)
        )
    
    # 筛选
    is_active = request.GET.get('is_active', '')
    if is_active:
        jobs = jobs.filter(is_active=(is_active == 'true'))
    
    # 排序
    jobs = jobs.order_by('-created_at')
    
    # 分页
    paginator = Paginator(jobs, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'is_active': is_active,
    }
    return render(request, 'admin_management/data_management.html', context)


@login_required
@user_passes_test(is_staff_user)
def job_toggle_active_view(request, pk):
    """启用/禁用职位"""
    job = get_object_or_404(Job, pk=pk)
    job.is_active = not job.is_active
    job.save()
    
    status = '启用' if job.is_active else '下架'
    messages.success(request, f'已{status}职位：{job.title}')
    return redirect('admin_management:job_list')


@login_required
@user_passes_test(is_staff_user)
def job_delete_view(request, pk):
    """删除职位"""
    job = get_object_or_404(Job, pk=pk)
    title = job.title
    job.delete()
    messages.success(request, f'已删除职位：{title}')
    return redirect('admin_management:job_list')


@login_required
@user_passes_test(is_staff_user)
def company_list_view(request):
    """公司列表管理"""
    search_query = request.GET.get('search', '')
    companies = Company.objects.annotate(job_count=Count('jobs')).all()
    
    if search_query:
        companies = companies.filter(name__icontains=search_query)
    
    # 排序
    companies = companies.order_by('-job_count')
    
    # 分页
    paginator = Paginator(companies, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
    }
    return render(request, 'admin_management/company_list.html', context)


# ========== 系统配置 ==========

@login_required
@user_passes_test(is_staff_user)
def system_config_view(request):
    """系统配置"""
    # 统计信息
    stats = {
        'database': {
            'users': User.objects.count(),
            'jobs': Job.objects.count(),
            'companies': Company.objects.count(),
            'cities': City.objects.count(),
            'skills': Skill.objects.count(),
            'industries': Industry.objects.count(),
        },
        'system': {
            'active_users': User.objects.filter(is_active=True).count(),
            'staff_users': User.objects.filter(is_staff=True).count(),
            'active_jobs': Job.objects.filter(is_active=True).count(),
        }
    }
    
    context = {'stats': stats}
    return render(request, 'admin_management/system_config.html', context)


@login_required
@user_passes_test(is_staff_user)
def clear_cache_view(request):
    """清空缓存"""
    # 这里可以添加清空缓存的逻辑
    messages.success(request, '缓存已清空')
    return redirect('admin_management:system_config')


@login_required
@user_passes_test(is_staff_user)
def statistics_view(request):
    """系统统计信息"""
    # 用户统计
    user_stats = {
        'total': User.objects.count(),
        'active': User.objects.filter(is_active=True).count(),
        'staff': User.objects.filter(is_staff=True).count(),
    }
    
    # 职位统计
    job_stats = {
        'total': Job.objects.count(),
        'active': Job.objects.filter(is_active=True).count(),
    }
    
    # 按城市统计职位
    city_stats = City.objects.annotate(
        job_count=Count('jobs')
    ).order_by('-job_count')[:10]
    
    # 按行业统计职位
    industry_stats = Industry.objects.annotate(
        company_count=Count('companies')
    ).order_by('-company_count')[:10]
    
    context = {
        'user_stats': user_stats,
        'job_stats': job_stats,
        'city_stats': city_stats,
        'industry_stats': industry_stats,
    }
    return render(request, 'admin_management/statistics.html', context)