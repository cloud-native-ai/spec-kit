#!/usr/bin/env python3
"""实测相邻分区缝的"横移线数"，输出可回填 build.py 的 lateral.json。

为什么需要它：routing-space.md §3 规定缝宽 = 基本间隙 + (有横移 ? 40+(n-1)*20 : 0)，
其中 n 必须是**当前布线结果的实际横移数**。若 n 靠手填，布局一变就脱节：
手填偏大 → 缝宽浪费（实测 p3↔p4 需 100 却留 140）；偏小 → 线被迫穿框。

判据（同 check-routing-space.py）：某条边穿过该缝、且在缝内有 >40px 的水平位移，
才算"横移"；无路点的正交直穿一律视为直穿，不占缝宽。

用法：
  python3 measure-lateral.py <routed.drawio> --out lateral.json
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role

LATERAL_MIN_SHIFT = 40.0


def parse_style(s):
    d = {}
    for kv in (s or "").split(";"):
        if "=" in kv:
            k, v = kv.split("=", 1)
            d[k.strip()] = v.strip()
        elif kv.strip():
            d[kv.strip()] = "1"
    return d


def main():
    ap = argparse.ArgumentParser(description="实测分区缝横移线数")
    ap.add_argument("source", help="已布线的 .drawio")
    ap.add_argument("--out", required=True, help="输出 lateral.json")
    a = ap.parse_args()

    root = ET.parse(a.source).getroot()
    cells = {c.get("id"): c for c in root.findall(".//mxGraphModel/root/mxCell")}

    def rel(cid):
        c = cells.get(cid)
        if c is None:
            return None
        g = c.find("mxGeometry")
        if g is None:
            return None
        try:
            return (float(g.get("x", 0)), float(g.get("y", 0)),
                    float(g.get("width", 0)), float(g.get("height", 0)))
        except (TypeError, ValueError):
            return None

    def absbox(cid):
        b = rel(cid)
        if not b:
            return None
        x, y, w, h = b
        p = cells[cid].get("parent")
        seen = set()
        while p and p in cells and cells[p].get("vertex") == "1" and p not in seen:
            seen.add(p)
            pb = rel(p)
            if not pb:
                break
            x += pb[0]
            y += pb[1]
            p = cells[p].get("parent")
        return (x, y, w, h)

    zones = []
    for cid, c in cells.items():
        st = parse_style(c.get("style"))
        role = architecture_role(st)
        if role is not None:
            if role != 'zone' or c.get('vertex') != '1':
                continue
        elif not (st.get('swimlane') and st.get('dashed') == '1'):
            continue
        b = absbox(cid)
        if b and (role == 'zone' or b[2] > 500):
            zones.append((b[1], cid, b))
    zones.sort()
    bands = [(cid, b) for _, cid, b in zones]

    if len(bands) < 2:
        print("ERROR: 找到的分区不足 2 个", file=sys.stderr)
        return 2

    # 元素 -> 所属最外层分区
    zone_of = {}
    zone_rects = {cid: b for cid, b in bands}
    for cid, c in cells.items():
        if c.get("vertex") != "1":
            continue
        b = absbox(cid)
        if not b:
            continue
        cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
        for zid, zr in zone_rects.items():
            if zr[0] <= cx <= zr[0] + zr[2] and zr[1] <= cy <= zr[1] + zr[3]:
                zone_of[cid] = zid
                break
        else:
            zone_of[cid] = None

    # 每条边的绝对路点链
    edges = []
    for cid, c in cells.items():
        if c.get("edge") != "1":
            continue
        s, t = c.get("source"), c.get("target")
        if not s or not t or s not in cells or t not in cells:
            continue
        sb, tb = absbox(s), absbox(t)
        if not sb or not tb:
            continue
        g = c.find("mxGeometry")
        pts = []
        if g is not None:
            arr = g.find("Array")
            if arr is not None:
                for p in arr.findall("mxPoint"):
                    try:
                        pts.append((float(p.get("x")), float(p.get("y"))))
                    except (TypeError, ValueError):
                        pass
        chain = [(sb[0] + sb[2] / 2, sb[1] + sb[3] / 2)] + pts + \
                [(tb[0] + tb[2] / 2, tb[1] + tb[3] / 2)]
        edges.append((cid, chain, zone_of.get(s), zone_of.get(t)))

    out = {}
    detail = []
    for i in range(len(bands) - 1):
        za, ba = bands[i]
        zb, bb = bands[i + 1]
        top = ba[1] + ba[3]          # 上区底
        bot = bb[1]                  # 下区顶
        if bot <= top:
            key = f"{za}|{zb}"
            out[key] = 0
            continue

        total = lateral = 0
        for eid, chain, za_of, zb_of in edges:
            # 口径与 check-routing-space.py gutter_demand 一致：
            # 只计「一端在 za、另一端在 zb」的边（不是几何穿过判定）——
            # 两套口径不一致会导致生成器回填的 n 与校验器算的 n 不同，
            # 缝宽永远对不上（实测：同一张图两工具给出 3 vs 2）。
            if {za_of, zb_of} != {za, zb}:
                continue
            total += 1
            # 缝内是否有显著水平位移
            inside = [(x, y) for (x, y) in chain if top - 8 <= y <= bot + 8]
            if len(inside) >= 2:
                xs = [x for x, _ in inside]
                if max(xs) - min(xs) > LATERAL_MIN_SHIFT:
                    lateral += 1

        key = f"{za}|{zb}"
        out[key] = lateral
        detail.append({"pair": [za, zb], "gap": round(bot - top, 1),
                       "total": total, "lateral": lateral})

    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    print(json.dumps({"lateral": out, "detail": detail}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())