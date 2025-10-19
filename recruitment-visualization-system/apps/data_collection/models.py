from django.db import models
from apps.authentication.models import User


class UploadedFile(models.Model):
    """上传的文件记录"""
    FILE_TYPE_CHOICES = [
        ('csv', 'CSV文件'),
        ('excel', 'Excel文件'),
    ]
    
    STATUS_CHOICES = [
        ('pending', '待处理'),
        ('processing', '处理中'),
        ('success', '成功'),
        ('failed', '失败'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='上传用户')
    file = models.FileField('文件', upload_to='uploads/%Y/%m/')
    file_type = models.CharField('文件类型', max_length=10, choices=FILE_TYPE_CHOICES)
    original_name = models.CharField('原始文件名', max_length=255)
    file_size = models.IntegerField('文件大小(字节)', default=0)
    status = models.CharField('处理状态', max_length=20, choices=STATUS_CHOICES, default='pending')
    total_rows = models.IntegerField('总行数', default=0)
    valid_rows = models.IntegerField('有效行数', default=0)
    error_rows = models.IntegerField('错误行数', default=0)
    error_message = models.TextField('错误信息', blank=True)
    uploaded_at = models.DateTimeField('上传时间', auto_now_add=True)
    processed_at = models.DateTimeField('处理时间', null=True, blank=True)
    
    class Meta:
        db_table = 'uploaded_file'
        verbose_name = '上传文件'
        verbose_name_plural = verbose_name
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return f"{self.original_name} - {self.get_status_display()}"


class DataCleaningLog(models.Model):
    """数据清洗日志"""
    uploaded_file = models.ForeignKey(UploadedFile, on_delete=models.CASCADE, 
                                     verbose_name='关联文件', related_name='cleaning_logs')
    action = models.CharField('清洗操作', max_length=100)
    description = models.TextField('操作描述')
    affected_rows = models.IntegerField('影响行数', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    
    class Meta:
        db_table = 'data_cleaning_log'
        verbose_name = '数据清洗日志'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.action} - {self.affected_rows}行"