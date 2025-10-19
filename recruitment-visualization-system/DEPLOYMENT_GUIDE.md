# 网络招聘数据可视化分析系统 - 部署与运行指南

## 📋 系统要求

### 软件环境
- Python 3.8 或更高版本
- MySQL 8.0 或更高版本
- pip (Python包管理器)
- virtualenv (推荐)

### 操作系统
- Windows 10/11
- macOS 10.14+
- Linux (Ubuntu 18.04+ / CentOS 7+)

## 🚀 快速开始

### 1. 克隆或下载项目

```bash
cd /workspaces/codespaces-django/recruitment-visualization-system
```

### 2. 创建虚拟环境

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. 安装依赖包

```bash
pip install -r requirements.txt
```

### 4. 配置数据库

#### 4.1 创建MySQL数据库

```sql
-- 登录MySQL
mysql -u root -p

-- 创建数据库
CREATE DATABASE recruitment_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 创建用户（可选）
CREATE USER 'recruitment_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON recruitment_db.* TO 'recruitment_user'@'localhost';
FLUSH PRIVILEGES;

-- 退出
EXIT;
```

#### 4.2 配置环境变量

复制 `.env.example` 为 `.env` 并修改配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```env
# 数据库配置
DB_NAME=recruitment_db
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306

# Django配置
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# 媒体文件配置
MEDIA_ROOT=/path/to/media
MEDIA_URL=/media/

# 静态文件配置
STATIC_ROOT=/path/to/static
STATIC_URL=/static/
```

### 5. 执行数据库迁移

```bash
# 创建迁移文件
python manage.py makemigrations

# 执行迁移
python manage.py migrate
```

### 6. 创建超级用户

```bash
python manage.py createsuperuser

# 按提示输入：
# - 用户名
# - 邮箱
# - 密码（至少8位）
```

### 7. 收集静态文件

```bash
python manage.py collectstatic --no-input
```

### 8. 运行开发服务器

```bash
python manage.py runserver

# 指定端口（可选）
python manage.py runserver 0.0.0.0:8000
```

### 9. 访问系统

- **前台系统**: http://127.0.0.1:8000/
- **管理后台**: http://127.0.0.1:8000/admin/
- **数据可视化**: http://127.0.0.1:8000/visualization/dashboard/

## 📁 项目结构

```
recruitment-visualization-system/
├── apps/                           # 应用模块
│   ├── authentication/             # 用户认证模块
│   ├── user_profile/               # 个人资料管理
│   ├── job_matching/               # 职位匹配分析
│   ├── data_collection/            # 数据采集处理
│   ├── data_visualization/         # 数据可视化分析
│   └── admin_management/           # 系统后台管理
├── config/                         # 项目配置
│   ├── settings.py                 # Django设置
│   ├── urls.py                     # 主URL路由
│   ├── wsgi.py                     # WSGI配置
│   └── asgi.py                     # ASGI配置
├── templates/                      # HTML模板
│   ├── base.html                   # 基础模板
│   ├── authentication/             # 认证相关模板
│   ├── user_profile/               # 个人资料模板
│   ├── job_matching/               # 职位匹配模板
│   ├── data_collection/            # 数据采集模板
│   ├── data_visualization/         # 数据可视化模板
│   └── admin_management/           # 后台管理模板
├── static/                         # 静态文件
│   ├── css/                        # 样式文件
│   ├── js/                         # JavaScript文件
│   └── images/                     # 图片文件
├── media/                          # 用户上传文件
│   ├── resumes/                    # 简历文件
│   └── uploads/                    # 数据文件
├── utils/                          # 工具模块
│   ├── matching_engine.py          # 匹配引擎
│   ├── export_utils.py             # 导出工具
│   └── data_processor.py           # 数据处理
├── manage.py                       # Django管理脚本
├── requirements.txt                # 依赖包列表
├── .env.example                    # 环境变量示例
└── README.md                       # 项目说明
```

## 💾 数据库表结构

### 核心表
1. **auth_user** - 用户表
2. **user_skill** - 用户技能表
3. **salary_expectation** - 薪资期望表
4. **job** - 职位表
5. **company** - 公司表
6. **city** - 城市表
7. **industry** - 行业表
8. **skill** - 技能表
9. **job_skill** - 职位技能关联表
10. **uploaded_file** - 上传文件表
11. **data_cleaning_log** - 数据清洗日志表

## 🔧 常见问题解决

### 1. MySQLdb安装失败

**问题**: `ERROR: Failed building wheel for mysqlclient`

**解决方案**:

**Windows**:
```bash
# 下载并安装MySQL Connector C
# https://dev.mysql.com/downloads/connector/c/

pip install mysqlclient
```

**macOS**:
```bash
brew install mysql-client
export PATH="/usr/local/opt/mysql-client/bin:$PATH"
pip install mysqlclient
```

**Linux (Ubuntu/Debian)**:
```bash
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
pip install mysqlclient
```

### 2. 静态文件无法加载

**解决方案**:
```bash
# 确保settings.py中配置正确
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

# 重新收集静态文件
python manage.py collectstatic --clear --no-input
```

### 3. 数据库连接错误

**解决方案**:
```python
# 检查config/settings.py中的数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'recruitment_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
        },
    }
}

# 测试数据库连接
python manage.py dbshell
```

### 4. 迁移文件冲突

**解决方案**:
```bash
# 删除所有迁移文件（保留__init__.py）
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete

# 重新创建迁移
python manage.py makemigrations
python manage.py migrate
```

### 5. 权限错误

**解决方案**:
```bash
# 确保media和logs目录有写权限
chmod -R 755 media/
chmod -R 755 logs/

# 创建必要的目录
mkdir -p media/resumes media/uploads logs static/charts
```

## 📊 测试数据导入

### 准备测试数据文件

创建 `test_data.csv` 文件，包含以下列：

```csv
职位名称,公司名称,城市,最低薪资,最高薪资,学历要求,经验要求,职位描述,任职要求,职位福利,行业,公司规模,融资阶段,技能要求,发布日期
Python开发工程师,阿里巴巴,杭州,20,40,本科,3-5年,负责后端开发,熟悉Python,五险一金,互联网,1000+,已上市,"Python,Django,MySQL",2025-01-01
Java开发工程师,腾讯,深圳,25,45,本科,3-5年,负责后端开发,熟悉Java,五险一金,互联网,1000+,已上市,"Java,Spring,MySQL",2025-01-02
前端开发工程师,字节跳动,北京,20,35,本科,1-3年,负责前端开发,熟悉Vue,五险一金,互联网,1000+,已上市,"JavaScript,Vue,HTML",2025-01-03
```

### 导入步骤

1. 使用管理员账号登录系统
2. 访问 `数据上传` 页面
3. 选择准备好的CSV文件
4. 点击上传
5. 系统自动验证和清洗数据
6. 确认导入到数据库

## 🎯 功能测试清单

### 用户认证模块
- [ ] 用户注册功能
- [ ] 用户登录功能
- [ ] 修改个人信息
- [ ] 修改密码
- [ ] 用户登出

### 个人资料管理模块
- [ ] 添加技能
- [ ] 编辑技能
- [ ] 删除技能
- [ ] 设置薪资期望
- [ ] 上传简历

### 职位匹配分析模块
- [ ] 查看匹配结果
- [ ] 查看推荐职位
- [ ] 导出匹配报告

### 数据采集处理模块
- [ ] 上传CSV文件
- [ ] 上传Excel文件
- [ ] 数据验证
- [ ] 数据清洗
- [ ] 数据导入

### 数据可视化分析模块
- [ ] 职位总体分析
- [ ] 技能需求分析
- [ ] 薪资水平分析
- [ ] 公司竞争分析

### 系统后台管理模块
- [ ] 用户管理
- [ ] 职位管理
- [ ] 系统配置
- [ ] 数据统计

## 🚀 生产环境部署

### 使用Gunicorn + Nginx

#### 1. 安装Gunicorn

```bash
pip install gunicorn
```

#### 2. 配置Gunicorn

创建 `gunicorn_config.py`:

```python
bind = "0.0.0.0:8000"
workers = 4
worker_class = "sync"
timeout = 30
accesslog = "logs/gunicorn_access.log"
errorlog = "logs/gunicorn_error.log"
loglevel = "info"
```

#### 3. 运行Gunicorn

```bash
gunicorn -c gunicorn_config.py config.wsgi:application
```

#### 4. 配置Nginx

创建 `/etc/nginx/sites-available/recruitment`:

```nginx
server {
    listen 80;
    server_name your_domain.com;
    
    location /static/ {
        alias /path/to/static/;
    }
    
    location /media/ {
        alias /path/to/media/;
    }
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

```bash
# 启用站点
sudo ln -s /etc/nginx/sites-available/recruitment /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## 📝 维护建议

### 定期备份

```bash
# 备份数据库
mysqldump -u root -p recruitment_db > backup_$(date +%Y%m%d).sql

# 备份媒体文件
tar -czf media_backup_$(date +%Y%m%d).tar.gz media/
```

### 日志管理

```bash
# 查看Django日志
tail -f logs/debug.log

# 查看Gunicorn日志
tail -f logs/gunicorn_error.log
```

### 性能优化

1. 启用数据库查询缓存
2. 使用Redis缓存
3. 优化静态文件服务
4. 启用Gzip压缩
5. 配置CDN加速

## 📧 技术支持

如遇到问题，请检查：
1. Python和MySQL版本是否符合要求
2. 所有依赖包是否正确安装
3. 数据库配置是否正确
4. 静态文件是否正确收集
5. 文件权限是否正确

## 📄 许可证

本项目仅供学习和研究使用。

---

**最后更新**: 2025-10-15
