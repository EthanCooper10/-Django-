"""
数据验证工具
用于验证上传文件和数据格式
"""
from django.core.exceptions import ValidationError
import re
import pandas as pd


def validate_file_extension(file):
    """验证文件扩展名"""
    valid_extensions = ['.csv', '.xlsx', '.xls']
    file_name = file.name.lower()
    
    if not any(file_name.endswith(ext) for ext in valid_extensions):
        raise ValidationError('不支持的文件格式，请上传CSV或Excel文件（.csv, .xlsx, .xls）')


def validate_file_size(file, max_size_mb=10):
    """验证文件大小"""
    max_size_bytes = max_size_mb * 1024 * 1024
    if file.size > max_size_bytes:
        raise ValidationError(f'文件大小不能超过{max_size_mb}MB')


def validate_required_columns(df, required_columns):
    """
    验证DataFrame是否包含必需的列
    
    Args:
        df: pandas DataFrame
        required_columns: list of required column names
    
    Returns:
        tuple: (is_valid, missing_columns)
    """
    missing_columns = [col for col in required_columns if col not in df.columns]
    
    if missing_columns:
        return False, missing_columns
    
    return True, []


def validate_salary_format(value):
    """验证薪资格式"""
    if pd.isna(value):
        return False, "薪资不能为空"
    
    try:
        salary = float(value)
        if salary < 0:
            return False, "薪资不能为负数"
        if salary > 1000:
            return False, "薪资数值异常（超过1000K）"
        return True, None
    except (ValueError, TypeError):
        return False, "薪资格式错误"


def validate_date_format(value):
    """验证日期格式"""
    if pd.isna(value):
        return False, "日期不能为空"
    
    try:
        pd.to_datetime(value)
        return True, None
    except:
        return False, "日期格式错误"


def validate_education_level(value):
    """验证学历要求"""
    valid_educations = ['不限', '大专', '本科', '硕士', '博士']
    
    if pd.isna(value):
        return True, None  # 允许为空
    
    if value not in valid_educations:
        return False, f"学历要求无效，应为：{', '.join(valid_educations)}"
    
    return True, None


def validate_experience_requirement(value):
    """验证经验要求"""
    valid_experiences = ['不限', '应届生', '1年以下', '1-3年', '3-5年', '5-10年', '10年以上']
    
    if pd.isna(value):
        return True, None  # 允许为空
    
    if value not in valid_experiences:
        return False, f"经验要求无效，应为：{', '.join(valid_experiences)}"
    
    return True, None


def validate_city_name(value):
    """验证城市名称"""
    if pd.isna(value) or not value or str(value).strip() == '':
        return False, "城市名称不能为空"
    
    # 简单验证：2-10个字符
    city = str(value).strip()
    if len(city) < 2 or len(city) > 10:
        return False, "城市名称长度应在2-10个字符之间"
    
    return True, None


def validate_company_name(value):
    """验证公司名称"""
    if pd.isna(value) or not value or str(value).strip() == '':
        return False, "公司名称不能为空"
    
    company = str(value).strip()
    if len(company) < 2 or len(company) > 200:
        return False, "公司名称长度应在2-200个字符之间"
    
    return True, None


def validate_job_title(value):
    """验证职位名称"""
    if pd.isna(value) or not value or str(value).strip() == '':
        return False, "职位名称不能为空"
    
    title = str(value).strip()
    if len(title) < 2 or len(title) > 200:
        return False, "职位名称长度应在2-200个字符之间"
    
    return True, None


class DataValidator:
    """数据验证器"""
    
    def __init__(self, df):
        self.df = df
        self.errors = []
    
    def validate_all(self):
        """执行所有验证"""
        self.validate_basic_structure()
        self.validate_data_content()
        return len(self.errors) == 0, self.errors
    
    def validate_basic_structure(self):
        """验证基本结构"""
        # 检查是否为空
        if self.df.empty:
            self.errors.append("文件没有数据")
            return
        
        # 检查必需列
        required_columns = ['职位名称', '公司名称', '城市', '最低薪资', '最高薪资']
        is_valid, missing = validate_required_columns(self.df, required_columns)
        
        if not is_valid:
            self.errors.append(f"缺少必需列：{', '.join(missing)}")
    
    def validate_data_content(self):
        """验证数据内容"""
        if self.df.empty:
            return
        
        # 验证每一行的关键字段
        for idx, row in self.df.iterrows():
            row_errors = []
            
            # 验证职位名称
            is_valid, error = validate_job_title(row.get('职位名称'))
            if not is_valid:
                row_errors.append(f"职位名称：{error}")
            
            # 验证公司名称
            is_valid, error = validate_company_name(row.get('公司名称'))
            if not is_valid:
                row_errors.append(f"公司名称：{error}")
            
            # 验证城市
            is_valid, error = validate_city_name(row.get('城市'))
            if not is_valid:
                row_errors.append(f"城市：{error}")
            
            # 验证薪资
            is_valid, error = validate_salary_format(row.get('最低薪资'))
            if not is_valid:
                row_errors.append(f"最低薪资：{error}")
            
            is_valid, error = validate_salary_format(row.get('最高薪资'))
            if not is_valid:
                row_errors.append(f"最高薪资：{error}")
            
            if row_errors:
                self.errors.append(f"第{idx + 2}行错误：{'; '.join(row_errors)}")
                
                # 限制错误数量，避免过多
                if len(self.errors) >= 50:
                    self.errors.append("错误过多，已停止验证...")
                    return