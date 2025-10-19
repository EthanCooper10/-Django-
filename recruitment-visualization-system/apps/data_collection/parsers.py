"""
数据解析工具
用于解析CSV和Excel文件
"""
import pandas as pd
import numpy as np
from datetime import datetime
import re


class FileParser:
    """文件解析器"""
    
    def __init__(self, file_path, file_type='csv'):
        self.file_path = file_path
        self.file_type = file_type
        self.df = None
    
    def parse(self):
        """解析文件"""
        try:
            if self.file_type == 'csv':
                self.df = pd.read_csv(self.file_path, encoding='utf-8-sig')
            elif self.file_type in ['excel', 'xlsx', 'xls']:
                self.df = pd.read_excel(self.file_path)
            else:
                raise ValueError(f"不支持的文件类型: {self.file_type}")
            
            return True, self.df
        except Exception as e:
            return False, str(e)
    
    def get_dataframe(self):
        """获取DataFrame"""
        return self.df


class DataCleaner:
    """数据清洗器"""
    
    def __init__(self, df):
        self.df = df.copy()
        self.cleaning_logs = []
    
    def clean_all(self):
        """执行所有清洗操作"""
        self.remove_duplicates()
        self.handle_missing_values()
        self.standardize_formats()
        self.remove_invalid_rows()
        
        return self.df, self.cleaning_logs
    
    def remove_duplicates(self):
        """去除重复数据"""
        before_count = len(self.df)
        self.df.drop_duplicates(inplace=True)
        after_count = len(self.df)
        removed = before_count - after_count
        
        if removed > 0:
            self.cleaning_logs.append({
                'action': '去除重复数据',
                'description': f'删除了{removed}条重复记录',
                'affected_rows': removed
            })
    
    def handle_missing_values(self):
        """处理缺失值"""
        # 删除关键字段为空的行
        critical_columns = ['职位名称', '公司名称', '城市']
        before_count = len(self.df)
        
        for col in critical_columns:
            if col in self.df.columns:
                self.df = self.df[self.df[col].notna()]
                self.df = self.df[self.df[col] != '']
        
        after_count = len(self.df)
        removed = before_count - after_count
        
        if removed > 0:
            self.cleaning_logs.append({
                'action': '删除关键字段缺失的记录',
                'description': f'删除了{removed}条关键字段为空的记录',
                'affected_rows': removed
            })
        
        # 填充非关键字段的缺失值
        if '学历要求' in self.df.columns:
            self.df['学历要求'].fillna('不限', inplace=True)
        
        if '经验要求' in self.df.columns:
            self.df['经验要求'].fillna('不限', inplace=True)
        
        if '职位描述' in self.df.columns:
            self.df['职位描述'].fillna('', inplace=True)
        
        if '职位福利' in self.df.columns:
            self.df['职位福利'].fillna('', inplace=True)
    
    def standardize_formats(self):
        """标准化数据格式"""
        affected_rows = 0
        
        # 标准化城市名称（去除"市"后缀）
        if '城市' in self.df.columns:
            before = self.df['城市'].copy()
            self.df['城市'] = self.df['城市'].str.strip()
            self.df['城市'] = self.df['城市'].str.replace('市', '', regex=False)
            changed = (before != self.df['城市']).sum()
            affected_rows += changed
        
        # 标准化薪资格式（确保为数值）
        for col in ['最低薪资', '最高薪资']:
            if col in self.df.columns:
                before = self.df[col].copy()
                self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
                changed = (before != self.df[col]).sum()
                affected_rows += changed
        
        # 标准化日期格式
        if '发布日期' in self.df.columns:
            try:
                self.df['发布日期'] = pd.to_datetime(self.df['发布日期'], errors='coerce')
            except:
                pass
        
        if affected_rows > 0:
            self.cleaning_logs.append({
                'action': '标准化数据格式',
                'description': f'标准化了城市名称、薪资格式等，影响{affected_rows}条记录',
                'affected_rows': affected_rows
            })
    
    def remove_invalid_rows(self):
        """删除无效数据行"""
        before_count = len(self.df)
        
        # 删除薪资异常的记录（负数或过大）
        if '最低薪资' in self.df.columns and '最高薪资' in self.df.columns:
            self.df = self.df[
                (self.df['最低薪资'] >= 0) & 
                (self.df['最高薪资'] >= 0) &
                (self.df['最低薪资'] <= self.df['最高薪资']) &
                (self.df['最高薪资'] <= 1000)
            ]
        
        after_count = len(self.df)
        removed = before_count - after_count
        
        if removed > 0:
            self.cleaning_logs.append({
                'action': '删除无效数据',
                'description': f'删除了{removed}条薪资异常的记录',
                'affected_rows': removed
            })
    
    def get_statistics(self):
        """获取清洗统计信息"""
        return {
            'total_rows': len(self.df),
            'total_operations': len(self.cleaning_logs),
            'logs': self.cleaning_logs
        }


class DataMapper:
    """数据映射器 - 将清洗后的数据映射到数据库模型"""
    
    @staticmethod
    def map_to_job_data(df):
        """
        将DataFrame映射为Job模型所需的数据格式
        
        Returns:
            list of dict: 每个dict代表一条Job记录
        """
        job_data = []
        
        for idx, row in df.iterrows():
            job_dict = {
                'title': row.get('职位名称', ''),
                'company_name': row.get('公司名称', ''),
                'city_name': row.get('城市', ''),
                'salary_min': int(row.get('最低薪资', 0)) if pd.notna(row.get('最低薪资')) else 0,
                'salary_max': int(row.get('最高薪资', 0)) if pd.notna(row.get('最高薪资')) else 0,
                'education': row.get('学历要求', '不限'),
                'experience': row.get('经验要求', '不限'),
                'description': row.get('职位描述', ''),
                'requirement': row.get('任职要求', ''),
                'welfare': row.get('职位福利', ''),
                'industry_name': row.get('行业', ''),
                'company_size': row.get('公司规模', ''),
                'financing_stage': row.get('融资阶段', '未融资'),
                'skills': row.get('技能要求', ''),
            }
            
            # 处理发布日期
            if '发布日期' in row and pd.notna(row['发布日期']):
                try:
                    job_dict['publish_date'] = pd.to_datetime(row['发布日期']).date()
                except:
                    job_dict['publish_date'] = datetime.now().date()
            else:
                job_dict['publish_date'] = datetime.now().date()
            
            job_data.append(job_dict)
        
        return job_data