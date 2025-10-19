from django.urls import path
from . import views

app_name = 'admin_management'

urlpatterns = [
    # 管理后台首页
    path('', views.dashboard_view, name='dashboard'),
    
    # 用户管理
    path('users/', views.user_list_view, name='user_list'),
    path('users/<int:pk>/', views.user_detail_view, name='user_detail'),
    path('users/<int:pk>/toggle/', views.user_toggle_active_view, name='user_toggle_active'),
    path('users/<int:pk>/delete/', views.user_delete_view, name='user_delete'),
    
    # 数据管理
    path('jobs/', views.job_list_view, name='job_list'),
    path('jobs/<int:pk>/toggle/', views.job_toggle_active_view, name='job_toggle_active'),
    path('jobs/<int:pk>/delete/', views.job_delete_view, name='job_delete'),
    path('companies/', views.company_list_view, name='company_list'),
    
    # 系统配置
    path('config/', views.system_config_view, name='system_config'),
    path('config/clear-cache/', views.clear_cache_view, name='clear_cache'),
    path('statistics/', views.statistics_view, name='statistics'),
]