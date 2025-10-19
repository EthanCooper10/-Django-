"""
生成匹配模块局部 ER 图的脚本
包含实体：User, UserProfile, Job, JobSkill, SkillTag, JobMatchResult
"""
from xml.sax.saxutils import escape

# 画布配置
PAGE_WIDTH = 1400
PAGE_HEIGHT = 1000
ENTITY_WIDTH = 180
ENTITY_HEIGHT = 70
ATTR_WIDTH = 130
ATTR_HEIGHT = 35
ATTR_ROW_SPACING = 50
ATTR_COL_SPACING = 140
FK_COL_OFFSET = -170
OTHERS_COL_OFFSET = 220
PK_Y_OFFSET = -100

# 属性样式
attr_styles = {
    "pk": "ellipse;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;fontSize=12;fontStyle=5;",
    "fk": "ellipse;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=12;fontStyle=4;dashed=1;dashPattern=4 2;",
    "required": "ellipse;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;fontSize=12;",
    "optional": "ellipse;whiteSpace=wrap;html=1;fillColor=#e1d5e7;strokeColor=#9673a6;fontSize=12;",
}

# 实体样式
entity_styles = {
    "user": "rounded=0;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;strokeWidth=2;fontSize=13;fontStyle=1;",
    "user_profile": "rounded=0;whiteSpace=wrap;html=1;fillColor=#d5e8d4;strokeColor=#82b366;strokeWidth=2;fontSize=13;fontStyle=1;",
    "job": "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;strokeWidth=2;fontSize=13;fontStyle=1;",
    "skill_tag": "rounded=0;whiteSpace=wrap;html=1;fillColor=#e1d5e7;strokeColor=#9673a6;strokeWidth=2;fontSize=13;fontStyle=1;",
    "job_skill": "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;strokeWidth=2;fontSize=13;fontStyle=1;",
    "job_match_result": "rounded=0;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;strokeWidth=2;fontSize=13;fontStyle=1;",
}

# 实体定义
entities = [
    {
        "name": "user",
        "label": "User\n用户",
        "x": 100,
        "y": 100,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "username", "category": "required"},
            {"name": "email", "category": "required"},
        ]
    },
    {
        "name": "user_profile",
        "label": "UserProfile\n用户档案",
        "x": 400,
        "y": 100,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "user_id", "category": "fk"},
            {"name": "phone_number", "category": "optional"},
            {"name": "resume", "category": "optional"},
        ]
    },
    {
        "name": "job",
        "label": "Job\n职位",
        "x": 700,
        "y": 100,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "company_id", "category": "fk"},
            {"name": "title", "category": "required"},
            {"name": "description", "category": "optional"},
        ]
    },
    {
        "name": "skill_tag",
        "label": "SkillTag\n技能标签",
        "x": 1000,
        "y": 400,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "name", "category": "required"},
            {"name": "category", "category": "optional"},
        ]
    },
    {
        "name": "job_skill",
        "label": "JobSkill\n职位技能",
        "x": 700,
        "y": 400,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "job_id", "category": "fk"},
            {"name": "skill_id", "category": "fk"},
            {"name": "required_level", "category": "optional"},
        ]
    },
    {
        "name": "job_match_result",
        "label": "JobMatchResult\n匹配结果",
        "x": 400,
        "y": 550,
        "attributes": [
            {"name": "id", "category": "pk"},
            {"name": "user_id", "category": "fk"},
            {"name": "job_id", "category": "fk"},
            {"name": "match_score", "category": "required"},
            {"name": "matched_at", "category": "required"},
        ]
    },
]

# 关系定义（菱形连接）
relationships = [
    {
        "id": "rel-user-profile",
        "label": "has",
        "from_entity": "user",
        "to_entity": "user_profile",
        "from_card": "1",
        "to_card": "0..1",
    },
    {
        "id": "rel-job-jobskill",
        "label": "requires",
        "from_entity": "job",
        "to_entity": "job_skill",
        "from_card": "1",
        "to_card": "0..*",
    },
    {
        "id": "rel-skill-jobskill",
        "label": "tagged_in",
        "from_entity": "skill_tag",
        "to_entity": "job_skill",
        "from_card": "1",
        "to_card": "0..*",
    },
    {
        "id": "rel-user-match",
        "label": "matched_by",
        "from_entity": "user",
        "to_entity": "job_match_result",
        "from_card": "1",
        "to_card": "0..*",
    },
    {
        "id": "rel-job-match",
        "label": "matched_to",
        "from_entity": "job",
        "to_entity": "job_match_result",
        "from_card": "1",
        "to_card": "0..*",
    },
]


def add_vertex(entity_id, x, y, width, height, value, style):
    """添加矩形实体或属性"""
    return f'''        <mxCell id="{entity_id}" value="{escape(value)}" style="{style}" vertex="1" parent="1">
          <mxGeometry x="{x:.2f}" y="{y:.2f}" width="{width:.2f}" height="{height:.2f}" as="geometry" />
        </mxCell>'''


def add_edge(edge_id, source_id, target_id):
    """添加连线"""
    return f'''        <mxCell id="{edge_id}" style="endArrow=none;html=1;strokeWidth=1;" edge="1" parent="1" source="{source_id}" target="{target_id}">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>'''


def add_note(note_id, x, y, text, color="#666666"):
    """添加注释文本"""
    return f'''        <mxCell id="{note_id}" value="{escape(text)}" style="text;html=1;strokeColor=none;fillColor=none;fontSize=11;fontColor={color};align=left;verticalAlign=middle;" vertex="1" parent="1">
          <mxGeometry x="{x:.2f}" y="{y:.2f}" width="70.00" height="20.00" as="geometry" />
        </mxCell>'''


# 生成 XML 内容
xml_parts = []
xml_parts.append('''<mxfile host="app.diagrams.net" modified="2025-10-19T00:00:00.000Z" agent="Partial ER Generator" version="21.1.0" etag="partial-er-match-v1">
  <diagram id="partial-er-match" name="Match Module Partial ER">
    <mxGraphModel dx="1400" dy="1000" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1400" pageHeight="1000" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />''')

# 添加标题
xml_parts.append('''        <mxCell id="title" value="匹配模块局部 ER 图 (Partial ER - Match Module)" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#333333;" vertex="1" parent="1">
          <mxGeometry x="400.00" y="20.00" width="600.00" height="40.00" as="geometry" />
        </mxCell>''')

# 添加实体和属性
for entity in entities:
    entity_name = entity["name"]
    entity_id = f"entity-{entity_name}"
    entity_x = entity["x"]
    entity_y = entity["y"]
    
    # 添加实体矩形
    style = entity_styles.get(entity_name, entity_styles["user"])
    xml_parts.append(add_vertex(entity_id, entity_x, entity_y, ENTITY_WIDTH, ENTITY_HEIGHT, entity["label"], style))
    
    # 添加属性
    pk_attrs = [a for a in entity["attributes"] if a["category"] == "pk"]
    fk_attrs = [a for a in entity["attributes"] if a["category"] == "fk"]
    other_attrs = [a for a in entity["attributes"] if a["category"] not in ["pk", "fk"]]
    
    # PK 属性 - 在实体上方
    for i, attr in enumerate(pk_attrs):
        attr_id = f"attr-{entity_name}-{attr['name']}"
        attr_x = entity_x + (ENTITY_WIDTH - ATTR_WIDTH) / 2
        attr_y = entity_y + PK_Y_OFFSET
        style = attr_styles["pk"]
        xml_parts.append(add_vertex(attr_id, attr_x, attr_y, ATTR_WIDTH, ATTR_HEIGHT, attr["name"], style))
        xml_parts.append(add_edge(f"edge-{entity_name}-{attr['name']}", entity_id, attr_id))
    
    # FK 属性 - 在实体左侧
    for i, attr in enumerate(fk_attrs):
        attr_id = f"attr-{entity_name}-{attr['name']}"
        attr_x = entity_x + FK_COL_OFFSET
        attr_y = entity_y + i * ATTR_ROW_SPACING
        style = attr_styles["fk"]
        xml_parts.append(add_vertex(attr_id, attr_x, attr_y, ATTR_WIDTH, ATTR_HEIGHT, attr["name"], style))
        xml_parts.append(add_edge(f"edge-{entity_name}-{attr['name']}", entity_id, attr_id))
        
        # 添加 FK 注释
        note_id = f"note-{entity_name}-{attr['name']}"
        note_x = entity_x + FK_COL_OFFSET + ATTR_WIDTH + 5
        note_y = attr_y + 5
        xml_parts.append(add_note(note_id, note_x, note_y, "(FK)", "#d79b00"))
    
    # 其他属性 - 在实体右侧
    for i, attr in enumerate(other_attrs):
        attr_id = f"attr-{entity_name}-{attr['name']}"
        attr_x = entity_x + ENTITY_WIDTH + 20
        attr_y = entity_y + i * ATTR_ROW_SPACING
        style = attr_styles[attr["category"]]
        xml_parts.append(add_vertex(attr_id, attr_x, attr_y, ATTR_WIDTH, ATTR_HEIGHT, attr["name"], style))
        xml_parts.append(add_edge(f"edge-{entity_name}-{attr['name']}", entity_id, attr_id))

# 添加关系 (简化为直线连接，不绘制菱形)
for rel in relationships:
    rel_id = rel["id"]
    from_id = f"entity-{rel['from_entity']}"
    to_id = f"entity-{rel['to_entity']}"
    
    # 创建关系连线
    xml_parts.append(f'''        <mxCell id="{rel_id}" value="{escape(rel['label'])}" style="endArrow=none;html=1;strokeWidth=2;strokeColor=#666666;" edge="1" parent="1" source="{from_id}" target="{to_id}">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>''')

# 添加图例
legend_x = 50
legend_y = 800
xml_parts.append(f'''        <mxCell id="legend-container-partial" value="图例 (Legend)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#666666;strokeWidth=1;fontSize=12;fontStyle=1;align=center;verticalAlign=top;" vertex="1" parent="1">
          <mxGeometry x="{legend_x}" y="{legend_y}" width="500.00" height="120.00" as="geometry" />
        </mxCell>''')

legend_items = [
    ("legend-pk-partial", legend_x + 20, legend_y + 30, "主键 (PK)", attr_styles["pk"]),
    ("legend-fk-partial", legend_x + 170, legend_y + 30, "外键 (FK)", attr_styles["fk"]),
    ("legend-req-partial", legend_x + 320, legend_y + 30, "必填字段", attr_styles["required"]),
    ("legend-opt-partial", legend_x + 20, legend_y + 70, "可选字段", attr_styles["optional"]),
]

for item_id, x, y, label, style in legend_items:
    xml_parts.append(add_vertex(item_id, x, y, 130, 30, label, style))

# 添加说明
xml_parts.append(f'''        <mxCell id="note-desc-partial" value="本图仅展示匹配模块核心实体及其关系&#xa;完整 ER 图请参考 er_diagram.drawio" style="text;html=1;strokeColor=none;fillColor=none;fontSize=11;fontColor=#666666;align=left;verticalAlign=top;" vertex="1" parent="1">
          <mxGeometry x="{legend_x + 520}" y="{legend_y + 10}" width="300.00" height="60.00" as="geometry" />
        </mxCell>''')

# 结束 XML
xml_parts.append('''      </root>
    </mxGraphModel>
  </diagram>
</mxfile>''')

# 写入文件
output_path = "/workspaces/codespaces-django/recruitment-visualization-system/docs/er_partial_match_module.drawio"
with open(output_path, "w", encoding="utf-8") as f:
    f.write("\n".join(xml_parts))

print(f"✅ 局部 ER 图已生成: {output_path}")
print(f"📊 包含 {len(entities)} 个实体，{len(relationships)} 个关系")
print("🔗 可在 https://app.diagrams.net 打开此文件进行查看和编辑")
