# 招聘可视化系统 - 20个功能模块流程图目录

## 📋 流程图文件清单

### **模块1: 用户认证功能模块**
1. ✅ `flowchart_1_1_user_registration.drawio` - 1.1 用户注册功能
2. ✅ `flowchart_1_2_user_login.drawio` - 1.2 用户登录功能  
3. ✅ `flowchart_1_3_user_info_management.drawio` - 1.3 用户信息管理

### **模块2: 个人资料管理模块**
4. ✅ `flowchart_2_1_skill_profile.drawio` - 2.1 技能档案管理
5. ✅ `flowchart_2_2_salary_expectation.drawio` - 2.2 薪资期望设置
6. ✅ `flowchart_2_3_personal_info_maintenance.drawio` - 2.3 个人信息维护

### **模块3: 职位匹配分析模块**
7. ✅ `flowchart_3_1_skill_matching_algorithm.drawio` - 3.1 技能匹配算法
8. ✅ `flowchart_3_2_match_result_generation.drawio` - 3.2 匹配结果生成
9. ✅ `flowchart_3_3_match_report_export.drawio` - 3.3 匹配报告导出

### **模块4: 数据采集处理模块**
10. ✅ `flowchart_4_1_crawler_data_collection.drawio` - 4.1 爬虫数据采集 ⭐
11. ✅ `flowchart_4_2_data_upload.drawio` - 4.2 数据上传功能
12. ✅ `flowchart_4_3_data_validation.drawio` - 4.3 数据格式验证
13. ✅ `flowchart_4_4_data_cleaning.drawio` - 4.4 数据清洗处理

### **模块5: 数据分析可视化模块**
14. ✅ `flowchart_5_1_overall_job_analysis.drawio` - 5.1 职位总体分析
15. ✅ `flowchart_5_2_skill_demand_analysis.drawio` - 5.2 技能需求分析
16. ✅ `flowchart_5_3_salary_level_analysis.drawio` - 5.3 薪资水平分析
17. ✅ `flowchart_5_4_company_competition_analysis.drawio` - 5.4 公司竞争分析

### **模块6: 系统后台管理模块**
18. ✅ `flowchart_6_1_user_permission_management.drawio` - 6.1 用户权限管理
19. ✅ `flowchart_6_2_database_management.drawio` - 6.2 数据库管理
20. ✅ `flowchart_6_3_system_config.drawio` - 6.3 系统参数配置

---

## 📐 流程图符号规范

### **标准流程图符号**
- **开始/结束**: 圆角矩形（绿色）
- **处理过程**: 矩形（紫色）
- **判断**: 菱形（黄色）
- **输入/输出**: 平行四边形（蓝色/绿色）
- **数据存储**: 圆柱体（红色）
- **连接线**: 带箭头直线

### **设计原则**
1. 自顶向下，清晰易读
2. 判断分支明确标注"是/否"
3. 包含异常处理流程
4. 关键数据库操作使用圆柱体符号
5. 符合软件工程规范（GB/T 1526-1989）

---

## 🔧 工具说明
- **绘图工具**: draw.io (diagrams.net)
- **文件格式**: `.drawio` (XML格式)
- **导出格式**: 可导出为 PNG/PDF/SVG

---

## 📝 使用说明
1. 使用 draw.io 或兼容工具打开 `.drawio` 文件
2. 每个流程图独立完整，展示该功能的详细执行步骤
3. 包含正常流程和异常处理流程
4. 标注关键数据流和数据库交互

---

## 🎯 流程图关键特点

### **1.1 用户注册功能**
- 包含完整的用户名/邮箱/密码验证流程
- 图形验证码防机器注册
- 密码加密存储(bcrypt/SHA256)
- 邮件激活机制

### **1.2 用户登录功能**
- 多因素认证(MFA)支持
- 登录失败次数限制(≥5次锁定15分钟)
- JWT令牌生成
- 会话管理和审计日志

### **3.1 技能匹配算法**
- TF-IDF技能向量化
- 余弦相似度计算
- 权重系数动态调整
- 返回匹配度评分

### **4.1 爬虫数据采集** ⭐
- 反爬虫检测处理
- URL队列管理
- HTML页面解析
- 数据临时存储

### **5.1-5.4 数据可视化模块**
- 多维度统计分析(行业/城市/薪资/公司)
- 丰富的图表类型(饼图/柱状图/热力图/箱线图/雷达图)
- 时间序列趋势分析
- TOP榜单生成

---

**生成日期**: 2025-10-15 15:00  
**状态**: ✅ 全部完成（20/20）  
**文件总数**: 20个.drawio文件 + 2个Python脚本 + 1个README
