#!/usr/bin/env python3
"""拆分共线段：给共线的边分配独立车道（支持竖向与横向两种共线）。

问题来源（style-preset.md `line.minGap = 1pt`）：
A* 布线器按"最省成本"选路，多条边会落到同一条 y（横段共线）或同一条 x
（竖段共线）上。读者会把两条线看成一条，关系读错。

早期实现只处理**竖段**共线（且限定在画布左缘固定 x 范围），实测漏掉
横段共线——例如 e2t1 与 e41 都在 y=852 上横穿，重叠 208px 却完全没被拆分。

本版做法：
1. 扫所有边，把折线拆成横段/竖段；
2. 同类段（同 y 的横段 / 同 x 的竖段）之间算重叠长度，超过阈值即成对；
3. 对每对里的后者，沿**垂直于该段的方向**偏移一个小量（默认 16px），
   只偏移"落在共线坐标上的点"，其余点不动，保持拓扑；
4. 偏移后检查新车道是否撞上其他段的坐标，撞则继续累加，最多试 12 个车道。

只改路点坐标，不改 source/target，因此穿框关系与语义不受影响。

用法：
  python3 split-collinear-lanes.py <in.drawio> <out.drawio> \
      --report r.json [--min-overlap 40] [--lane-step 16]
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET


def parse_pts(cell):
    g = cell.find("mxGeometry")
    if g is None:
        return []
    arr = g.find("Array")
    if arr is None:
        return []
    out = []
    for p in arr.findall("mxPoint"):
        try:
            out.append([float(p.get("x")), float(p.get("y"))])
        except (TypeError, ValueError):
            pass
    return out


def segments(pts):
    """返回 [(orient, coord, lo, hi, idx_start)]，orient='H' 表示横段。"""
    segs = []
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        if abs(y1 - y2) < 0.5 and abs(x1 - x2) > 0.5:
            segs.append(("H", y1, min(x1, x2), max(x1, x2), i))
        elif abs(x1 - x2) < 0.5 and abs(y1 - y2) > 0.5:
            segs.append(("V", x1, min(y1, y2), max(y1, y2), i))
    return segs


def overlap(a, b):
    if a[0] != b[0] or abs(a[1] - b[1]) > 1.5:
        return 0.0
    return max(0.0, min(a[3], b[3]) - max(a[2], b[2]))


def _abs_containers(cells):
    """返回 [(cid, abs_x, abs_y, abs_w, abs_h, title_h)]，仅容器（有子元素）。"""
    def rel(cid):
        g = cells[cid].find("mxGeometry")
        if g is None:
            return None
        try:
            return (float(g.get("x", 0)), float(g.get("y", 0)),
                    float(g.get("width", 0)), float(g.get("height", 0)))
        except (TypeError, ValueError):
            return None

    kids = {}
    for cid, c in cells.items():
        if c.get("vertex") == "1":
            kids.setdefault(c.get("parent"), []).append(cid)

    out = []
    for cid, c in cells.items():
        if c.get("vertex") != "1" or not kids.get(cid):
            continue
        st = c.get("style") or ""
        title = 24.0
        for kv in st.split(";"):
            if kv.startswith("startSize="):
                try:
                    title = float(kv.split("=", 1)[1])
                except ValueError:
                    pass
        b = rel(cid)
        if not b:
            continue
        x, y, w, h = b
        p = c.get("parent")
        seen = {cid}
        while p and p in cells and cells[p].get("vertex") == "1" and p not in seen:
            seen.add(p)
            pb = rel(p)
            if not pb:
                break
            x += pb[0]
            y += pb[1]
            p = cells[p].get("parent")
        out.append((cid, x, y, w, h, title))
    return out


def _would_cross_title(pts, cells, self_id):
    """检查路径是否穿过某个容器的标题带（y 在 [top, top+title] 且 x 在横向范围内）。"""
    for cid, x, y, w, h, title in _abs_containers(cells):
        ty0, ty1 = y, y + title
        for i in range(len(pts) - 1):
            x1, y1 = pts[i]
            x2, y2 = pts[i + 1]
            # 竖段穿过标题带
            if abs(x1 - x2) < 0.5 and x < x1 < x + w:
                if max(y1, y2) > ty0 + 1 and min(y1, y2) < ty1 - 1:
                    return True
            # 横段落在标题带内
            if abs(y1 - y2) < 0.5 and ty0 + 1 < y1 < ty1 - 1:
                if min(x1, x2) < x + w and max(x1, x2) > x:
                    return True
    return False


def main():
    ap = argparse.ArgumentParser(description="拆分共线车道（支持横向/竖向）")
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--report", required=True)
    ap.add_argument("--min-overlap", type=float, default=40.0)
    ap.add_argument("--lane-step", type=float, default=16.0)
    ap.add_argument("--max-lanes", type=int, default=12)
    a = ap.parse_args()

    tree = ET.parse(a.src)
    root = tree.getroot()
    cells = {c.get("id"): c for c in root.findall(".//mxGraphModel/root/mxCell")}

    pts_of = {}
    for cid, c in cells.items():
        if c.get("edge") != "1":
            continue
        p = parse_pts(c)
        if len(p) >= 2:
            pts_of[cid] = p

    def all_coords(orientation):
        """已被占用的车道坐标（横段看 y，竖段看 x）。"""
        out = set()
        for pts in pts_of.values():
            for s in segments(pts):
                if s[0] == orientation:
                    out.add(round(s[1]))
        return out

    occupied = {"H": all_coords("H"), "V": all_coords("V")}

    # 找共线对
    ids = sorted(pts_of)
    pairs = []
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            got, orient = 0.0, None
            for sa in segments(pts_of[ids[i]]):
                for sb in segments(pts_of[ids[j]]):
                    ov = overlap(sa, sb)
                    if ov > 0:
                        got += ov
                        orient = sa[0]
            if got >= a.min_overlap:
                pairs.append((ids[i], ids[j], round(got, 1), orient))

    moved = []
    skipped = []
    for e1, e2, ov, orient in pairs:
        target = e2
        pts = pts_of[target]
        segs = segments(pts)
        # 要平移的坐标值：该边在此方向上与对方共线的坐标
        other = set(s[1] for s in segments(pts_of[e1]) if s[0] == orient)
        mine = set(round(s[1]) for s in segs if s[0] == orient and round(s[1]) in
                   set(round(x) for x in other))
        if not mine:
            continue
        # 找一条空车道
        base = sorted(mine)[0]
        idx0 = 1 if orient == "H" else 0
        lane = None
        # 优先选"不新引入穿框"的空车道；找不到再放宽到任意空车道
        fallback = None
        for k in range(1, a.max_lanes + 1):
            for sign in (1, -1):
                cand = base + sign * k * a.lane_step
                if not all(abs(cand - o) >= a.lane_step - 0.1 for o in occupied[orient]):
                    continue
                trial = []
                for q0 in pts:
                    q = list(q0)
                    if any(abs(q[idx0] - m) < 0.6 for m in mine):
                        q[idx0] = cand
                    trial.append(q)
                if (not _would_cross_title(pts, cells, target)) and \
                        _would_cross_title(trial, cells, target):
                    if fallback is None:
                        fallback = cand
                    continue
                lane = cand
                break
            if lane is not None:
                break
        if lane is None:
            lane = fallback
        if lane is None:
            continue
        # 只改落在 mine 里的坐标分量
        idx = 1 if orient == "H" else 0     # H 段看 y(索引1)，V 段看 x(索引0)
        new_pts = []
        for p in pts:
            q = list(p)
            if any(abs(q[idx] - m) < 0.6 for m in mine):
                q[idx] = lane
            new_pts.append(q)
        pts_of[target] = new_pts
        occupied[orient].add(round(lane))
        moved.append({"edge": target, "orient": orient,
                      "from": sorted(round(m, 1) for m in mine),
                      "to": lane, "overlap": ov})

    # 写回
    for cid, pts in pts_of.items():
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
    rep = {"pairs": [{"a": p[0], "b": p[1], "overlap": p[2], "orient": p[3]} for p in pairs],
           "moved": moved, "skipped": skipped, "unmoved": len(pairs) - len(moved)}
    with open(a.report, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    print(json.dumps({"pairs": len(pairs), "moved": len(moved),
                      "skipped": len(skipped),
                      "unmoved": len(pairs) - len(moved)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())