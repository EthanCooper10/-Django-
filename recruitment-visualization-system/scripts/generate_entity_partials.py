#!/usr/bin/env python3
"""
Generate per-entity (one model per file) ER diagrams in Draw.io (.drawio) format
for all Django models in the project. Output files are written to docs/er_partials/.

Each diagram focuses on a single entity:
- A rectangle for the model (app_label.ModelName)
- Ellipses for scalar fields (name: type)
- Dashed ellipses for FK/OneToOne (name -> RelatedModel)
- Optional notes for reverse relations and ManyToMany

This script is self-contained and safe to run repeatedly.
"""
import os
import sys
from pathlib import Path
from datetime import datetime


def ensure_project_on_path():
    # Add project root to sys.path so `config.settings` can be imported
    here = Path(__file__).resolve()
    project_root = here.parent.parent  # recruitment-visualization-system/
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))


def setup_django():
    # Some environments may miss dj_database_url even if settings import it.
    # Provide a tiny shim to avoid ImportError if not installed.
    try:
        import dj_database_url  # type: ignore
    except Exception:  # pragma: no cover
        import types
        shim = types.ModuleType("dj_database_url")
        def _config(default=None, *_, **__):
            return {"ENGINE": "django.db.backends.sqlite3", "NAME": "db.sqlite3"}
        shim.config = _config  # type: ignore
        sys.modules["dj_database_url"] = shim

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    import django
    django.setup()


def collect_models(app_prefixes=None, model_whitelist=None):
    from django.apps import apps
    # Exclude Django contrib models for clarity; include only our apps.*
    models = []
    for model in apps.get_models(include_auto_created=False):
        app_label = model._meta.app_label
        app_module = getattr(model, "__module__", "")
        if not app_module.startswith("apps."):
            continue
        # Filter by app module prefix if provided, e.g., ["apps.job_matching"]
        if app_prefixes:
            if not any(app_module.startswith(pfx) for pfx in app_prefixes):
                continue
        # Filter by model whitelist if provided, e.g., ["job_matching.Job", "job_matching.Company"]
        if model_whitelist:
            key = f"{app_label}.{model.__name__}"
            if key not in model_whitelist:
                continue
        models.append(model)
    return models


def drawio_header(page_name="第 1 页", page_width=1600, page_height=1200):
    return (
        f"<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
        f"<mxfile host=\"app.diagrams.net\" agent=\"Copilot-Generator\" version=\"28.2.7\">\n"
        f"  <diagram name=\"{page_name}\" id=\"{datetime.utcnow().timestamp():.0f}\">\n"
        f"    <mxGraphModel dx=\"1200\" dy=\"1200\" grid=\"1\" gridSize=\"10\" guides=\"1\" tooltips=\"1\" connect=\"1\" arrows=\"1\" fold=\"1\" page=\"1\" pageScale=\"1\" pageWidth=\"{page_width}\" pageHeight=\"{page_height}\" math=\"0\" shadow=\"0\">\n"
        f"      <root>\n"
        f"        <mxCell id=\"0\" />\n"
        f"        <mxCell id=\"1\" parent=\"0\" />\n"
    )


def drawio_footer():
    return (
        "      </root>\n"
        "    </mxGraphModel>\n"
        "  </diagram>\n"
        "</mxfile>\n"
    )


def style_entity():
    return "rounded=0;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;strokeWidth=2;fontSize=13;fontStyle=1;"


def style_attr(normal=True):
    if normal:
        return "ellipse;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;fontSize=12;"
    else:
        return "ellipse;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=12;fontStyle=4;dashed=1;dashPattern=4 2;"


def style_edge():
    return "endArrow=none;html=1;strokeWidth=1;"


def gen_entity_diagram(model, out_dir: Path):

    app_label = model._meta.app_label
    name = model.__name__
    title = f"{app_label}.{name}"

    # Base coordinates
    x_entity, y_entity, w_entity, h_entity = 420, 120, 240, 80
    x_left, x_right = 140, 760
    y_start, v_gap = 80, 50

    xml = []
    xml.append(drawio_header(page_name=title))

    # entity node
    entity_id = f"entity-{app_label}-{name}"
    xml.append(
        f"        <mxCell id=\"{entity_id}\" value=\"{name}\" style=\"{style_entity()}\" vertex=\"1\" parent=\"1\">\n"
        f"          <mxGeometry x=\"{x_entity}\" y=\"{y_entity}\" width=\"{w_entity}\" height=\"{h_entity}\" as=\"geometry\" />\n"
        f"        </mxCell>\n"
    )

    # fields
    attr_index_left = 0
    attr_index_right = 0
    uid = 0

    def add_attr(label, is_fk=False, side="left"):
        nonlocal uid, attr_index_left, attr_index_right
        uid += 1
        attr_id = f"attr-{app_label}-{name}-{uid}"
        edge_id = f"edge-{app_label}-{name}-{uid}"
        style = style_attr(normal=not is_fk)
        if side == "left":
            x = x_left
            y = y_start + attr_index_left * v_gap
            attr_index_left += 1
        else:
            x = x_right
            y = y_start + attr_index_right * v_gap
            attr_index_right += 1
        xml.append(
            f"        <mxCell id=\"{attr_id}\" value=\"{label}\" style=\"{style}\" vertex=\"1\" parent=\"1\">\n"
            f"          <mxGeometry x=\"{x}\" y=\"{y}\" width=\"180\" height=\"36\" as=\"geometry\" />\n"
            f"        </mxCell>\n"
        )
        xml.append(
            f"        <mxCell id=\"{edge_id}\" style=\"{style_edge()}\" edge=\"1\" parent=\"1\" source=\"{entity_id}\" target=\"{attr_id}\">\n"
            f"          <mxGeometry relative=\"1\" as=\"geometry\" />\n"
            f"        </mxCell>\n"
        )

    # Primary key or id
    pk_field = model._meta.pk
    if pk_field is not None:
        add_attr(f"{pk_field.name} (PK)", is_fk=False, side="left")

    # Regular and relation fields
    for field in model._meta.get_fields():
        # Skip auto and reverse relations unless explicitly useful
        if getattr(field, "auto_created", False) and not getattr(field, "concrete", False):
            continue

        # Many-to-many through auto table can be noisy; we just note M2M names as note-like attributes
        if field.many_to_many:
            # Only include forward m2m, not reverse
            if hasattr(field, "remote_field") and getattr(field.remote_field, "model", None):
                related = field.remote_field.model
                label = f"m2m: {field.name} -> {related._meta.object_name}"
                add_attr(label, is_fk=True, side="right")
            continue

        # One-to-many reverse (related manager)
        if field.one_to_many and not field.concrete:
            related = field.related_model
            label = f"reverse: {related._meta.object_name} set"
            add_attr(label, is_fk=True, side="right")
            continue

        # Normal concrete fields
        if hasattr(field, "is_relation") and field.is_relation:
            # FK / OneToOne
            if getattr(field, "many_to_one", False) or getattr(field, "one_to_one", False):
                related = field.related_model
                label = f"{field.name} -> {related._meta.object_name}"
                add_attr(label, is_fk=True, side="right")
                continue

        # scalar
        if getattr(field, "concrete", False):
            # Best-effort type name
            ftype = field.get_internal_type() if hasattr(field, "get_internal_type") else type(field).__name__
            # avoid duplicating primary key already added
            if pk_field is not None and field.name == pk_field.name:
                continue
            add_attr(f"{field.name}: {ftype}", is_fk=False, side="left")

    # Unique together note
    ut = getattr(model._meta, "unique_together", ()) or ()
    if ut:
        note = ", ".join(["+".join(group) for group in ut])
        add_attr(f"unique_together: {note}", is_fk=True, side="right")

    # Write file
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{app_label}.{name}.drawio"
    with out_path.open("w", encoding="utf-8") as f:
        f.write("".join(xml) + drawio_footer())
    return out_path


def main():
    import argparse
    ensure_project_on_path()
    setup_django()
    parser = argparse.ArgumentParser(description="Generate per-entity Draw.io diagrams")
    parser.add_argument("--apps", type=str, default="", help="Comma-separated Django app module prefixes, e.g., apps.job_matching,apps.user_profile")
    parser.add_argument("--models", type=str, default="", help="Comma-separated model full names 'app_label.Model', e.g., job_matching.Job,user_profile.UserProfile")
    parser.add_argument("--out-dir", type=str, default="", help="Output directory (default: docs/er_partials)")
    args = parser.parse_args()

    app_prefixes = [s.strip() for s in args.apps.split(",") if s.strip()] or None
    model_whitelist = [s.strip() for s in args.models.split(",") if s.strip()] or None

    models = collect_models(app_prefixes=app_prefixes, model_whitelist=model_whitelist)
    default_out = Path(__file__).resolve().parents[1] / "docs" / "er_partials"
    out_dir = Path(args.out_dir).resolve() if args.out_dir else default_out

    generated = []
    for m in models:
        path = gen_entity_diagram(m, out_dir)
        generated.append(path)

    print(f"✅ 已为 {len(generated)} 个模型生成局部 ER 图：")
    for p in generated:
        print(f" - {p}")


if __name__ == "__main__":
    main()
