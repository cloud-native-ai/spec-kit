#!/usr/bin/env python3
"""check-ownership.py — 责任矩阵预设（diagram_class=ownership）的语义↔产物对账。

契约真源：references/semantic-model.md § 责任矩阵预设。本脚本只校验，不改图：
  O1 结构    diagram_class=ownership；ownership_matrix.people/tasks/marks 非空且 ID 唯一；
             band 引用 zones；relations 必须为空（双向查找由行列结构承载，零边）
  O2 角色    每个 mark.role 引用 encoding_plan.colors 的 id；图例逐项覆盖角色
  O3 行覆盖  每个 task 至少一个 mark（无职责的事项不应入表）
  O4 格对账  提供 --drawio 时：每个 mark 恰有一个格 cell `m-{task}-{person}`，
             格 value == 角色图例文字；不得存在计划外的 m-* 格；
             行标签 cell=task id、列头 cell=person id、行带 cell=band id 且文字一致

退出码：0 通过 · 1 存在越界（报告仍写出）· 2 参数/IO 错误
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

VERSION = "check-ownership.py 1.0.0"


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON {path}: {exc}")


def new_output(path):
    p = Path(path)
    if p.exists() or p.is_symlink():
        raise ValueError(f"refusing to overwrite: {p}")
    if not p.parent.is_dir():
        raise ValueError(f"parent missing: {p.parent}")
    return p


def drawio_cells(path):
    raw = Path(path).read_text(encoding="utf-8")
    if "<!DOCTYPE" in raw or "<!ENTITY" in raw:
        raise ValueError("drawio DTD/entities unsupported")
    root = ET.fromstring(raw)
    model = root if root.tag == "mxGraphModel" else root.find(".//mxGraphModel")
    if model is None:
        raise ValueError("no mxGraphModel in drawio file")
    cells = {}
    for c in model.find("root").findall("mxCell"):
        cid = c.get("id")
        if cid in ("0", "1"):
            continue
        cells[cid] = {"value": c.get("value") or "", "edge": c.get("edge") == "1",
                      "vertex": c.get("vertex") == "1"}
    return cells


def check(s, drawio=None):
    errors = []
    if not isinstance(s, dict):
        return ["semantics must be an object"], {}
    if s.get("diagram_class") != "ownership":
        errors.append("diagram_class must be ownership for this checker")
    om = s.get("ownership_matrix")
    if not isinstance(om, dict):
        return errors + ["ownership_matrix is required (see semantic-model.md § 责任矩阵预设)"], {}
    people, tasks, marks = om.get("people") or [], om.get("tasks") or [], om.get("marks") or []
    for name, rows in (("people", people), ("tasks", tasks)):
        if not rows:
            errors.append(f"ownership_matrix.{name} must be nonempty")
        ids = [r.get("id") for r in rows]
        if not all(isinstance(i, str) and i for i in ids) or len(ids) != len(set(ids)):
            errors.append(f"ownership_matrix.{name}: ids must be unique nonempty strings")
        if not all(isinstance(r.get("label"), str) and r["label"] for r in rows):
            errors.append(f"ownership_matrix.{name}: every row needs a label")
    if not marks:
        errors.append("ownership_matrix.marks must be nonempty")
    if s.get("relations"):
        errors.append("ownership matrix carries lookup via rows/columns; relations must be empty")
    zone_ids = {z.get("id") for z in s.get("zones") or []}
    person_ids = {r.get("id") for r in people}
    task_ids = {r.get("id") for r in tasks}
    bands = {r.get("band") for r in tasks}
    missing_bands = bands - zone_ids
    if missing_bands:
        errors.append(f"task bands missing from zones: {sorted(str(b) for b in missing_bands)}")
    colors = {c.get("id"): c for c in (s.get("encoding_plan") or {}).get("colors") or []}
    entries = {e.get("encoding_id"): e for e in (s.get("legend_plan") or {}).get("entries") or []}
    seen, covered_tasks = set(), set()
    for m in marks:
        t, p, role = m.get("task"), m.get("person"), m.get("role")
        key = (t, p)
        if t not in task_ids or p not in person_ids:
            errors.append(f"mark {key}: unknown task/person")
        if key in seen:
            errors.append(f"mark {key}: duplicate cell; one role per cell")
        seen.add(key)
        covered_tasks.add(t)
        if role not in colors:
            errors.append(f"mark {key}: role {role!r} not declared in encoding_plan.colors")
        elif role not in entries:
            errors.append(f"role {role}: missing legend entry")
    unowned = om.get("unowned") or {}
    if not isinstance(unowned, dict):
        errors.append("ownership_matrix.unowned must map task id to a reason")
        unowned = {}
    owner_roles = {c.get("id") for c in (s.get("encoding_plan") or {}).get("colors") or []
                   if c.get("kind") == "owner"}
    if not owner_roles:
        owner_roles = {"owner"}
    marked_owner = {m.get("task") for m in marks if m.get("role") in owner_roles}
    for t, reason in unowned.items():
        if t not in task_ids or not isinstance(reason, str) or not reason.strip():
            errors.append(f"unowned {t}: must be a known task with a nonempty reason")
        elif t in marked_owner:
            errors.append(f"unowned {t}: row already has an owner-role mark")
        else:
            covered_tasks.add(t)
    for t in sorted(task_ids - covered_tasks):
        errors.append(f"task {t}: no mark in any column; drop the row or declare it in ownership_matrix.unowned")
    stats = {"people": len(people), "tasks": len(tasks), "marks": len(marks),
             "roles": len({m.get("role") for m in marks}), "cells_checked": "not_requested"}
    if drawio is None:
        return errors, stats
    try:
        cells = drawio_cells(drawio)
    except (ValueError, ET.ParseError, OSError) as exc:
        return errors + [str(exc)], {**stats, "cells_checked": "unsupported"}
    expected_cells = {f"m-{t}-{p}": (m.get("role"), t, p) for (t, p), m in
                      (((m.get("task"), m.get("person")), m) for m in marks)}
    for cid, (role, t, p) in sorted(expected_cells.items()):
        cell = cells.get(cid)
        if cell is None:
            errors.append(f"cell {cid}: missing in drawio")
            continue
        if cell["edge"] or not cell["vertex"]:
            errors.append(f"cell {cid}: must be a vertex")
        want = (entries.get(role) or {}).get("label") or (colors.get(role) or {}).get("meaning")
        if want is not None and cell["value"] != want:
            errors.append(f"cell {cid}: value {cell['value']!r} != role legend text {want!r}")
    for cid in cells:
        if cid.startswith("m-") and cid not in expected_cells:
            errors.append(f"cell {cid}: unplanned mark cell (not in ownership_matrix.marks)")
    for rows, what in ((tasks, "row label"), (people, "column header")):
        for r in rows:
            cell = cells.get(r.get("id"))
            if cell is None:
                errors.append(f"{what} cell {r.get('id')}: missing in drawio")
            elif cell["value"] != r.get("label"):
                errors.append(f"{what} cell {r.get('id')}: label differs from plan")
    header = om.get("band_header")
    if header:
        cell = cells.get("band-header")
        if cell is None:
            errors.append("band_header declared but cell 'band-header' missing in drawio")
        elif cell["value"] != header:
            errors.append("cell band-header: value differs from ownership_matrix.band_header")
    for z in s.get("zones") or []:
        cell = cells.get(z.get("id"))
        if cell is None:
            errors.append(f"band cell {z.get('id')}: missing in drawio")
        elif cell["value"] != z.get("label"):
            errors.append(f"band cell {z.get('id')}: label differs from plan")
    stats["cells_checked"] = "failed" if errors else "verified"
    return errors, stats


def main():
    ap = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    ap.add_argument("--version", action="version", version=VERSION)
    ap.add_argument("--semantics", required=True, help="LDM JSON with diagram_class=ownership")
    ap.add_argument("--drawio", help="uncompressed single-page drawio source for cell reconciliation")
    ap.add_argument("--output", required=True, help="new report file; an existing file is refused")
    a = ap.parse_args()
    try:
        s = load_json(a.semantics)
        out = new_output(a.output)
        errors, stats = check(s, a.drawio)
    except (ValueError, OSError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 2
    report = {"ok": not errors, "errors": errors, **stats}
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())