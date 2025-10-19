from django.urls import path
from . import views

app_name = 'data_collection'

urlpatterns = [
    # 文件上传
    path('upload/', views.upload_view, name='upload'),
    
    # 数据验证
    path('validate/<int:pk>/', views.validate_view, name='validate'),
    
    # 数据清洗
    path('clean/<int:pk>/', views.clean_view, name='clean'),
    
    # 数据导入
    path('import/<int:pk>/', views.import_data_view, name='import_data'),
    
    # 文件管理
    path('files/', views.file_list_view, name='file_list'),
    path('files/<int:pk>/delete/', views.file_delete_view, name='file_delete'),
]