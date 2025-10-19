# 图形验证码完整实现指南

## 📋 目录
1. [技术选型](#技术选型)
2. [方案A：django-simple-captcha（推荐）](#方案a)
3. [方案B：自研验证码生成器](#方案b)
4. [前后端完整流程](#前后端完整流程)
5. [安全性增强](#安全性增强)

---

## 🎯 技术选型

### **对比表**

| 方案 | 优点 | 缺点 | 推荐度 |
|------|------|------|--------|
| **django-simple-captcha** | 开箱即用、安全性高、支持中文 | 依赖第三方库 | ⭐⭐⭐⭐⭐ |
| **Pillow自研** | 完全自定义、无依赖 | 需要自己实现安全逻辑 | ⭐⭐⭐ |
| **Google reCAPTCHA v3** | 用户体验好、无需输入 | 需要外网访问、隐私问题 | ⭐⭐⭐⭐ |

---

## 🚀 方案A：django-simple-captcha（推荐）

### **1. 安装依赖**

```bash
# 安装验证码库
pip install django-simple-captcha pillow

# 更新 requirements.txt
echo "django-simple-captcha==0.6.0" >> requirements.txt
echo "Pillow==10.1.0" >> requirements.txt
```

### **2. 配置 settings.py**

```python
# config/settings.py

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # 第三方应用
    'captcha',  # 验证码应用 ← 添加这个
    
    # 自定义应用
    'apps.authentication',
    'apps.user_profile',
    # ... 其他应用
]

# ========== 验证码配置 ==========
CAPTCHA_IMAGE_SIZE = (120, 50)  # 图片大小
CAPTCHA_LENGTH = 4  # 验证码字符数量
CAPTCHA_TIMEOUT = 5  # 验证码过期时间（分钟）
CAPTCHA_FONT_SIZE = 36  # 字体大小
CAPTCHA_LETTER_ROTATION = (-30, 30)  # 字符旋转角度范围
CAPTCHA_BACKGROUND_COLOR = '#ffffff'  # 背景色
CAPTCHA_FOREGROUND_COLOR = '#001100'  # 前景色
CAPTCHA_NOISE_FUNCTIONS = (
    'captcha.helpers.noise_arcs',  # 噪声曲线
    'captcha.helpers.noise_dots',  # 噪声点
)
CAPTCHA_CHALLENGE_FUNCT = 'captcha.helpers.math_challenge'  # 数学题验证码
# CAPTCHA_CHALLENGE_FUNCT = 'captcha.helpers.random_char_challenge'  # 随机字符验证码
```

### **3. 配置 urls.py**

```python
# config/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 验证码路由
    path('captcha/', include('captcha.urls')),  # ← 添加这个
    
    # 认证模块
    path('api/auth/', include('apps.authentication.urls')),
    
    # ... 其他路由
]
```

### **4. 创建注册表单（forms.py）**

```python
# apps/authentication/forms.py

from django import forms
from django.contrib.auth.models import User
from captcha.fields import CaptchaField  # 导入验证码字段
import re

class UserRegistrationForm(forms.ModelForm):
    """用户注册表单"""
    
    username = forms.CharField(
        max_length=20,
        min_length=3,
        required=True,
        error_messages={
            'required': '用户名不能为空',
            'max_length': '用户名最多20个字符',
            'min_length': '用户名至少3个字符'
        }
    )
    
    email = forms.EmailField(
        required=True,
        error_messages={
            'required': '邮箱不能为空',
            'invalid': '邮箱格式不正确'
        }
    )
    
    password = forms.CharField(
        widget=forms.PasswordInput,
        min_length=8,
        required=True,
        error_messages={
            'required': '密码不能为空',
            'min_length': '密码至少8个字符'
        }
    )
    
    password_confirm = forms.CharField(
        widget=forms.PasswordInput,
        required=True,
        label='确认密码'
    )
    
    phone = forms.CharField(
        max_length=11,
        required=False,
        label='手机号码'
    )
    
    # ======== 验证码字段（核心） ========
    captcha = CaptchaField(
        label='验证码',
        error_messages={
            'required': '请输入验证码',
            'invalid': '验证码错误'
        }
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    
    def clean_username(self):
        """用户名格式验证"""
        username = self.cleaned_data.get('username')
        
        # 验证只包含字母和数字
        if not re.match(r'^[a-zA-Z0-9]+$', username):
            raise forms.ValidationError('用户名只能包含字母和数字')
        
        # 检查用户名是否已存在
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('用户名已存在')
        
        return username
    
    def clean_email(self):
        """邮箱验证"""
        email = self.cleaned_data.get('email')
        
        # 检查邮箱是否已注册
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('邮箱已被注册')
        
        return email
    
    def clean_password(self):
        """密码强度验证"""
        password = self.cleaned_data.get('password')
        
        # 至少包含一个大写字母
        if not re.search(r'[A-Z]', password):
            raise forms.ValidationError('密码必须包含至少一个大写字母')
        
        # 至少包含一个小写字母
        if not re.search(r'[a-z]', password):
            raise forms.ValidationError('密码必须包含至少一个小写字母')
        
        # 至少包含一个数字
        if not re.search(r'[0-9]', password):
            raise forms.ValidationError('密码必须包含至少一个数字')
        
        return password
    
    def clean(self):
        """整体验证"""
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        
        # 验证两次密码是否一致
        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError('两次输入的密码不一致')
        
        return cleaned_data
```

### **5. 创建注册视图（views.py）**

```python
# apps/authentication/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .forms import UserRegistrationForm
import uuid
import json

def register_view(request):
    """用户注册视图（传统表单版）"""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        
        if form.is_valid():
            # 1. 获取清洗后的数据
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            phone = form.cleaned_data.get('phone', '')
            
            # 2. 密码加密（使用 Django 内置的 bcrypt）
            hashed_password = make_password(password)
            
            # 3. 生成唯一用户ID
            user_id = uuid.uuid4()
            
            # 4. 创建用户对象（未激活状态）
            user = User.objects.create(
                username=username,
                email=email,
                password=hashed_password,
                is_active=False  # 默认未激活
            )
            
            # 保存手机号到用户Profile（如果有扩展模型）
            # user.profile.phone = phone
            # user.profile.save()
            
            # 5. 生成激活令牌
            activation_token = uuid.uuid4().hex
            # 存储到缓存或数据库
            from django.core.cache import cache
            cache.set(f'activation_{activation_token}', user.id, timeout=86400)  # 24小时有效
            
            # 6. 发送激活邮件
            activation_link = f"{settings.SITE_URL}/api/auth/activate/{activation_token}"
            send_mail(
                subject='欢迎注册 - 请激活您的账户',
                message=f'请点击以下链接激活账户：{activation_link}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )
            
            # 7. 返回成功提示
            return render(request, 'authentication/register_success.html', {
                'email': email
            })
        else:
            # 表单验证失败（包括验证码错误）
            return render(request, 'authentication/register.html', {
                'form': form,
                'errors': form.errors
            })
    
    else:
        # GET请求，显示空表单
        form = UserRegistrationForm()
        return render(request, 'authentication/register.html', {
            'form': form
        })


@csrf_exempt
def register_api(request):
    """用户注册API（JSON版）"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # 创建表单实例（从JSON数据）
            form = UserRegistrationForm(data)
            
            if form.is_valid():
                # ... 同上面的注册逻辑
                
                return JsonResponse({
                    'status': 'success',
                    'message': '注册成功，请查收激活邮件',
                    'data': {
                        'username': username,
                        'email': email
                    }
                }, status=201)
            else:
                # 返回验证错误
                return JsonResponse({
                    'status': 'error',
                    'message': '注册失败',
                    'errors': form.errors
                }, status=400)
        
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': f'服务器错误: {str(e)}'
            }, status=500)
    
    return JsonResponse({
        'status': 'error',
        'message': '仅支持POST请求'
    }, status=405)
```

### **6. 前端模板（register.html）**

```html
<!-- templates/authentication/register.html -->

<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>用户注册</title>
    <style>
        .form-group {
            margin-bottom: 15px;
        }
        label {
            display: block;
            font-weight: bold;
            margin-bottom: 5px;
        }
        input[type="text"],
        input[type="email"],
        input[type="password"] {
            width: 100%;
            padding: 8px;
            border: 1px solid #ccc;
            border-radius: 4px;
        }
        .captcha-container {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .captcha-container input {
            width: 150px;
        }
        .error {
            color: red;
            font-size: 12px;
            margin-top: 5px;
        }
        button {
            background-color: #4CAF50;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
        }
        button:hover {
            background-color: #45a049;
        }
    </style>
</head>
<body>
    <h2>用户注册</h2>
    
    <form method="POST" action="{% url 'register' %}">
        {% csrf_token %}
        
        <!-- 用户名 -->
        <div class="form-group">
            <label for="id_username">用户名 *</label>
            {{ form.username }}
            {% if form.username.errors %}
                <div class="error">{{ form.username.errors.0 }}</div>
            {% endif %}
        </div>
        
        <!-- 邮箱 -->
        <div class="form-group">
            <label for="id_email">邮箱 *</label>
            {{ form.email }}
            {% if form.email.errors %}
                <div class="error">{{ form.email.errors.0 }}</div>
            {% endif %}
        </div>
        
        <!-- 密码 -->
        <div class="form-group">
            <label for="id_password">密码 *</label>
            {{ form.password }}
            <small>至少8位，包含大小写字母和数字</small>
            {% if form.password.errors %}
                <div class="error">{{ form.password.errors.0 }}</div>
            {% endif %}
        </div>
        
        <!-- 确认密码 -->
        <div class="form-group">
            <label for="id_password_confirm">确认密码 *</label>
            {{ form.password_confirm }}
            {% if form.password_confirm.errors %}
                <div class="error">{{ form.password_confirm.errors.0 }}</div>
            {% endif %}
        </div>
        
        <!-- 手机号 -->
        <div class="form-group">
            <label for="id_phone">手机号码</label>
            {{ form.phone }}
        </div>
        
        <!-- ========== 验证码（关键部分） ========== -->
        <div class="form-group">
            <label for="id_captcha_1">验证码 *</label>
            <div class="captcha-container">
                <!-- 验证码图片 -->
                {{ form.captcha }}
                
                <!-- 刷新按钮 -->
                <button type="button" id="refresh-captcha">
                    🔄 刷新
                </button>
            </div>
            {% if form.captcha.errors %}
                <div class="error">{{ form.captcha.errors.0 }}</div>
            {% endif %}
        </div>
        
        <!-- 提交按钮 -->
        <button type="submit">注册</button>
    </form>
    
    <script>
        // 验证码刷新功能
        document.getElementById('refresh-captcha').addEventListener('click', function() {
            // 获取验证码图片元素
            var captchaImg = document.querySelector('.captcha img');
            
            // 重新请求验证码（添加时间戳防止缓存）
            var currentSrc = captchaImg.src.split('?')[0];
            captchaImg.src = currentSrc + '?t=' + new Date().getTime();
            
            // 清空输入框
            document.querySelector('input[name="captcha_1"]').value = '';
        });
    </script>
</body>
</html>
```

### **7. 数据库迁移**

```bash
# 执行迁移（captcha会自动创建表）
python manage.py migrate

# 会创建以下表：
# - captcha_captchastore：存储验证码的哈希值和过期时间
```

### **8. 运行效果**

访问 `http://localhost:8000/register` 会看到：

```
[用户名输入框]
[邮箱输入框]
[密码输入框]
[确认密码输入框]
[手机号输入框]

验证码: [输入框] [验证码图片: 3 + 5 = ?] [🔄 刷新]

[注册按钮]
```

---

## 🛠️ 方案B：自研验证码生成器（Pillow）

如果不想依赖第三方库，可以自己实现：

### **1. 创建验证码生成工具**

```python
# utils/captcha_generator.py

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
import string
from io import BytesIO
import base64

class CaptchaGenerator:
    """自研验证码生成器"""
    
    def __init__(self, width=120, height=50, char_length=4):
        self.width = width
        self.height = height
        self.char_length = char_length
        self.font_size = 36
    
    def generate_random_code(self):
        """生成随机验证码字符串"""
        # 排除易混淆字符：0O, 1Il
        chars = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ'
        return ''.join(random.choice(chars) for _ in range(self.char_length))
    
    def generate_image(self, code):
        """生成验证码图片"""
        # 1. 创建画布
        image = Image.new('RGB', (self.width, self.height), color='white')
        draw = ImageDraw.Draw(image)
        
        # 2. 加载字体（可选自定义字体）
        try:
            font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', self.font_size)
        except:
            font = ImageFont.load_default()
        
        # 3. 绘制噪声线条
        for i in range(5):
            x1 = random.randint(0, self.width)
            y1 = random.randint(0, self.height)
            x2 = random.randint(0, self.width)
            y2 = random.randint(0, self.height)
            draw.line([(x1, y1), (x2, y2)], fill=self._random_color(), width=2)
        
        # 4. 绘制噪声点
        for i in range(100):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            draw.point((x, y), fill=self._random_color())
        
        # 5. 绘制验证码字符
        char_width = self.width // self.char_length
        for i, char in enumerate(code):
            # 随机位置和颜色
            x = char_width * i + random.randint(-5, 5) + 10
            y = random.randint(5, 15)
            color = self._random_color(min_val=0, max_val=100)
            
            # 绘制字符
            draw.text((x, y), char, font=font, fill=color)
        
        # 6. 应用模糊滤镜
        image = image.filter(ImageFilter.SMOOTH)
        
        return image
    
    def _random_color(self, min_val=64, max_val=255):
        """生成随机颜色"""
        return (
            random.randint(min_val, max_val),
            random.randint(min_val, max_val),
            random.randint(min_val, max_val)
        )
    
    def generate_captcha(self):
        """生成验证码（返回图片和答案）"""
        code = self.generate_random_code()
        image = self.generate_image(code)
        
        # 转换为base64编码（用于前端显示）
        buffer = BytesIO()
        image.save(buffer, format='PNG')
        img_str = base64.b64encode(buffer.getvalue()).decode()
        
        return {
            'code': code,  # 答案（存入session）
            'image_base64': f'data:image/png;base64,{img_str}'
        }

# 使用示例
if __name__ == '__main__':
    generator = CaptchaGenerator()
    result = generator.generate_captcha()
    print(f"验证码答案: {result['code']}")
    print(f"图片base64: {result['image_base64'][:50]}...")
```

### **2. 创建API视图**

```python
# apps/authentication/views.py

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from utils.captcha_generator import CaptchaGenerator
import json

def generate_captcha(request):
    """生成验证码API"""
    generator = CaptchaGenerator()
    result = generator.generate_captcha()
    
    # 将答案存入session（5分钟有效）
    request.session['captcha_code'] = result['code']
    request.session['captcha_time'] = time.time()
    
    return JsonResponse({
        'status': 'success',
        'image': result['image_base64']
    })

@csrf_exempt
def verify_captcha(request):
    """验证验证码API"""
    if request.method == 'POST':
        data = json.loads(request.body)
        user_input = data.get('captcha', '').upper()
        
        # 从session获取正确答案
        correct_code = request.session.get('captcha_code', '')
        captcha_time = request.session.get('captcha_time', 0)
        
        # 检查是否过期（5分钟）
        if time.time() - captcha_time > 300:
            return JsonResponse({
                'status': 'error',
                'message': '验证码已过期'
            }, status=400)
        
        # 验证答案
        if user_input == correct_code:
            # 验证成功后删除session
            del request.session['captcha_code']
            del request.session['captcha_time']
            
            return JsonResponse({
                'status': 'success',
                'message': '验证码正确'
            })
        else:
            return JsonResponse({
                'status': 'error',
                'message': '验证码错误'
            }, status=400)
```

### **3. 前端调用（Vue.js示例）**

```vue
<template>
  <div class="register-form">
    <!-- ... 其他输入框 ... -->
    
    <!-- 验证码 -->
    <div class="captcha-group">
      <input 
        v-model="captchaInput" 
        type="text" 
        placeholder="请输入验证码"
        maxlength="4"
      />
      <img 
        :src="captchaImage" 
        @click="refreshCaptcha"
        alt="验证码"
        class="captcha-img"
      />
      <button @click="refreshCaptcha" type="button">刷新</button>
    </div>
    
    <button @click="handleRegister">注册</button>
  </div>
</template>

<script>
export default {
  data() {
    return {
      username: '',
      email: '',
      password: '',
      captchaInput: '',
      captchaImage: ''
    }
  },
  
  mounted() {
    this.refreshCaptcha()
  },
  
  methods: {
    // 刷新验证码
    async refreshCaptcha() {
      const response = await fetch('/api/auth/captcha/generate')
      const data = await response.json()
      this.captchaImage = data.image
    },
    
    // 注册
    async handleRegister() {
      // 1. 先验证验证码
      const verifyRes = await fetch('/api/auth/captcha/verify', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({captcha: this.captchaInput})
      })
      
      if (!verifyRes.ok) {
        alert('验证码错误')
        this.refreshCaptcha()
        return
      }
      
      // 2. 验证码正确，提交注册
      const registerRes = await fetch('/api/auth/register', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          username: this.username,
          email: this.email,
          password: this.password
        })
      })
      
      // ... 处理注册结果
    }
  }
}
</script>

<style scoped>
.captcha-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.captcha-img {
  width: 120px;
  height: 50px;
  cursor: pointer;
  border: 1px solid #ccc;
}
</style>
```

---

## 🔒 安全性增强

### **1. 防止暴力破解**

```python
# apps/authentication/middleware.py

from django.core.cache import cache
from django.http import JsonResponse

class CaptchaRateLimitMiddleware:
    """验证码请求频率限制"""
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        if request.path == '/api/auth/register':
            ip = self.get_client_ip(request)
            key = f'register_attempt_{ip}'
            
            # 检查1分钟内的请求次数
            attempts = cache.get(key, 0)
            if attempts >= 5:
                return JsonResponse({
                    'status': 'error',
                    'message': '请求过于频繁，请1分钟后再试'
                }, status=429)
            
            # 增加计数
            cache.set(key, attempts + 1, 60)
        
        return self.get_response(request)
    
    def get_client_ip(self, request):
        """获取客户端IP"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
```

### **2. 验证码有效期管理**

```python
# 使用Redis缓存存储验证码（推荐）
from django_redis import get_redis_connection

def save_captcha_to_redis(session_key, code):
    """保存验证码到Redis"""
    redis_conn = get_redis_connection('default')
    redis_conn.setex(
        f'captcha:{session_key}',  # key
        300,  # 5分钟过期
        code  # value
    )

def verify_captcha_from_redis(session_key, user_input):
    """从Redis验证验证码"""
    redis_conn = get_redis_connection('default')
    correct_code = redis_conn.get(f'captcha:{session_key}')
    
    if not correct_code:
        return False, '验证码已过期'
    
    if correct_code.decode() == user_input.upper():
        # 验证成功后删除
        redis_conn.delete(f'captcha:{session_key}')
        return True, '验证成功'
    else:
        return False, '验证码错误'
```

### **3. 前端防自动化**

```javascript
// 添加鼠标移动检测
let mouseMoved = false;

document.addEventListener('mousemove', () => {
    mouseMoved = true;
}, { once: true });

async function handleRegister() {
    // 检测是否有鼠标移动（防机器人）
    if (!mouseMoved) {
        alert('请正常操作');
        return;
    }
    
    // ... 正常注册逻辑
}
```

---

## 📊 完整流程图对照

```
用户访问注册页面
    ↓
前端调用 /api/auth/captcha/generate
    ↓
后端生成验证码图片和答案
    ↓
答案存入 Session/Redis (5分钟过期)
    ↓
返回验证码图片 (base64)
    ↓
用户看到图片，输入答案
    ↓
用户点击"注册"按钮
    ↓
前端发送 POST /api/auth/register
    ↓
后端接收表单数据（包含captcha字段）
    ↓
从Session/Redis获取正确答案
    ↓
【判断】验证码正确？
    ├─ 否 → 返回错误 → 刷新验证码 → 结束
    └─ 是 → 继续注册流程
        ↓
    密码加密 → 写入数据库 → 发送激活邮件
        ↓
    返回注册成功
```

---

## 🎯 推荐实施步骤

### **第1天：基础实现**
1. 安装 `django-simple-captcha`
2. 配置 `settings.py` 和 `urls.py`
3. 创建注册表单（添加captcha字段）
4. 测试基本功能

### **第2天：前端优化**
1. 实现验证码刷新功能
2. 添加输入验证提示
3. 优化用户体验（自动聚焦、回车提交）

### **第3天：安全加固**
1. 添加频率限制中间件
2. 实现Redis缓存存储
3. 添加日志记录

### **第4天：测试验收**
1. 功能测试（正常流程）
2. 异常测试（错误验证码、过期、频繁请求）
3. 性能测试（并发请求）

---

## 📝 常见问题（FAQ）

### **Q1: 验证码图片不显示？**
A: 检查Pillow是否安装，确保migrate已执行

### **Q2: 验证码一直提示错误？**
A: 检查session配置，确保SESSION_ENGINE正确设置

### **Q3: 如何自定义验证码样式？**
A: 修改settings.py中的CAPTCHA_*配置项

### **Q4: 支持语音验证码吗？**
A: django-simple-captcha支持，配置CAPTCHA_FLITE_PATH

### **Q5: 可以用手机短信验证码代替吗？**
A: 可以，需要集成阿里云/腾讯云短信服务

---

## 🔗 相关资源

- **官方文档**: https://django-simple-captcha.readthedocs.io/
- **Pillow文档**: https://pillow.readthedocs.io/
- **Redis配置**: https://github.com/jazzband/django-redis

---

**更新时间**: 2025-10-15  
**适用版本**: Django 3.2+, Python 3.8+
