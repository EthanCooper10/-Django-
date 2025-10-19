"""
数据采集处理视图
包含文件上传、数据验证、数据清洗和数据导入功能
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from django.db import transaction
from .models import UploadedFile, DataCleaningLog
from .parsers import FileParser, DataCleaner, DataMapper
from .validators import validate_file_extension, validate_file_size, DataValidator
import os


def is_staff_user(user):
    """检查是否为管理员"""
    return user.is_staff


@login_required
@user_passes_test(is_staff_user)
def upload_view(request):
    """文件上传视图"""
    if request.method == 'POST':
        # 获取上传的文件
        uploaded_file = request.FILES.get('file')
        
        if not uploaded_file:
            messages.error(request, '请选择要上传的文件')
            return redirect('data_collection:upload')
        
        # 验证文件
        try:
            validate_file_extension(uploaded_file)
            validate_file_size(uploaded_file, max_size_mb=10)
        except Exception as e:
            messages.error(request, str(e))
            return redirect('data_collection:upload')
        
        # 确定文件类型
        file_name = uploaded_file.name.lower()
        if file_name.endswith('.csv'):
            file_type = 'csv'
        elif file_name.endswith(('.xlsx', '.xls')):
            file_type = 'excel'
        else:
            messages.error(request, '不支持的文件格式')
            return redirect('data_collection:upload')
        
        # 保存文件记录
        file_record = UploadedFile.objects.create(
            user=request.user,
            file=uploaded_file,
            file_type=file_type,
            original_name=uploaded_file.name,
            file_size=uploaded_file.size,
            status='pending'
        )
        
        messages.success(request, f'文件上传成功：{uploaded_file.name}')
        return redirect('data_collection:validate', pk=file_record.pk)
    
    # GET请求 - 显示上传表单
    uploaded_files = UploadedFile.objects.filter(user=request.user).order_by('-uploaded_at')[:10]
    
    return render(request, 'data_collection/upload.html', {
        'uploaded_files': uploaded_files
    })


@login_required
@user_passes_test(is_staff_user)
def validate_view(request, pk):
    """数据验证视图"""
    file_record = get_object_or_404(UploadedFile, pk=pk, user=request.user)
    
    if file_record.status != 'pending':
        messages.warning(request, '该文件已经处理过了')
        return redirect('data_collection:upload')
    
    # 解析文件
    file_path = file_record.file.path
    parser = FileParser(file_path, file_record.file_type)
    success, result = parser.parse()
    
    if not success:
        file_record.status = 'failed'
        file_record.error_message = f'文件解析失败：{result}'
        file_record.save()
        messages.error(request, file_record.error_message)
        return redirect('data_collection:upload')
    
    df = result
    file_record.total_rows = len(df)
    
    # 验证数据
    validator = DataValidator(df)
    is_valid, errors = validator.validate_all()
    
    if not is_valid:
        file_record.status = 'failed'
        file_record.error_message = '\n'.join(errors[:10])  # 只保存前10条错误
        file_record.error_rows = len(errors)
        file_record.save()
        
        context = {
            'file_record': file_record,
            'errors': errors[:50],  # 显示前50条错误
            'total_errors': len(errors)
        }
        return render(request, 'data_collection/validate_error.html', context)
    
    # 验证通过
    file_record.valid_rows = len(df)
    file_record.error_rows = 0
    file_record.save()
    
    messages.success(request, f'数据验证通过，共{len(df)}条有效记录')
    return redirect('data_collection:clean', pk=file_record.pk)


@login_required
@user_passes_test(is_staff_user)
def clean_view(request, pk):
    """数据清洗视图"""
    file_record = get_object_or_404(UploadedFile, pk=pk, user=request.user)
    
    if request.method == 'POST':
        # 执行数据清洗
        file_path = file_record.file.path
        parser = FileParser(file_path, file_record.file_type)
        success, result = parser.parse()
        
        if not success:
            messages.error(request, f'文件解析失败：{result}')
            return redirect('data_collection:upload')
        
        df = result
        
        # 清洗数据
        cleaner = DataCleaner(df)
        cleaned_df, cleaning_logs = cleaner.clean_all()
        
        # 保存清洗日志
        for log in cleaning_logs:
            DataCleaningLog.objects.create(
                uploaded_file=file_record,
                action=log['action'],
                description=log['description'],
                affected_rows=log['affected_rows']
            )
        
        # 更新文件记录
        file_record.valid_rows = len(cleaned_df)
        file_record.status = 'processing'
        file_record.save()
        
        # 临时保存清洗后的数据
        cleaned_file_path = file_path.replace('.csv', '_cleaned.csv').replace('.xlsx', '_cleaned.csv')
        cleaned_df.to_csv(cleaned_file_path, index=False, encoding='utf-8-sig')
        
        messages.success(request, f'数据清洗完成，清洗后有效记录：{len(cleaned_df)}条')
        return redirect('data_collection:import_data', pk=file_record.pk)
    
    # GET请求 - 显示清洗预览
    file_path = file_record.file.path
    parser = FileParser(file_path, file_record.file_type)
    success, result = parser.parse()
    
    if not success:
        messages.error(request, f'文件解析失败：{result}')
        return redirect('data_collection:upload')
    
    df = result
    
    # 执行清洗预览
    cleaner = DataCleaner(df)
    cleaned_df, cleaning_logs = cleaner.clean_all()
    
    context = {
        'file_record': file_record,
        'original_count': len(df),
        'cleaned_count': len(cleaned_df),
        'cleaning_logs': cleaning_logs,
        'sample_data': cleaned_df.head(10).to_html(classes='table table-striped', index=False)
    }
    
    return render(request, 'data_collection/data_cleaning.html', context)


@login_required
@user_passes_test(is_staff_user)
def import_data_view(request, pk):
    """数据导入视图"""
    file_record = get_object_or_404(UploadedFile, pk=pk, user=request.user)
    
    if request.method == 'POST':
        try:
            # 读取清洗后的数据
            file_path = file_record.file.path
            cleaned_file_path = file_path.replace('.csv', '_cleaned.csv').replace('.xlsx', '_cleaned.csv')
            
            if os.path.exists(cleaned_file_path):
                parser = FileParser(cleaned_file_path, 'csv')
            else:
                parser = FileParser(file_path, file_record.file_type)
            
            success, result = parser.parse()
            
            if not success:
                raise Exception(f'文件解析失败：{result}')
            
            df = result
            
            # 映射数据
            job_data_list = DataMapper.map_to_job_data(df)
            
            # 导入数据库
            from apps.data_visualization.models import Job, Company, City, Industry, Skill, JobSkill
            
            imported_count = 0
            skipped_count = 0
            
            with transaction.atomic():
                for job_data in job_data_list:
                    try:
                        # 获取或创建公司
                        company, _ = Company.objects.get_or_create(
                            name=job_data['company_name'],
                            defaults={
                                'size': job_data.get('company_size', ''),
                                'financing_stage': job_data.get('financing_stage', '未融资')
                            }
                        )
                        
                        # 获取或创建城市
                        city, _ = City.objects.get_or_create(
                            name=job_data['city_name'],
                            defaults={
                                'province': job_data['city_name'],  # 简化处理
                                'level': '其他'
                            }
                        )
                        
                        # 获取或创建行业
                        industry = None
                        if job_data.get('industry_name'):
                            industry, _ = Industry.objects.get_or_create(
                                name=job_data['industry_name']
                            )
                            if company.industry is None:
                                company.industry = industry
                                company.save()
                        
                        # 创建职位
                        job = Job.objects.create(
                            title=job_data['title'],
                            company=company,
                            city=city,
                            salary_min=job_data['salary_min'],
                            salary_max=job_data['salary_max'],
                            education=job_data['education'],
                            experience=job_data['experience'],
                            description=job_data['description'],
                            requirement=job_data['requirement'],
                            welfare=job_data['welfare'],
                            publish_date=job_data['publish_date'],
                            is_active=True
                        )
                        
                        # 处理技能标签
                        if job_data.get('skills'):
                            skill_names = [s.strip() for s in job_data['skills'].split(',') if s.strip()]
                            for skill_name in skill_names[:10]:  # 限制每个职位最多10个技能
                                skill, _ = Skill.objects.get_or_create(
                                    name=skill_name,
                                    defaults={'category': '其他'}
                                )
                                JobSkill.objects.create(
                                    job=job,
                                    skill=skill,
                                    is_required=True
                                )
                        
                        imported_count += 1
                        
                    except Exception as e:
                        skipped_count += 1
                        print(f"导入失败: {str(e)}")
                        continue
            
            # 更新文件记录
            file_record.status = 'success'
            file_record.valid_rows = imported_count
            file_record.error_rows = skipped_count
            file_record.processed_at = timezone.now()
            file_record.save()
            
            # 清理临时文件
            if os.path.exists(cleaned_file_path):
                os.remove(cleaned_file_path)
            
            messages.success(request, f'数据导入成功！共导入{imported_count}条记录，跳过{skipped_count}条')
            return redirect('data_collection:upload')
            
        except Exception as e:
            file_record.status = 'failed'
            file_record.error_message = str(e)
            file_record.save()
            messages.error(request, f'数据导入失败：{str(e)}')
            return redirect('data_collection:upload')
    
    # GET请求
    context = {
        'file_record': file_record
    }
    return render(request, 'data_collection/import_confirm.html', context)


@login_required
@user_passes_test(is_staff_user)
def file_list_view(request):
    """文件列表视图"""
    files = UploadedFile.objects.all().order_by('-uploaded_at')
    
    context = {
        'files': files
    }
    return render(request, 'data_collection/file_list.html', context)


@login_required
@user_passes_test(is_staff_user)
def file_delete_view(request, pk):
    """删除文件"""
    file_record = get_object_or_404(UploadedFile, pk=pk)
    
    # 删除物理文件
    if file_record.file and os.path.exists(file_record.file.path):
        os.remove(file_record.file.path)
    
    file_name = file_record.original_name
    file_record.delete()
    
    messages.success(request, f'已删除文件：{file_name}')
    return redirect('data_collection:file_list')