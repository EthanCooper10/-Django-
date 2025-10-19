# 匹配模块局部 ER 图

## 概述

本文档提供**招聘可视化系统匹配模块**的局部实体关系图（Partial ER Diagram），聚焦于职位匹配相关的核心实体及其关系。

**包含实体（6个）**：
- User（用户）
- UserProfile（用户档案）
- Job（职位）
- SkillTag（技能标签）
- JobSkill（职位技能）
- JobMatchResult（匹配结果）

**关系（5组）**：
- User ↔ UserProfile（1:0..1 用户拥有档案）
- Job ↔ JobSkill（1:0..* 职位包含技能要求）
- SkillTag ↔ JobSkill（1:0..* 技能标签应用于职位）
- User ↔ JobMatchResult（1:0..* 用户的匹配记录）
- Job ↔ JobMatchResult（1:0..* 职位的匹配记录）

---

## Mermaid ER 图（在线预览版）

```mermaid
erDiagram
    USER {
        int id PK "用户ID（主键）"
        string username "用户名"
        string email "邮箱"
    }
    
    USERPROFILE {
        int id PK "档案ID（主键）"
        int user_id FK "关联用户ID（外键）"
        string phone_number "电话号码"
        text resume "简历文件路径"
    }
    
    JOB {
        int id PK "职位ID（主键）"
        int company_id FK "关联公司ID（外键）"
        string title "职位标题"
        text description "职位描述"
    }
    
    SKILLTAG {
        int id PK "技能ID（主键）"
        string name "技能名称（如Python、Django）"
        string category "技能分类（可选）"
    }
    
    JOBSKILL {
        int id PK "职位技能关联ID（主键）"
        int job_id FK "关联职位ID（外键）"
        int skill_id FK "关联技能ID（外键）"
        string required_level "要求熟练度（可选）"
    }
    
    JOBMATCHRESULT {
        int id PK "匹配结果ID（主键）"
        int user_id FK "关联用户ID（外键）"
        int job_id FK "关联职位ID（外键）"
        float match_score "匹配分数（0-100）"
        datetime matched_at "匹配时间"
    }

    USER ||--o| USERPROFILE : "has"
    JOB ||--o{ JOBSKILL : "requires"
    SKILLTAG ||--o{ JOBSKILL : "tagged_in"
    USER ||--o{ JOBMATCHRESULT : "matched_by"
    JOB ||--o{ JOBMATCHRESULT : "matched_to"
```

> 💡 提示：将上述 Mermaid 代码粘贴到支持 Mermaid 的平台即可预览：
> - GitHub/GitLab 的 Markdown 文件
> - VS Code（安装 Mermaid Preview 插件）
> - 在线工具：https://mermaid.live

---

## Draw.io 文件

### 文件位置
```
recruitment-visualization-system/docs/er_partial_match_module.drawio
```

### 打开方式
1. 访问 [diagrams.net](https://app.diagrams.net)
2. 选择 **File → Open From → Device**
3. 选取 `er_partial_match_module.drawio` 文件

### 特性
- ✅ 所有实体和属性均已正确标注
- ✅ 主键（PK）、外键（FK）使用不同颜色和样式区分
- ✅ 包含图例说明
- ✅ 支持导出为 PNG、SVG、PDF 等格式

---

## 实体与字段说明

### 1. User（用户）
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | int (PK) | 用户唯一标识 |
| username | string | 用户名（登录凭证） |
| email | string | 电子邮箱 |

**用途**：系统核心用户表，继承自 Django 内置 User 模型。

---

### 2. UserProfile（用户档案）
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | int (PK) | 档案唯一标识 |
| user_id | int (FK) | 关联 User.id（1:1 关系） |
| phone_number | string | 联系电话（可选） |
| resume | text | 简历文件路径（可选） |

**关系**：每个用户可拥有一个档案（0..1）。

---

### 3. Job（职位）
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | int (PK) | 职位唯一标识 |
| company_id | int (FK) | 关联公司ID |
| title | string | 职位名称 |
| description | text | 职位描述（可选） |

**用途**：存储招聘职位信息。

---

### 4. SkillTag（技能标签）
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | int (PK) | 技能标签唯一标识 |
| name | string | 技能名称（如"Python"、"Django"） |
| category | string | 技能分类（如"编程语言"、"框架"） |

**用途**：技能标签库，供职位和用户技能引用。

---

### 5. JobSkill（职位技能）
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | int (PK) | 关联记录唯一标识 |
| job_id | int (FK) | 关联职位ID |
| skill_id | int (FK) | 关联技能标签ID |
| required_level | string | 要求熟练度（如"精通"、"了解"） |

**关系**：Job 与 SkillTag 的多对多中间表（Django ManyToMany through）。

---

### 6. JobMatchResult（匹配结果）⭐
| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | int (PK) | 匹配记录唯一标识 |
| user_id | int (FK) | 关联用户ID |
| job_id | int (FK) | 关联职位ID |
| match_score | float | 匹配分数（0-100） |
| matched_at | datetime | 匹配计算时间 |

**核心功能**：
- 存储每次用户与职位的匹配结果
- 支持历史记录查询
- 可扩展字段：`algorithm_version`（算法版本）、`notes`（备注）

---

## 关键业务规则

### 1. 外键约束策略
```python
# Django 模型示例
class JobMatchResult(models.Model):
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,  # 用户删除时级联删除匹配记录
        related_name='match_results'
    )
    job = models.ForeignKey(
        Job, 
        on_delete=models.SET_NULL,  # 职位删除时保留记录但置空
        null=True,
        related_name='match_results'
    )
```

### 2. 唯一性约束（防止重复匹配）
```python
class Meta:
    unique_together = [
        ['user', 'job', 'algorithm_version']  # 同一用户+职位+算法版本只能有一条记录
    ]
    indexes = [
        models.Index(fields=['user', '-match_score']),  # 查询优化
        models.Index(fields=['matched_at']),
    ]
```

### 3. 匹配分数计算
- **范围**：0-100（百分制）
- **计算因素**：技能匹配度、薪资期望、地理位置等
- **更新策略**：算法升级时可保留历史记录并新增版本号

---

## 边界场景与异常处理

| 场景 | 问题 | 解决方案 |
|------|------|----------|
| 用户删除账号 | 是否保留匹配历史？ | `on_delete=CASCADE` 级联删除 |
| 职位下线 | 是否保留匹配记录？ | `on_delete=SET_NULL` 保留但置空 |
| 重复匹配 | 同一对 user-job 多次匹配 | 添加 `unique_together` 约束或业务去重 |
| 高并发写入 | 大量用户同时触发匹配 | 使用 Celery 异步任务队列 |
| 分数异常 | match_score 超出范围 | 在模型中添加验证器：`validators=[MinValueValidator(0), MaxValueValidator(100)]` |

---

## 性能优化建议

### 1. 数据库索引
```sql
-- 用户查询自己的匹配记录（按分数降序）
CREATE INDEX idx_user_score ON job_matching_jobmatchresult(user_id, match_score DESC);

-- 职位查询匹配到的用户
CREATE INDEX idx_job_user ON job_matching_jobmatchresult(job_id, user_id);

-- 时间范围查询
CREATE INDEX idx_matched_at ON job_matching_jobmatchresult(matched_at);
```

### 2. 查询优化
```python
# 使用 select_related 减少查询次数
results = JobMatchResult.objects.select_related('user', 'job').filter(
    user=request.user
).order_by('-match_score')[:10]
```

### 3. 缓存策略
```python
# 使用 Redis 缓存热门职位的匹配结果
from django.core.cache import cache

cache_key = f"match_result:{user_id}:{job_id}"
result = cache.get(cache_key)
if not result:
    result = calculate_match(user, job)
    cache.set(cache_key, result, timeout=3600)  # 1小时过期
```

---

## 下一步操作建议

### 选项 1：合并到主 ER 图
将局部图集成到 `docs/er_diagram.drawio`，保持文档一致性。

### 选项 2：导出图片
生成 PNG/SVG 格式，便于在答辩 PPT 或文档中引用：
```bash
# 使用 draw.io 命令行工具
drawio -x -f png -o er_partial_match_module.png er_partial_match_module.drawio
```

### 选项 3：生成 Django 模型
根据 ER 图创建完整的 Django 模型代码和数据库迁移文件。

### 选项 4：添加测试数据
创建种子数据（fixtures）用于开发和测试：
```bash
python manage.py loaddata match_module_fixtures.json
```

---

## 参考文档

- [完整 ER 图](./er_diagram.drawio)
- [ER 图优化说明](./ER_DIAGRAM_OPTIMIZED.md)
- [数据库设计文档](./database_design.md)
- [DFD 汇总](./DFD_SUMMARY.md)

---

**文档版本**：v1.0  
**更新时间**：2025-10-19  
**维护者**：GitHub Copilot

### draw.io 文件位置
- `docs/er_partial_match_module.drawio`
- 打开方式：进入 diagrams.net（draw.io），选择 “File → Open From → Device” 并选取上述文件即可。

### 字段与关系说明（简要）
- `User.id`：系统用户主键；`username` 用于登录和展示。
- `UserProfile.user_id`：Profile 与 User 一对一（或可选）联系，承载简历信息、技能自评等。
- `Job.company_id`：职位所属公司；若需要可关联 Company 表。
- `JobSkill`：职位与技能标签的多对多桥表（Django ManyToMany through）。
- `SkillTag`：技能标签库，如“Python”“数据清洗”等。
- `JobMatchResult`：一次匹配结果记录，包含 `match_score` 与 `matched_at`，可扩展 `algorithm_version`、`notes` 等字段。

### 常见边界场景
- 用户/职位被删除：是否保留 JobMatchResult 历史？建议通过设置 `on_delete=models.SET_NULL` 或业务层阻止删除。
- 重复匹配：可在 `JobMatchResult` 上增加 `(user_id, job_id, algorithm_version)` 唯一约束或上层去重。
- 高并发匹配：建议将匹配过程放入异步任务队列（Celery），避免直接阻塞请求线程。

### 下一步可选项
1. 将局部 ER 同步合并到主 ER (`docs/er_diagram.drawio`) 方便统一维护。
2. 导出 PNG/SVG 以便在文档或幻灯片中引用。
3. 提供 `JobMatchResult` Django 模型和迁移示例，落实数据库结构。
4. 在主 ER 文档或 README 中内嵌 Mermaid 片段，方便在线浏览。

请告知希望继续的方向！