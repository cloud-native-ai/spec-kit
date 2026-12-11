#!/usr/bin/env python3
"""正交走线穿框检测 —— 按 exitX/exitY / entryX/entryY 与 waypoint 还原实际路径。"""
import re
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role


def load(path):
    root = ET.parse(path).getroot()
    cells = {}
    for c in root.find('.//mxGraphModel/root').findall('mxCell'):
        cells[c.get('id')] = c
    return cells


def rel(c):
    g = c.find('mxGeometry')
    if g is None:
        return None
    return tuple(float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))


def absg(cells, cid):
    x = y = 0.0
    cur, n = cid, 0
    while cur and cur in cells and n < 60:
        g = rel(cells[cur])
        if g:
            x += g[0]
            y += g[1]
        cur = cells[cur].get('parent')
        n += 1
    g = rel(cells[cid])
    return (x, y, g[2], g[3]) if g else None


def style_get(st, key, default):
    m = re.search(rf'(?:^|;){re.escape(key)}=([^;]*)', st)
    if not m:
        return default
    try:
        return float(m.group(1))
    except ValueError:
        return default


def anchor(g, fx, fy):
    return (g[0] + g[2] * fx, g[1] + g[3] * fy)


def ortho_path(p0, pts, p1):
    """还原正交路径：每段按主方向拆成 H→V 两段。"""
    nodes = [p0] + list(pts) + [p1]
    path = [nodes[0]]
    for a, b in zip(nodes, nodes[1:]):
        if abs(b[0] - a[0]) < 0.6:
            path.append(b)
        elif abs(b[1] - a[1]) < 0.6:
            path.append(b)
        else:
            # 中途转折：先竖后横（mxGraph orthogonal 常见）
            path.append((a[0], b[1]))
            path.append(b)
    return path


def crosses(p, q, rect, pad=0.0):
    x0, y0, w, h = rect
    x0 += pad
    y0 += pad
    w -= 2 * pad
    h -= 2 * pad
    if w <= 0 or h <= 0:
        return False
    steps = max(4, int(max(abs(q[0] - p[0]), abs(q[1] - p[1]))))
    for i in range(steps + 1):
        t = i / steps
        x = p[0] + (q[0] - p[0]) * t
        y = p[1] + (q[1] - p[1]) * t
        if x0 < x < x0 + w and y0 < y < y0 + h:
            return True
    return False


def main():
    import argparse
    ap = argparse.ArgumentParser(
        description='校验连线是否穿过无关图元的框体或标题栏（正交走线还原）',
        epilog='退出码：0 通过 · 1 存在穿框 · 2 参数或 IO 错误')
    ap.add_argument('source', help='.drawio 文件路径')
    ap.add_argument('--title-only', action='store_true',
                    help='只检查是否压标题栏（推荐，全框检测在密集区误报高）')
    args = ap.parse_args()
    try:
        cells = load(args.source)
    except (OSError, Exception) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2
    only_title = args.title_only

    def anc(cid):
        o, cur, n = set(), cid, 0
        while cur and cur in cells and n < 60:
            o.add(cur)
            cur = cells[cur].get('parent')
            n += 1
        return o

    obstacles = []
    for cid, c in cells.items():
        st = c.get('style') or ''
        if c.get('vertex') != '1':
            continue
        role = architecture_role(st)
        if role is None:
            if 'swimlane' not in st or ('dashed=1' in st and 'strokeWidth=2' in st):
                continue
        elif role == 'zone' or (only_title and 'swimlane' not in st and 'startSize=' not in st):
            continue
        g = absg(cells, cid)
        if not g:
            continue
        ts = int(style_get(st, 'startSize', 24))
        rect = (g[0], g[1], g[2], ts) if only_title else (g[0], g[1], g[2], g[3])
        obstacles.append((cid, rect))

    bad = []
    for cid, c in cells.items():
        if c.get('edge') != '1':
            continue
        s, t = c.get('source'), c.get('target')
        if s not in cells or t not in cells:
            continue
        gs, gt = absg(cells, s), absg(cells, t)
        if not gs or not gt:
            continue
        st = c.get('style') or ''
        p0 = anchor(gs, style_get(st, 'exitX', 0.5), style_get(st, 'exitY', 0.5))
        p1 = anchor(gt, style_get(st, 'entryX', 0.5), style_get(st, 'entryY', 0.5))
        wps = []
        g = c.find('mxGeometry')
        if g is not None:
            arr = g.find('Array')
            if arr is not None:
                for mp in arr.findall('mxPoint'):
                    wps.append((float(mp.get('x')), float(mp.get('y'))))
        path = ortho_path(p0, wps, p1)
        rel_set = anc(s) | anc(t)
        hits = []
        for oid, rect in obstacles:
            if oid in rel_set:
                continue
            if any(crosses(path[i], path[i + 1], rect) for i in range(len(path) - 1)):
                hits.append(oid)
        if hits:
            label = (c.get('value') or '')[:20]
            names = [f'{h}「{(cells[h].get("value") or "")[:16]}」' for h in hits]
            bad.append((cid, label, names))

    print(f'穿框边数: {len(bad)}')
    for cid, label, names in bad:
        print(f'  {cid:6}「{label}」→ {", ".join(names)}')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())