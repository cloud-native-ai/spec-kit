#!/usr/bin/env python3
"""共线后处理：给共线的长边分配独立竖向车道。

钉钉/drawio 的 A* 布线器会把多条跨区长边都贴到画布左缘最省成本的 x 上，
导致完全共线（读者会看成一条线，违反 style-preset.md line.minGap=1pt）。
本脚本检测共线竖段，把其中一条的竖段 x 平移到左侧通道区内未被占用的车道。
只平移竖段（同一 x 的连续点），横段不动，避免改变拓扑与穿框关系。
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict

LANE_MIN, LANE_MAX = 40.0, 300.0   # 画布左侧预留通道区（p4 成员自 x=312 起）
LANE_STEP = 22.0                   # 车道间距（>1pt≈1.33px，留足视觉分离）


def is_vertical(p1, p2):
    return abs(p1[0] - p2[0]) < 0.5 and abs(p1[1] - p2[1]) > 0.5


def segments(pts):
    """返回竖段列表: (x, y_min, y_max)"""
    out = []
    for i in range(len(pts) - 1):
        if is_vertical(pts[i], pts[i + 1]):
            x = pts[i][0]
            y1, y2 = pts[i][1], pts[i + 1][1]
            out.append((x, min(y1, y2), max(y1, y2)))
    return out


def overlap_len(a, b):
    """同 x 时两段的重叠长度；不同 x 返回 0。"""
    if abs(a[0] - b[0]) > 1.5:
        return 0.0
    lo, hi = max(a[1], b[1]), min(a[2], b[2])
    return max(0.0, hi - lo)


def main():
    ap = argparse.ArgumentParser(description="给共线长边分配独立竖向车道")
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--report", required=True)
    ap.add_argument("--min-overlap", type=float, default=40.0,
                    help="触发平移的最小重叠长度（px）")
    a = ap.parse_args()

    tree = ET.parse(a.src)
    root = tree.getroot()
    cells = {c.get("id"): c for c in root.findall(".//mxGraphModel/root/mxCell")}

    # 收集每条边的竖段
    edge_pts = {}
    for cid, c in cells.items():
        if c.get("edge") != "1":
            continue
        g = c.find("mxGeometry")
        if g is None:
            continue
        arr = g.find("Array")
        pts = []
        if arr is not None:
            for p in arr.findall("mxPoint"):
                try:
                    pts.append((float(p.get("x")), float(p.get("y"))))
                except (TypeError, ValueError):
                    pass
        if len(pts) >= 2:
            edge_pts[cid] = pts

    # 找共线对
    ids = sorted(edge_pts)
    pairs = []
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            got = 0.0
            for sa in segments(edge_pts[ids[i]]):
                for sb in segments(edge_pts[ids[j]]):
                    got += overlap_len(sa, sb)
            if got >= a.min_overlap:
                pairs.append((ids[i], ids[j], got))

    # 已占用的车道（所有现存竖段的 x）
    used_x = set()
    for pts in edge_pts.values():
        for s in segments(pts):
            used_x.add(round(s[0]))

    def free_lane():
        x = LANE_MIN
        while x <= LANE_MAX:
            if all(abs(x - u) >= LANE_STEP - 0.1 for u in used_x):
                return x
            x += LANE_STEP
        return None

    moved = []
    for e1, e2, ov in pairs:
        # 平移后一条边（按 id 序较后者），只动其竖段
        target = e2
        lane = free_lane()
        if lane is None:
            continue
        pts = edge_pts[target]
        # 找出要平移的竖段 x 值（只动落在左侧通道区的）
        xs = {s[0] for s in segments(pts) if LANE_MIN <= s[0] <= LANE_MAX}
        if not xs:
            continue
        new_pts = []
        for (x, y) in pts:
            if any(abs(x - v) < 0.6 for v in xs):
                new_pts.append((lane, y))
            else:
                new_pts.append((x, y))
        edge_pts[target] = new_pts
        used_x.add(round(lane))
        moved.append({"edge": target, "from_x": sorted(xs), "to_x": lane, "overlap_px": round(ov, 1)})

    # 写回
    for cid, pts in edge_pts.items():
        c = cells[cid]
        g = c.find("mxGeometry")
        if g is None:
            continue
        for old in list(g):
            g.remove(old)
        arr = ET.SubElement(g, "Array", {"as": "points"})
        for (x, y) in pts:
            ET.SubElement(arr, "mxPoint", {"x": str(round(x, 1)), "y": str(round(y, 1))})

    tree.write(a.dst, encoding="UTF-8", xml_declaration=True)
    report = {"pairs": [{"a": p[0], "b": p[1], "overlap_px": round(p[2], 1)} for p in pairs],
              "moved": moved, "remaining_pairs": len(pairs) - len(moved)}
    with open(a.report, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print(json.dumps({"pairs": len(pairs), "moved": len(moved)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())