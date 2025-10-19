from django.contrib import admin
from .models import UploadedFile, DataCleaningLog


@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    list_display = ['id', 'original_name', 'file_type', 'status', 'total_rows', 
                   'valid_rows', 'error_rows', 'user', 'uploaded_at', 'processed_at']
    list_filter = ['status', 'file_type', 'uploaded_at']
    search_fields = ['original_name', 'user__username']
    readonly_fields = ['uploaded_at', 'processed_at']
    list_per_page = 20
    
    fieldsets = (
        ('文件信息', {
            'fields': ('user', 'file', 'file_type', 'original_name', 'file_size')
        }),
        ('处理状态', {
            'fields': ('status', 'total_rows', 'valid_rows', 'error_rows', 'error_message')
        }),
        ('时间信息', {
            'fields': ('uploaded_at', 'processed_at')
        }),
    )


@admin.register(DataCleaningLog)
class DataCleaningLogAdmin(admin.ModelAdmin):
    list_display = ['id', 'uploaded_file', 'action', 'affected_rows', 'created_at']
    list_filter = ['action', 'created_at']
    search_fields = ['action', 'description', 'uploaded_file__original_name']
    readonly_fields = ['created_at']
    list_per_page = 50
    
    def has_add_permission(self, request):
        return False
