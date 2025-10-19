import math
from xml.sax.saxutils import escape

PAGE_WIDTH = 3200
PAGE_HEIGHT = 1800
ENTITY_WIDTH = 180
ENTITY_HEIGHT = 70
ATTR_WIDTH = 130
ATTR_HEIGHT = 35
ATTR_ROW_SPACING = 50
ATTR_COL_SPACING = 140
FK_COL_OFFSET = -170
OTHERS_COL_OFFSET = 220
PK_Y_OFFSET = -100

attr_styles = {
    "pk": "ellipse;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;fontSize=12;fontStyle=5;",
    "fk": "ellipse;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=12;fontStyle=4;dashed=1;dashPattern=4 2;",
    "required": "ellipse;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;fontSize=12;",
    "optional": "ellipse;whiteSpace=wrap;html=1;fillColor=#e1d5e7;strokeColor=#9673a6;fontSize=12;",
}

entity_styles = {
    "user": "rounded=0;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;strokeWidth=2;fontSize=13;fontStyle=1;",
    "user_profile": "rounded=0;whiteSpace=wrap;html=1;fillColor=#d5e8d4;strokeColor=#82b366;strokeWidth=2;fontSize=13;fontStyle=1;",
    "user_skill": "rounded=0;whiteSpace=wrap;html=1;fillColor=#d5e8d4;strokeColor=#82b366;strokeWidth=2;fontSize=13;fontStyle=1;",
    "salary_expectation": "rounded=0;whiteSpace=wrap;html=1;fillColor=#d5e8d4;strokeColor=#82b366;strokeWidth=2;fontSize=13;fontStyle=1;",
    "company": "rounded=0;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;strokeWidth=2;fontSize=13;fontStyle=1;",
    "job": "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;strokeWidth=2;fontSize=13;fontStyle=1;",
    "skill_tag": "rounded=0;whiteSpace=wrap;html=1;fillColor=#e1d5e7;strokeColor=#9673a6;strokeWidth=2;fontSize=13;fontStyle=1;",
    "job_skill": "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;strokeWidth=2;fontSize=13;fontStyle=1;",
    "job_match_result": "rounded=0;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;strokeWidth=2;fontSize=13;fontStyle=1;",
    "uploaded_file": "rounded=0;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#666666;strokeWidth=2;fontSize=13;fontStyle=1;",
    "job_analysis": "rounded=0;whiteSpace=wrap;html=1;fillColor=#fff9e6;strokeColor=#d6b656;strokeWidth=2;fontSize=13;fontStyle=1;",
    "skill_analysis": "rounded=0;whiteSpace=wrap;html=1;fillColor=#fff9e6;strokeColor=#d6b656;strokeWidth=2;fontSize=13;fontStyle=1;",
}

entities = [
    {
        "name": "user",
        "label": "User\n用户",
        "x": 300,
        "y": 300,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "username", "category": "required"},
            {"name": "password", "category": "required"},
            {"name": "email", "category": "required"},
            {"name": "is_active", "category": "required"},
            {"name": "is_staff", "category": "required"},
            {"name": "date_joined", "category": "required"},
        ],
    },
    {
        "name": "user_profile",
        "label": "UserProfile\n用户档案",
        "x": 900,
        "y": 300,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "user_id", "category": "fk", "note": "1:1"},
            {"name": "phone_number", "category": "optional"},
            {"name": "resume", "category": "optional"},
            {"name": "personal_summary", "category": "optional"},
        ],
    },
    {
        "name": "user_skill",
        "label": "UserSkill\n用户技能",
        "x": 300,
        "y": 700,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "user_profile_id", "category": "fk"},
            {"name": "skill_name", "category": "required"},
            {"name": "proficiency_level", "category": "required"},
            {"name": "years_of_experience", "category": "required"},
        ],
    },
    {
        "name": "salary_expectation",
        "label": "SalaryExpectation\n薪资期望",
        "x": 900,
        "y": 700,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "user_profile_id", "category": "fk", "note": "1:1"},
            {"name": "min_salary", "category": "required"},
            {"name": "max_salary", "category": "required"},
            {"name": "expected_position", "category": "required"},
            {"name": "expected_city", "category": "required"},
        ],
    },
    {
        "name": "company",
        "label": "Company\n公司",
        "x": 2100,
        "y": 300,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "name", "category": "required"},
            {"name": "industry", "category": "required"},
            {"name": "website", "category": "optional"},
        ],
    },
    {
        "name": "job",
        "label": "Job\n职位",
        "x": 2100,
        "y": 700,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "company_id", "category": "fk"},
            {"name": "title", "category": "required"},
            {"name": "description", "category": "required"},
            {"name": "location", "category": "required"},
            {"name": "salary", "category": "required"},
            {"name": "posted_date", "category": "required"},
        ],
    },
    {
        "name": "skill_tag",
        "label": "SkillTag\n技能标签",
        "x": 1500,
        "y": 1100,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "name", "category": "required"},
        ],
    },
    {
        "name": "job_skill",
        "label": "JobSkill\n职位技能",
        "x": 2100,
        "y": 1100,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "job_id", "category": "fk"},
            {"name": "skill_id", "category": "fk"},
        ],
    },
    {
        "name": "job_match_result",
        "label": "JobMatchResult\n匹配结果",
        "x": 1500,
        "y": 700,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "user_id", "category": "fk"},
            {"name": "job_id", "category": "fk"},
            {"name": "match_score", "category": "required"},
            {"name": "skill_match_score", "category": "required"},
            {"name": "salary_match_score", "category": "required"},
            {"name": "is_bookmarked", "category": "required"},
            {"name": "created_at", "category": "required"},
        ],
    },
    {
        "name": "uploaded_file",
        "label": "UploadedFile\n上传文件",
        "x": 300,
        "y": 1100,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "user_id", "category": "fk"},
            {"name": "file_type", "category": "required"},
            {"name": "file_size", "category": "required"},
            {"name": "status", "category": "required"},
            {"name": "total_rows", "category": "required"},
            {"name": "uploaded_at", "category": "required"},
        ],
    },
    {
        "name": "job_analysis",
        "label": "JobAnalysis\n职位分析",
        "x": 2700,
        "y": 620,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "job_id", "category": "fk"},
            {"name": "total_postings", "category": "required"},
            {"name": "average_salary", "category": "required"},
            {"name": "skills_required", "category": "optional"},
            {"name": "generated_at", "category": "required"},
        ],
    },
    {
        "name": "salary_analysis",
        "label": "SalaryAnalysis\n薪资分析",
        "x": 2700,
        "y": 780,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "job_id", "category": "fk"},
            {"name": "salary_range_min", "category": "required"},
            {"name": "salary_range_max", "category": "required"},
            {"name": "generated_at", "category": "required"},
        ],
    },
    {
        "name": "company_analysis",
        "label": "CompanyAnalysis\n公司分析",
        "x": 2700,
        "y": 940,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "company_id", "category": "fk"},
            {"name": "total_postings", "category": "required"},
            {"name": "average_salary", "category": "required"},
            {"name": "generated_at", "category": "required"},
        ],
    },
    {
        "name": "skill_analysis",
        "label": "SkillAnalysis\n技能分析",
        "x": 2700,
        "y": 1100,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "skill_id", "category": "fk"},
            {"name": "demand_level", "category": "required"},
            {"name": "average_salary", "category": "required"},
            {"name": "generated_at", "category": "required"},
        ],
    },
]

relationships = [
    {"id": "rel-has-profile", "label": "has\n拥有", "entities": ["user", "user_profile"], "position": (600, 400), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-has-skill", "label": "has\n拥有", "entities": ["user_profile", "user_skill"], "position": (600, 600), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-has-salary", "label": "sets\n设置", "entities": ["user_profile", "salary_expectation"], "position": (900, 550), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-publishes", "label": "publishes\n发布", "entities": ["company", "job"], "position": (2100, 500), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-requires", "label": "requires\n要求", "entities": ["job", "job_skill"], "position": (2100, 900), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-refers", "label": "refers\n关联", "entities": ["job_skill", "skill_tag"], "position": (1800, 1100), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-matches", "label": "matches\n匹配", "entities": ["user", "job_match_result"], "position": (900, 500), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-matches-job", "label": "for\n针对", "entities": ["job_match_result", "job"], "position": (1800, 700), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-uploads", "label": "uploads\n上传", "entities": ["user", "uploaded_file"], "position": (300, 700), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-job-analysis", "label": "analyzes\n分析", "entities": ["job", "job_analysis"], "position": (2400, 650), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-job-salary", "label": "salary\n薪资", "entities": ["job", "salary_analysis"], "position": (2400, 820), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-company-analysis", "label": "analysis\n分析", "entities": ["company", "company_analysis"], "position": (2400, 980), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
    {"id": "rel-skill-analysis", "label": "analysis\n分析", "entities": ["skill_tag", "skill_analysis"], "position": (2400, 1140), "style": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;"},
]

cardinalities = [
    ("user", "rel-has-profile", "1"),
    ("rel-has-profile", "user_profile", "1"),
    ("user_profile", "rel-has-skill", "1"),
    ("rel-has-skill", "user_skill", "N"),
    ("user_profile", "rel-has-salary", "1"),
    ("rel-has-salary", "salary_expectation", "1"),
    ("company", "rel-publishes", "1"),
    ("rel-publishes", "job", "N"),
    ("job", "rel-requires", "1"),
    ("rel-requires", "job_skill", "N"),
    ("job_skill", "rel-refers", "N"),
    ("rel-refers", "skill_tag", "1"),
    ("user", "rel-matches", "1"),
    ("rel-matches", "job_match_result", "N"),
    ("job_match_result", "rel-matches-job", "N"),
    ("rel-matches-job", "job", "1"),
    ("user", "rel-uploads", "1"),
    ("rel-uploads", "uploaded_file", "N"),
    ("job", "rel-job-analysis", "1"),
    ("rel-job-analysis", "job_analysis", "N"),
    ("job", "rel-job-salary", "1"),
    ("rel-job-salary", "salary_analysis", "N"),
    ("company", "rel-company-analysis", "1"),
    ("rel-company-analysis", "company_analysis", "N"),
    ("skill_tag", "rel-skill-analysis", "1"),
    ("rel-skill-analysis", "skill_analysis", "N"),
]

entity_centers = {}

cells = []

cells.append('        <mxCell id="0" />')
cells.append('        <mxCell id="1" parent="0" />')


def xml_escape(value: str) -> str:
    return escape(value).replace('\"', '&quot;').replace("'", "&apos;")


def add_vertex(cell_id: str, value: str, style: str, x: float, y: float, width: float, height: float, parent: str = "1"):
    cells.append(f'        <mxCell id="{cell_id}" value="{xml_escape(value)}" style="{style}" vertex="1" parent="{parent}">')
    cells.append(f'          <mxGeometry x="{x:.2f}" y="{y:.2f}" width="{width:.2f}" height="{height:.2f}" as="geometry" />')
    cells.append('        </mxCell>')


def add_edge(cell_id: str, source: str, target: str, value: str = "", style: str = "endArrow=none;html=1;strokeWidth=2;fontSize=12;fontColor=#d79b00;", parent: str = "1"):
    val_attr = f' value="{xml_escape(value)}"' if value else ""
    cells.append(f'        <mxCell id="{cell_id}"{val_attr} style="{style}" edge="1" parent="{parent}" source="{source}" target="{target}">')
    cells.append('          <mxGeometry relative="1" as="geometry" />')
    cells.append('        </mxCell>')


def sanitize(name: str) -> str:
    return name.replace(' ', '_').replace('/', '_')


for entity in entities:
    ex = entity["x"]
    ey = entity["y"]
    name = entity["name"]
    label = entity["label"]
    style = entity_styles.get(name, entity_styles["user"])
    add_vertex(f'entity-{name}', label, style, ex, ey, ENTITY_WIDTH, ENTITY_HEIGHT)
    cx = ex + ENTITY_WIDTH / 2
    cy = ey + ENTITY_HEIGHT / 2
    entity_centers[name] = (cx, cy)

    attrs = entity["attributes"]
    pk_attrs = [a for a in attrs if a["category"] == "pk"]
    fk_attrs = [a for a in attrs if a["category"] == "fk"]
    other_attrs = [a for a in attrs if a["category"] not in {"pk", "fk"}]

    # Place PK attributes above entity
    if pk_attrs:
        spacing = 160
        start_offset = -spacing * (len(pk_attrs) - 1) / 2
        for idx, attr in enumerate(pk_attrs):
            ax = cx - ATTR_WIDTH / 2 + start_offset + idx * spacing
            ay = ey + PK_Y_OFFSET
            aid = f'attr-{name}-{sanitize(attr["name"])}'
            add_vertex(aid, attr["name"], attr_styles[attr["category"]], ax, ay, ATTR_WIDTH, ATTR_HEIGHT)
            add_edge(f'edge-{name}-{sanitize(attr["name"])}', f'entity-{name}', aid, style="endArrow=none;html=1;strokeWidth=1;")

    # Place FK attributes to the left
    if fk_attrs:
        for idx, attr in enumerate(fk_attrs):
            ax = ex + FK_COL_OFFSET
            ay = ey + idx * ATTR_ROW_SPACING
            aid = f'attr-{name}-{sanitize(attr["name"])}'
            add_vertex(aid, attr["name"], attr_styles[attr["category"]], ax, ay, ATTR_WIDTH, ATTR_HEIGHT)
            add_edge(f'edge-{name}-{sanitize(attr["name"])}', f'entity-{name}', aid, style="endArrow=none;html=1;strokeWidth=1;")
            if attr.get("note"):
                note_id = f'note-{name}-{sanitize(attr["name"])}'
                note_style = "text;html=1;strokeColor=none;fillColor=none;fontSize=11;fontColor=#d79b00;align=left;verticalAlign=middle;"
                add_vertex(note_id, f'({attr["note"]})', note_style, ax + ATTR_WIDTH + 5, ay + 5, 70, 20)

    # Place remaining attributes to the right in columns
    if other_attrs:
        total = len(other_attrs)
        columns = 3 if total > 8 else (2 if total > 4 else 1)
        for idx, attr in enumerate(other_attrs):
            col = idx % columns
            row = idx // columns
            ax = ex + ENTITY_WIDTH + 40 + col * ATTR_COL_SPACING
            ay = ey + row * ATTR_ROW_SPACING
            aid = f'attr-{name}-{sanitize(attr["name"])}'
            add_vertex(aid, attr["name"], attr_styles[attr["category"]], ax, ay, ATTR_WIDTH, ATTR_HEIGHT)
            add_edge(f'edge-{name}-{sanitize(attr["name"])}', f'entity-{name}', aid, style="endArrow=none;html=1;strokeWidth=1;")

# Add relationships
for rel in relationships:
    rx, ry = rel["position"]
    add_vertex(rel["id"], rel["label"], rel["style"], rx - 60, ry - 50, 120, 100)

# Add relationship edges with cardinalities
for idx, (source, target, card) in enumerate(cardinalities, start=1):
    src_id = f'entity-{source}' if not source.startswith('rel-') else source
    tgt_id = f'entity-{target}' if not target.startswith('rel-') else target
    add_edge(f'rel-edge-{idx}', src_id, tgt_id, card)

# Logical mapping dashed edge between user_skill and job_skill entities
add_edge('logical-map', 'entity-user_skill', 'entity-job_skill', value='logical mapping', style='endArrow=none;html=1;strokeWidth=2;dashed=1;dashPattern=6 4;fontSize=12;fontColor=#666666;')

# Title and subtitle
add_vertex('title', 'Recruitment Visualization System - ER Diagram', 'text;html=1;strokeColor=none;fillColor=none;fontSize=28;fontStyle=1;align=center;verticalAlign=middle;', 800, 50, 1800, 45)
add_vertex('subtitle', '网络招聘数据可视化分析系统 - 实体关系图', 'text;html=1;strokeColor=none;fillColor=none;fontSize=18;fontColor=#555555;align=center;verticalAlign=middle;', 800, 100, 1800, 35)
add_vertex('info', '12 Entities | 9 Relationships | Based on Actual Code', 'text;html=1;strokeColor=none;fillColor=none;fontSize=14;fontColor=#999999;align=center;verticalAlign=middle;', 800, 140, 1800, 25)

# Legend panel
add_vertex('legend-container', '', 'rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#999999;strokeWidth=1;', 100, 200, 450, 300)
add_vertex('legend-title', 'Legend 图例', 'text;html=1;strokeColor=none;fillColor=none;fontSize=16;fontStyle=1;align=left;verticalAlign=top;', 120, 220, 200, 30)

# Legend items - Entity types
add_vertex('legend-user', 'User Module\n用户模块', 'rounded=0;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;fontSize=11;fontStyle=1;', 120, 260, 120, 40)
add_vertex('legend-job', 'Job Module\n职位模块', 'rounded=0;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;fontStyle=1;', 260, 260, 120, 40)
add_vertex('legend-match', 'Match Module\n匹配模块', 'rounded=0;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;fontSize=11;fontStyle=1;', 400, 260, 120, 40)

# Legend items - Attributes
add_vertex('legend-attribute-pk', 'Primary Key 主键', attr_styles['pk'], 120, 320, 130, 35)
add_vertex('legend-attribute-fk', 'Foreign Key 外键', attr_styles['fk'], 270, 320, 130, 35)
add_vertex('legend-attribute-required', 'Required 必填', attr_styles['required'], 120, 370, 130, 35)
add_vertex('legend-attribute-optional', 'Optional 可选', attr_styles['optional'], 270, 370, 130, 35)

# Legend items - Relationships
add_vertex('legend-rel', 'Relationship\n关系', 'rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=11;', 430, 350, 90, 60)
add_vertex('legend-card', 'Cardinality: 1 / N / 1:1', 'text;html=1;strokeColor=none;fillColor=none;fontSize=11;align=left;verticalAlign=middle;', 120, 425, 180, 25)

# Notes box
add_vertex('notes-box', '', 'rounded=1;whiteSpace=wrap;html=1;fillColor=#fff9e6;strokeColor=#d79b00;strokeWidth=1;', 100, 1400, 450, 200)
add_vertex('notes-title', '📝 Design Notes 设计说明', 'text;html=1;strokeColor=none;fillColor=none;fontSize=14;fontStyle=1;align=left;verticalAlign=top;', 120, 1420, 400, 25)
add_vertex('notes-text', '✓ 基于实际代码生成（Django models）\n✓ 核心业务：用户-技能-职位-匹配\n✓ 新增 JobMatchResult 存储匹配结果\n✓ 外键关系遵循 CASCADE/SET NULL\n✓ 1:1 关系标记于外键属性旁\n✓ 适用于本科毕业设计答辩', 'text;html=1;strokeColor=none;fillColor=none;fontSize=12;align=left;verticalAlign=top;', 120, 1450, 410, 140)

# Module labels
add_vertex('module-user', '👤 User Module 用户模块', 'text;html=1;strokeColor=none;fillColor=#dae8fc;fontSize=15;fontStyle=1;align=center;verticalAlign=middle;rounded=1;', 600, 200, 280, 40)
add_vertex('module-job', '💼 Job Module 职位模块', 'text;html=1;strokeColor=none;fillColor=#ffe6cc;fontSize=15;fontStyle=1;align=center;verticalAlign=middle;rounded=1;', 2100, 200, 280, 40)
add_vertex('module-match', '🎯 Match Module 匹配模块', 'text;html=1;strokeColor=none;fillColor=#f8cecc;fontSize=15;fontStyle=1;align=center;verticalAlign=middle;rounded=1;', 1350, 200, 300, 40)
add_vertex('module-analysis', '📊 Analysis Module 分析模块', 'text;html=1;strokeColor=none;fillColor=#fff9e6;fontSize=15;fontStyle=1;align=center;verticalAlign=middle;rounded=1;', 2550, 200, 300, 40)

# Version block
add_vertex('version', 'Version: v2.0 | Date: 2025-10-18 | Optimized for Graduation Design', 'text;html=1;strokeColor=none;fillColor=none;fontSize=11;align=right;verticalAlign=bottom;fontColor=#999999;', 1800, 1550, 1000, 25)


xml_content = '\n'.join(cells)

mxfile = f"""<mxfile host=\"app.diagrams.net\" modified=\"2025-10-18T00:00:00.000Z\" agent=\"Draw.io Python Generator\" version=\"21.1.0\" etag=\"recruitment-erd-v2\">
  <diagram id=\"recruitment-erd\" name=\"Recruitment ERD\">
    <mxGraphModel dx=\"1600\" dy=\"1200\" grid=\"1\" gridSize=\"10\" guides=\"1\" tooltips=\"1\" connect=\"1\" arrows=\"1\" fold=\"1\" page=\"1\" pageScale=\"1\" pageWidth=\"{PAGE_WIDTH}\" pageHeight=\"{PAGE_HEIGHT}\" math=\"0\" shadow=\"0\">
      <root>
{xml_content}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
"""

with open('/workspaces/codespaces-django/recruitment-visualization-system/docs/er_diagram.drawio', 'w', encoding='utf-8') as fp:
    fp.write(mxfile)

print('ER diagram generated at docs/er_diagram.drawio')
