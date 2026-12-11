#!/usr/bin/env python3
"""check-routing-space.py — 量化校验"走线空间是否足够"。

走线空间是布局阶段的预算（见 references/routing-space.md）。本脚本把
"缝够不够走线"从主观判断变成可复算的数字：给出每处缝隙的实测值与需求值。

检查项：
  1. 分区之间的纵向/横向通道
  2. 同一父容器下并排兄弟图元之间的缝隙
  3. 容器内边距（子图元到父容器边界）
  4. 画布外边留白
  5. 单图元最小占地（标签溢出预警）
  6. 整图密度

退出码：0 通过 · 1 存在不足 · 2 参数/IO 错误
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role

# 间距档位（像素下限），与 references/routing-space.md §2 一致
TIERS = {
    # zone_gutter / col_gutter 是「基本布局间隙」——与有没有连线无关（routing-space.md §2）
    'small':  {'sibling': 40, 'layer': 50, 'padding': 20, 'zone_gutter': 24,
               'col_gutter': 24, 'margin': 40},
    'medium': {'sibling': 60, 'layer': 70, 'padding': 30, 'zone_gutter': 32,
               'col_gutter': 32, 'margin': 60},
    'large':  {'sibling': 80, 'layer': 100, 'padding': 40, 'zone_gutter': 40,
               'col_gutter': 40, 'margin': 80},
}
LATERAL_LANE = 40      # 横移线所需的一条水平通道（routing-space.md §3）
LATERAL_EXTRA = 20     # 每多一条横移线的增量
MIN_VERTEX_W, MIN_VERTEX_H = 24, 22
FREE_RATIO_MIN = 0.50  # 空白率下限：非背景图元覆盖面积之外的留白占比
GRID = 4               # 空白率采样栅格（px）


def rel_geo(cell):
    g = cell.find('mxGeometry')
    if g is None:
        return None
    return tuple(float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))


class Model:
    def __init__(self, path, fmt):
        self.cells = {}
        if fmt == 'drawio':
            root = ET.parse(path).getroot()
            model = root.find('.//mxGraphModel')
            if model is None:
                raise ValueError('no mxGraphModel in file')
            for c in model.find('root').findall('mxCell'):
                self.cells[c.get('id')] = c
            self._geo = lambda c: rel_geo(c)
        else:
            data = json.load(open(path, encoding='utf-8'))
            for cid, c in (data.get('mxCellMap') or {}).items():
                self.cells[cid] = c

            def geo(c):
                g = c.get('mxGeometry') or c.get('-0-mxGeometry') or {}
                if not g:
                    return None
                try:
                    return tuple(float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
                except (TypeError, ValueError):
                    return None
            self._geo = geo

    def rect(self, cid):
        """绝对矩形（累加祖先偏移）。"""
        x = y = 0.0
        cur, n = cid, 0
        while cur and cur in self.cells and n < 80:
            g = self._geo(self.cells[cur])
            if g:
                x += g[0]
                y += g[1]
            cur = self.cells[cur].get('parent')
            n += 1
        g = self._geo(self.cells[cid])
        return (x, y, g[2], g[3]) if g else None

    def vertices(self):
        return [cid for cid, c in self.cells.items() if c.get('vertex') in ('1', 1, True)]

    def parent_of(self, cid):
        return self.cells[cid].get('parent')

    def is_zone(self, cid):
        st = self.cells[cid].get('style') or ''
        role = architecture_role(st)
        if role is not None:
            return role == 'zone'
        return 'swimlane' in st and 'dashed=1' in st and 'strokeWidth=2' in st

    def is_container(self, cid):
        st = self.cells[cid].get('style') or ''
        role = architecture_role(st)
        if role is not None:
            return role == 'container'
        return 'swimlane' in st and not self.is_zone(cid)



def edges_of(model):
    """返回所有边的 (id, 源中心, 靶中心)。"""
    out = []
    for cid, c in model.cells.items():
        if c.get('edge') != '1' and c.get('edge') != 1 and c.get('edge') is not True:
            continue
        s, t = c.get('source'), c.get('target')
        if not s or not t or s not in model.cells or t not in model.cells:
            continue
        rs, rt = model.rect(s), model.rect(t)
        if not rs or not rt:
            continue
        out.append((cid, (rs[0] + rs[2] / 2, rs[1] + rs[3] / 2),
                    (rt[0] + rt[2] / 2, rt[1] + rt[3] / 2)))
    return out


def zone_at(model, pt, zone_rects):
    for z, r in zone_rects:
        if r[0] <= pt[0] <= r[0] + r[2] and r[1] <= pt[1] <= r[1] + r[3]:
            return z
    return None


def _zone_edges_cache(model, zone_rects):
    """预计算每条边的 (源分区, 靶分区, 源点, 靶点)。"""
    if getattr(model, '_ze_cache', None) is None:
        cache = []
        for eid, p, q in edges_of(model):
            cache.append((eid, zone_at(model, p, zone_rects), zone_at(model, q, zone_rects), p, q))
        model._ze_cache = cache
    return model._ze_cache


def _edge_waypoints(model, eid):
    """取边的 waypoint 列表（drawio / mxjson 两种形态）。"""
    c = model.cells.get(eid)
    if c is None:
        return []
    pts = []
    if hasattr(c, 'find'):
        g = c.find('mxGeometry')
        if g is not None:
            arr = g.find('Array')
            if arr is not None:
                for mp in arr.findall('mxPoint'):
                    pts.append((float(mp.get('x', 0)), float(mp.get('y', 0))))
    else:
        g = c.get('mxGeometry') or c.get('-0-mxGeometry') or {}
        arr = g.get('Array') or {}
        for mp in (arr.get('mxPoint') or []):
            try:
                pts.append((float(mp.get('x', 0)), float(mp.get('y', 0))))
            except (TypeError, ValueError):
                pass
    return pts


def gutter_demand(model, a, b, ra, rb, horizontal_band, zone_rects, topo_adjacent=None):
    """返回 (总穿缝线数, 其中需要横移的线数)。

    横移 = 该边在缝带内有 waypoint 且水平位移 > 40px。
    只计「一端在 a、另一端在 b」的边。
    """
    lo, hi = horizontal_band
    total = 0
    lateral = 0
    for eid, za, zb, p, q in _zone_edges_cache(model, zone_rects):
        if {za, zb} != {a, b}:
            continue
        total += 1
        wps = [pt for pt in _edge_waypoints(model, eid)
               if lo - 10 <= pt[1] <= hi + 10]
        if len(wps) >= 2:
            span = max(w[0] for w in wps) - min(w[0] for w in wps)
            if span > 40:
                lateral += 1
    return total, lateral


def need_width(tier_cfg, demand_lateral):
    """§3 按横移口径：基本间隙 + 一条水平通道（仅当有横移线）。"""
    base = tier_cfg['zone_gutter']
    if demand_lateral <= 0:
        return base
    return base + LATERAL_LANE + (demand_lateral - 1) * LATERAL_EXTRA


def overlaps_1d(a0, a1, b0, b1):
    return min(a1, b1) - max(a0, b0)


def check(model, tier, strict_gutter=False):
    t = TIERS[tier]
    errs, warns, measured = [], [], []
    verts = model.vertices()
    rects = {c: model.rect(c) for c in verts}
    rects = {c: r for c, r in rects.items() if r}

    # --- 1. 分区之间的通道（只查相邻分区对；非相邻之间的空白不算"缝"）---
    zones = [c for c in verts if model.is_zone(c)]
    zr = [(c, rects[c]) for c in zones if c in rects]
    # 纵向相邻：按 y 排序后相邻
    v_pairs = set()
    by_top = sorted(zr, key=lambda z: z[1][1])
    for (a, ra), (b, rb) in zip(by_top, by_top[1:]):
        if overlaps_1d(ra[0], ra[0] + ra[2], rb[0], rb[0] + rb[2]) > min(ra[2], rb[2]) * 0.5:
            v_pairs.add(frozenset((a, b)))
    # 横向相邻：按 x 排序后相邻
    h_pairs = set()
    by_left = sorted(zr, key=lambda z: z[1][0])
    for (a, ra), (b, rb) in zip(by_left, by_left[1:]):
        if overlaps_1d(ra[1], ra[1] + ra[3], rb[1], rb[1] + rb[3]) > min(ra[3], rb[3]) * 0.5:
            h_pairs.add(frozenset((a, b)))

    for i in range(len(zr)):
        for j in range(i + 1, len(zr)):
            (a, ra), (b, rb) = zr[i], zr[j]
            pair = frozenset((a, b))
            if pair not in v_pairs and pair not in h_pairs:
                continue
            # 横向重叠 → 纵向通道
            ov = overlaps_1d(ra[0], ra[0] + ra[2], rb[0], rb[0] + rb[2])
            if ov > min(ra[2], rb[2]) * 0.5:
                gap = max(rb[1] - (ra[1] + ra[3]), ra[1] - (rb[1] + rb[3]))
                band = (ra[1] + ra[3], rb[1]) if rb[1] >= ra[1] else (rb[1] + rb[3], ra[1])
                total, lateral = gutter_demand(model, a, b, ra, rb, band, zr)
                need = need_width(t, lateral)
                base = t['zone_gutter']
                measured.append({'kind': 'zone_gutter', 'between': [a, b],
                                 'actual': round(gap, 1), 'need': need,
                                 'demand': total, 'lateral': lateral, 'base': base})
                if gap < need:
                    errs.append({'rule': 'zone_gutter', 'between': [a, b],
                                 'label': [str(model.cells[a].get('value') or '')[:20],
                                           str(model.cells[b].get('value') or '')[:20]],
                                 'actual': round(gap, 1), 'need': need,
                                 'demand': total, 'lateral': lateral,
                                 'why': f'该缝 {total} 条线中 {lateral} 条需横移，'
                                        f'需 {need}px（基本 {base} + 横移通道 {need-base}）'})
                elif gap > need * 1.15 and gap - need > 8:
                    # 无论有无横移，实测缝宽超过需求 1.5 倍即浪费——
                    # 原实现只查 lateral==0，导致"有横移但留过多"静默通过
                    # （实测反例：p3↔p4 需 100px 却留 140px，lateral=2 因此从未被报）。
                    rec = {'rule': 'gutter-oversize', 'between': [a, b],
                           'actual': round(gap, 1), 'need': need,
                           'demand': total, 'lateral': lateral,
                           'why': f'{total} 条线中 {lateral} 条横移，需 {need}px，'
                                  f'却留了 {gap:.0f}px（多 {gap-need:.0f}px）'}
                    (errs if strict_gutter else warns).append(rec)
                continue
            # 纵向重叠 → 横向通道
            ov2 = overlaps_1d(ra[1], ra[1] + ra[3], rb[1], rb[1] + rb[3])
            if ov2 > min(ra[3], rb[3]) * 0.5:
                gap = max(rb[0] - (ra[0] + ra[2]), ra[0] - (rb[0] + rb[2]))
                need = t['zone_gutter']
                measured.append({'kind': 'zone_gutter_h', 'between': [a, b],
                                 'actual': round(gap, 1), 'need': need})
                if gap < need:
                    errs.append({'rule': 'zone_gutter_h', 'between': [a, b],
                                 'actual': round(gap, 1), 'need': need,
                                 'why': '并列分区之间横向缝隙不足'})

    # --- 2. 同父兄弟间距 / 3. 容器内边距 ---
    by_parent = {}
    for c in verts:
        by_parent.setdefault(model.parent_of(c), []).append(c)
    for pid, kids in by_parent.items():
        if pid not in rects:
            continue
        pr = rects[pid]
        for k in kids:
            kr = rects[k]
            left = kr[0] - pr[0]
            top = kr[1] - pr[1]
            right = (pr[0] + pr[2]) - (kr[0] + kr[2])
            bottom = (pr[1] + pr[3]) - (kr[1] + kr[3])
            pad = min(left, top, right, bottom)
            need = t['padding']
            measured.append({'kind': 'padding', 'box': k, 'actual': round(pad, 1), 'need': need})
            if pad < 0:
                # 指出溢出的具体方向，便于定点修
                worst = min((('left', left), ('top', top),
                             ('right', right), ('bottom', bottom)), key=lambda kv: kv[1])
                errs.append({'rule': 'overflow', 'box': k, 'side': worst[0],
                             'label': str(model.cells[k].get('value') or '')[:24],
                             'actual': round(pad, 1), 'need': 0,
                             'why': f'子图元向 {worst[0]} 溢出父容器 {abs(worst[1]):.0f}px'})
            elif pad < need:
                warns.append({'rule': 'padding', 'box': k, 'actual': round(pad, 1), 'need': need,
                              'why': '容器内边距偏小'})
        # 并排兄弟横向缝隙
        ks = sorted(kids, key=lambda c: rects[c][0])
        for a, b in zip(ks, ks[1:]):
            ra, rb = rects[a], rects[b]
            if overlaps_1d(ra[1], ra[1] + ra[3], rb[1], rb[1] + rb[3]) <= 0:
                continue
            gap = rb[0] - (ra[0] + ra[2])
            need = t['sibling']
            measured.append({'kind': 'sibling', 'pair': [a, b],
                             'actual': round(gap, 1), 'need': need})
            if gap < 0:
                errs.append({'rule': 'overlap', 'pair': [a, b], 'actual': round(gap, 1),
                             'why': '兄弟图元重叠'})
            elif gap < need:
                warns.append({'rule': 'sibling', 'pair': [a, b],
                              'actual': round(gap, 1), 'need': need,
                              'why': '兄弟间距偏小（并排需走线时不足）'})

    # --- 4. 画布外边留白 ---
    if rects:
        minx = min(r[0] for r in rects.values())
        miny = min(r[1] for r in rects.values())
        maxx = max(r[0] + r[2] for r in rects.values())
        maxy = max(r[1] + r[3] for r in rects.values())
        need = t['margin']
        for name, val in (('left', minx), ('top', miny)):
            measured.append({'kind': 'canvas_margin', 'side': name,
                             'actual': round(val, 1), 'need': need})
            if val < need:
                warns.append({'rule': 'canvas_margin', 'side': name,
                              'actual': round(val, 1), 'need': need,
                              'why': '画布外边留白不足'})
        w, h = maxx, maxy
    else:
        w = h = 0

    # --- 5. 单图元最小占地 ---
    tiny = [c for c in verts if c in rects and not model.is_zone(c) and not model.is_container(c)
            and (rects[c][2] < MIN_VERTEX_W or rects[c][3] < MIN_VERTEX_H)]
    for c in tiny:
        warns.append({'rule': 'min_vertex', 'box': c,
                      'label': str(model.cells[c].get('value') or '')[:20],
                      'actual': [round(rects[c][2], 1), round(rects[c][3], 1)],
                      'need': [MIN_VERTEX_W, MIN_VERTEX_H],
                      'why': '图元过小，标签易溢出'})

    # --- 6. 空白率（走线空间的整体余量）---
    free_ratio = None
    if rects and w > 0 and h > 0:
        minx = min(r[0] for r in rects.values())
        miny = min(r[1] for r in rects.values())
        gw = int((w - minx) / GRID) + 1
        gh = int((h - miny) / GRID) + 1
        cov = bytearray(gw * gh)
        for c, r in rects.items():
            if model.is_zone(c):
                continue  # 分区是背景，不计入占用
            i0 = max(0, int((r[0] - minx) / GRID))
            i1 = min(gw - 1, int((r[0] + r[2] - minx) / GRID))
            j0 = max(0, int((r[1] - miny) / GRID))
            j1 = min(gh - 1, int((r[1] + r[3] - miny) / GRID))
            for j in range(j0, j1 + 1):
                base = j * gw
                for i in range(i0, i1 + 1):
                    cov[base + i] = 1
        filled = sum(cov) / len(cov) if cov else 1.0
        free_ratio = round(1 - filled, 3)
        # 空白率只作参考（用户明确偏好"紧凑、对齐、宁可留空对齐"）：
        # 低于阈值时提示，不作为失败——真正的走线空间由上面的缝宽判定负责。
        if free_ratio < FREE_RATIO_MIN:
            warns.append({'rule': 'free_space', 'actual': free_ratio,
                          'need': FREE_RATIO_MIN,
                          'why': f'空白率 {free_ratio:.0%} 低于参考值 {FREE_RATIO_MIN:.0%}：'
                                 f'图形较紧凑（非缺陷；走线空间以缝宽判定为准）'})

    return errs, warns, {'tier': tier, 'canvas': {'w': round(w), 'h': round(h)},
                         'vertices': len(verts), 'free_ratio': free_ratio,
                         'measured': measured}


def main():
    ap = argparse.ArgumentParser(
        description='量化校验走线空间（分区间通道/兄弟间距/内边距/留白/密度）',
        epilog='退出码：0 通过 · 1 存在不足 · 2 参数或 IO 错误')
    ap.add_argument('source', help='.drawio 或 mxjson 文件路径')
    ap.add_argument('--format', choices=['drawio', 'mxjson'], default='drawio')
    ap.add_argument('--scale', choices=list(TIERS), default='large',
                    help='图规模档位（large 为默认，元素 ≥60）')
    ap.add_argument('--strict-gutter', action='store_true',
                    help='把"无连线却留大缝"(gutter-oversize)升级为错误')
    ap.add_argument('--report', required=True, help='输出 JSON 报告路径')
    args = ap.parse_args()

    try:
        model = Model(args.source, args.format)
    except (OSError, ValueError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2

    errs, warns, stats = check(model, args.scale, args.strict_gutter)
    report = {'source': args.source, 'format': args.format,
              'verdict': 'pass' if not errs else 'insufficient',
              'stats': stats, 'errors': errs, 'warnings': warns[:40]}
    with open(args.report, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)

    print(json.dumps({'verdict': report['verdict'], 'canvas': stats['canvas'],
                      'free_ratio': stats['free_ratio'], 'errors': len(errs),
                      'warnings': len(warns)}, ensure_ascii=False))
    return 0 if not errs else 1


if __name__ == '__main__':
    sys.exit(main())