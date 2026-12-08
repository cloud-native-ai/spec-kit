#!/usr/bin/env python3
"""check-zorder.py — 校验图元绘制顺序是否满足分层契约。

绘制顺序的唯一真源：
  * drawio / mxGraph  : <mxCell> 在 <root> 中的出现顺序
  * mxjson (钉钉 store): mxCellList 数组顺序
后出现者画在上层（压住先出现者）。

契约（见 references/visual-layering.md §1）：
  分区框(part) 必须全部早于 容器(box) 与 叶子(leaf)；
  连线(edge)   必须全部晚于 所有顶点；
  不得出现「连线夹在两个顶点之间」的穿插。

退出码：0 通过 · 1 违反分层 · 2 参数/IO 错误
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role


def kind_of(style):
    """粗分类：edge / part / box / leaf。"""
    role = architecture_role(style)
    if role is not None:
        return {'zone':'part', 'container':'box', 'node':'leaf', 'annotation':'leaf'}[role]
    s = style or ""
    if "swimlane" in s or "container=1" in s:
        # 分区框：虚线 + 粗边框；普通容器：有标题栏
        if "dashed=1" in s and "strokeWidth=2" in s:
            return "part"
        return "box"
    return "leaf"


def load_drawio(path):
    """返回 [(id, kind, label)] 按文档顺序。"""
    root = ET.parse(path).getroot()
    model = root.find(".//mxGraphModel")
    if model is None:
        raise ValueError("no mxGraphModel in drawio file")
    seq = []
    for cell in model.find("root").findall("mxCell"):
        cid = cell.get("id")
        if cid in ("0", "1"):
            continue
        label = (cell.get("value") or "").strip()
        if cell.get("edge") == "1":
            seq.append((cid, "edge", label))
            continue
        if cell.get("vertex") == "1":
            seq.append((cid, kind_of(cell.get("style")), label))
            continue
        # 无 vertex/edge 标记的图层容器（parent 载体），不算绘制单元
    return seq


def load_mxjson(path):
    """钉钉 store 形态：{mxCellList:[...], mxCellMap:{...}}。"""
    data = json.load(open(path, encoding="utf-8"))
    lst = data.get("mxCellList") or []
    m = data.get("mxCellMap") or {}
    seq = []
    for cid in lst:
        cell = m.get(cid) or {}
        label = str(cell.get("value") or "").strip()
        if cell.get("edge") in ("1", 1, True):
            seq.append((cid, "edge", label))
        elif cell.get("vertex") in ("1", 1, True):
            seq.append((cid, kind_of(cell.get("style")), label))
    return seq


def check(seq):
    """返回 (errors, warnings, stats)。"""
    errors, warnings = [], []
    idx = {cid: i for i, (cid, _k, _l) in enumerate(seq)}

    parts = [i for i, (_c, k, _l) in enumerate(seq) if k == "part"]
    boxes = [i for i, (_c, k, _l) in enumerate(seq) if k == "box"]
    leaves = [i for i, (_c, k, _l) in enumerate(seq) if k == "leaf"]
    edges = [i for i, (_c, k, _l) in enumerate(seq) if k == "edge"]

    stats = {"total": len(seq), "part": len(parts), "box": len(boxes),
             "leaf": len(leaves), "edge": len(edges)}

    # 规则 1：分区框必须在所有容器/叶子之前
    if parts and (boxes or leaves):
        last_part = max(parts)
        first_vertex = min(boxes + leaves) if (boxes or leaves) else None
        if first_vertex is not None and last_part > first_vertex:
            for i in parts:
                if i > first_vertex:
                    cid, k, label = seq[i]
                    errors.append({
                        "rule": "part-under-all",
                        "cell": cid, "kind": k, "position": i,
                        "label": label[:40],
                        "why": f"分区框在第 {i} 位，但顶点从第 {first_vertex} 位开始；"
                               f"分区框会盖住后画的图元",
                    })

    # 规则 2：连线必须在所有顶点之后
    if edges and (boxes or leaves):
        first_edge = min(edges)
        late_vertices = [i for i in (boxes + leaves) if i > first_edge]
        if late_vertices:
            cid, k, label = seq[first_edge]
            errors.append({
                "rule": "edge-on-top",
                "cell": cid, "kind": k, "position": first_edge,
                "label": label[:40],
                "why": f"最早的连线在第 {first_edge} 位，但其后仍有 "
                       f"{len(late_vertices)} 个顶点；这些顶点会盖住连线",
            })
            # 逐条列出被盖住的顶点（最多 8 条）
            for i in sorted(late_vertices)[:8]:
                c2, k2, l2 = seq[i]
                warnings.append({
                    "rule": "covered-by-vertex",
                    "cell": c2, "kind": k2, "position": i,
                    "label": l2[:40],
                    "why": "位于 earliest edge 之后，绘制时可能盖住连线",
                })

    # 规则 3：分区框不应被夹在顶点之间（顺序应连续）
    if parts:
        lo, hi = min(parts), max(parts)
        inside_vertices = [i for i in (boxes + leaves) if lo < i < hi]
        if inside_vertices:
            errors.append({
                "rule": "part-contiguous",
                "cell": seq[inside_vertices[0]][0],
                "kind": seq[inside_vertices[0]][1],
                "position": inside_vertices[0],
                "label": seq[inside_vertices[0]][2][:40],
                "why": f"分区框区间 [{lo},{hi}] 内夹了 {len(inside_vertices)} 个顶点；"
                       f"分区框应连续成段",
            })

    return errors, warnings, stats


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True)
    ap.add_argument("--format", choices=["drawio", "mxjson"], default="drawio")
    ap.add_argument("--report", required=True)
    args = ap.parse_args()

    try:
        seq = load_drawio(args.source) if args.format == "drawio" \
            else load_mxjson(args.source)
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    errors, warnings, stats = check(seq)
    report = {
        "source": args.source,
        "format": args.format,
        "verdict": "pass" if not errors else "violated",
        "stats": stats,
        "errors": errors,
        "warnings": warnings,
    }
    with open(args.report, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)

    print(json.dumps({"verdict": report["verdict"], "stats": stats,
                      "errors": len(errors), "warnings": len(warnings)},
                     ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())