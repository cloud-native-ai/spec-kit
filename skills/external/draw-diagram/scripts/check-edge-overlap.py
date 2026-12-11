#!/usr/bin/env python3
"""check-edge-overlap.py — 校验线与线之间是否重叠/贴太近（references/style-preset.md `line.minGap`）。

两条线贴在一起会被读成一粗一细或一条线，导致关系读错。本脚本检测：

  O1 共线重叠   两段线在同一直线上、区间相交 → 重叠长度 > 0 即失败
  O2 平行过近   两段平行线垂直距离 < line.minGap → 失败
  O3 交叉点     两段线真正交叉（非端点）→ 只统计，默认不失败
                （交叉无法完全避免，但共线/贴线可以）

单位：1pt = 4/3 px（96dpi）。

退出码：0 通过 · 1 存在重叠/过近 · 2 参数/IO 错误
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET

PT2PX = 4.0 / 3.0
DEFAULT_MIN_GAP_PT = 1.0


def to_float(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


class Model:
    def __init__(self, path, fmt):
        self.cells = {}
        if fmt == 'drawio':
            root = ET.parse(path).getroot()
            m = root.find('.//mxGraphModel')
            if m is None:
                raise ValueError('no mxGraphModel in file')
            for c in m.find('root').findall('mxCell'):
                self.cells[c.get('id')] = c
            self._xml = True
        else:
            data = json.load(open(path, encoding='utf-8'))
            for cid, c in (data.get('mxCellMap') or {}).items():
                self.cells[cid] = c
            self._xml = False

    def rel(self, cid):
        c = self.cells[cid]
        if self._xml:
            g = c.find('mxGeometry')
            if g is None:
                return None
            return tuple(to_float(g.get(k)) for k in ('x', 'y', 'width', 'height'))
        g = c.get('mxGeometry') or c.get('-0-mxGeometry') or {}
        if not g:
            return None
        return tuple(to_float(g.get(k)) for k in ('x', 'y', 'width', 'height'))

    def abs_rect(self, cid):
        x = y = 0.0
        cur, n = cid, 0
        while cur and cur in self.cells and n < 80:
            r = self.rel(cur)
            if r:
                x += r[0]
                y += r[1]
            cur = self.cells[cur].get('parent')
            n += 1
        r = self.rel(cid)
        return (x, y, r[2], r[3]) if r else None

    def center(self, cid):
        r = self.abs_rect(cid)
        return (r[0] + r[2] / 2, r[1] + r[3] / 2) if r else None

    def edges(self):
        return [c for c, v in self.cells.items() if v.get('edge') in ('1', 1, True)]

    def waypoints(self, eid):
        c = self.cells[eid]
        pts = []
        if self._xml:
            g = c.find('mxGeometry')
            if g is not None:
                arr = g.find('Array')
                if arr is not None:
                    for mp in arr.findall('mxPoint'):
                        pts.append((to_float(mp.get('x')), to_float(mp.get('y'))))
        else:
            g = c.get('mxGeometry') or c.get('-0-mxGeometry') or {}
            mps = (g.get('Array') or {}).get('mxPoint')
            # 钉钉 store 的 mxPoint 可能是 list、也可能是单个 dict
            if isinstance(mps, dict):
                mps = [mps]
            for mp in (mps or []):
                if isinstance(mp, dict):
                    pts.append((to_float(mp.get('x')), to_float(mp.get('y'))))
        return pts


def _style_get(model, eid, key, default):
    c = model.cells[eid]
    st = c.get('style')
    if isinstance(st, dict):
        v = st.get(key, default)
    else:
        v = default
        for kv in (st or '').split(';'):
            if kv.startswith(key + '='):
                v = kv.split('=', 1)[1]
                break
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def _anchor(rect, fx, fy):
    return (rect[0] + rect[2] * fx, rect[1] + rect[3] * fy)


def polyline(model, eid):
    """边的折线：源 exit 锚点 → waypoints → 靶 entry 锚点。

    用 exit/entry 锚点而非中心：多条边指向同一目标时，
    中心近似会让它们"天然重合"，产生大量假阳性。
    """
    c = model.cells[eid]
    s, t = c.get('source'), c.get('target')
    if not s or not t or s not in model.cells or t not in model.cells:
        return None
    rs, rt = model.abs_rect(s), model.abs_rect(t)
    if not rs or not rt:
        return None
    p = _anchor(rs, _style_get(model, eid, 'exitX', 0.5),
                _style_get(model, eid, 'exitY', 0.5))
    q = _anchor(rt, _style_get(model, eid, 'entryX', 0.5),
                _style_get(model, eid, 'entryY', 0.5))
    return [p] + model.waypoints(eid) + [q]


def segments(pts):
    return [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]


def seg_dir(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    if abs(dx) < 0.5 and abs(dy) < 0.5:
        return None
    if abs(dy) < 0.5:
        return ('H', round(a[1], 2))
    if abs(dx) < 0.5:
        return ('V', round(a[0], 2))
    # 斜线：用归一化方向
    import math
    L = math.hypot(dx, dy)
    return ('D', round(dx / L, 3), round(dy / L, 3))


def overlap_len_1d(a0, a1, b0, b1):
    lo, hi = max(min(a0, a1), min(b0, b1)), min(max(a0, a1), max(b0, b1))
    return max(0.0, hi - lo)


def cross_point(p1, p2, p3, p4):
    """两线段交点（非平行时）；返回 (x, y) 或 None。"""
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-9:
        return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    u = ((x1 - x3) * (y1 - y2) - (y1 - y3) * (x1 - x2)) / den
    if 0 <= t <= 1 and 0 <= u <= 1:
        return (round(x1 + t * (x2 - x1), 1), round(y1 + t * (y2 - y1), 1))
    return None


def check(model, min_gap_pt):
    min_gap_px = min_gap_pt * PT2PX
    errs, warns = [], []
    polys = {}
    for eid in model.edges():
        pl = polyline(model, eid)
        if pl and len(pl) >= 2:
            polys[eid] = pl

    ids = list(polys)
    collinear_total = 0.0
    crossings = 0
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            ea, eb = ids[i], ids[j]
            for sa in segments(polys[ea]):
                da = seg_dir(*sa)
                if da is None:
                    continue
                for sb in segments(polys[eb]):
                    db = seg_dir(*sb)
                    if db is None:
                        continue
                    # O1 共线（同向、同一坐标轴位置）
                    if da[0] in ('H', 'V') and db[0] == da[0] and abs(da[1] - db[1]) < 0.5:
                        if da[0] == 'H':
                            L = overlap_len_1d(sa[0][0], sa[1][0], sb[0][0], sb[1][0])
                        else:
                            L = overlap_len_1d(sa[0][1], sa[1][1], sb[0][1], sb[1][1])
                        if L > 0.5:
                            collinear_total += L
                            # 扇入判定：两条边共享同一 target 的同一 entry 锚点
                            ta = model.cells[ea].get('target')
                            tb = model.cells[eb].get('target')
                            is_fan_in = (ta and ta == tb)
                            rec = {
                                'rule': 'fan_in_overlap' if is_fan_in else 'O1-collinear',
                                'edges': [ea, eb], 'axis': da[0], 'coord': da[1],
                                'overlap_px': round(L, 1), 'overlap_pt': round(L / PT2PX, 2),
                                'why': (f'扇入同一目标的同一入口，重合 {L:.1f}px（可接受但应尽量短）'
                                        if is_fan_in else
                                        f'两条线共线重叠 {L:.1f}px（{L/PT2PX:.1f}pt），读者会看成一条线'),
                            }
                            (warns if is_fan_in else errs).append(rec)
                        continue
                    # O2 平行过近
                    if da[0] in ('H', 'V') and db[0] == da[0]:
                        dist = abs(da[1] - db[1])
                        # 投影需相交才谈"并行贴线"
                        if da[0] == 'H':
                            ov = overlap_len_1d(sa[0][0], sa[1][0], sb[0][0], sb[1][0])
                        else:
                            ov = overlap_len_1d(sa[0][1], sa[1][1], sb[0][1], sb[1][1])
                        if ov > 0.5 and 0 < dist < min_gap_px:
                            errs.append({
                                'rule': 'O2-parallel-gap', 'edges': [ea, eb],
                                'axis': da[0], 'distance_px': round(dist, 2),
                                'need_pt': min_gap_pt,
                                'why': f'两条平行线相距 {dist:.2f}px < {min_gap_pt}pt'
                                       f'（{min_gap_px:.2f}px），会糊在一起',
                            })
                        continue
                    # O3 交叉（统计）
                    cp = cross_point(sa[0], sa[1], sb[0], sb[1])
                    if cp:
                        crossings += 1
                        warns.append({'rule': 'O3-crossing', 'edges': [ea, eb],
                                      'at': cp,
                                      'why': '两条线在此交叉（不可避免时通过布局减少）'})

    stats = {'edges': len(polys), 'collinear_px': round(collinear_total, 1),
             'collinear_pt': round(collinear_total / PT2PX, 2),
             'crossings': crossings, 'min_gap_pt': min_gap_pt}
    return errs, warns, stats


def main():
    ap = argparse.ArgumentParser(
        description='校验线与线之间的重叠/过近（style-preset.md line.minGap）',
        epilog='退出码：0 通过 · 1 存在重叠或过近 · 2 参数或 IO 错误')
    ap.add_argument('source', help='.drawio 或 mxjson 文件路径')
    ap.add_argument('--format', choices=['drawio', 'mxjson'], default='drawio')
    ap.add_argument('--min-gap', type=float, default=DEFAULT_MIN_GAP_PT,
                    help=f'线线最小间距（pt，默认 {DEFAULT_MIN_GAP_PT}）')
    ap.add_argument('--report', required=True, help='输出 JSON 报告路径')
    args = ap.parse_args()

    try:
        model = Model(args.source, args.format)
    except (OSError, ValueError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2

    errs, warns, stats = check(model, args.min_gap)
    report = {'source': args.source, 'format': args.format,
              'verdict': 'pass' if not errs else 'overlapping',
              'stats': stats, 'errors': errs[:40], 'warnings': warns[:20]}
    with open(args.report, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)

    print(json.dumps({'verdict': report['verdict'], **stats,
                      'errors': len(errs), 'warnings': len(warns)},
                     ensure_ascii=False))
    return 0 if not errs else 1


if __name__ == '__main__':
    sys.exit(main())