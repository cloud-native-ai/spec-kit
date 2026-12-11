#!/usr/bin/env python3
"""check-grid.py — 校验"同层同尺寸 + 槽位对齐"（references/grid-and-size.md）。

把"图元大小乱不乱"从主观印象变成可复算的数字：
  G1 同层宽度方差   同一父容器内并排叶子的宽度极差 / 中位数
  G2 行高一致       同容器内行高种类数
  G3 左边缘对齐     同列（x 相近）子图元左边缘偏差
  G4 槽位等距       同排相邻子图元起点间距的一致性
  G5 通栏占比       通栏行占比过高提示拆容器

退出码：0 通过 · 1 存在尺寸/对齐问题 · 2 参数/IO 错误
"""
import argparse
import json
import statistics
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role


def rel_geo(cell):
    g = cell.find('mxGeometry')
    if g is None:
        return None
    return tuple(float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))


def parse_style(st):
    out = {}
    for part in (st or '').split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            out[k.strip()] = v.strip()
        elif part.strip():
            out[part.strip()] = True
    return out


class Model:
    def __init__(self, path, fmt):
        self.cells = {}
        self.style = {}
        self.label = {}
        if fmt == 'drawio':
            root = ET.parse(path).getroot()
            model = root.find('.//mxGraphModel')
            if model is None:
                raise ValueError('no mxGraphModel in file')
            for c in model.find('root').findall('mxCell'):
                cid = c.get('id')
                self.cells[cid] = c
                self.style[cid] = parse_style(c.get('style'))
                self.label[cid] = c.get('value') or ''
        else:
            data = json.load(open(path, encoding='utf-8'))
            for cid, c in (data.get('mxCellMap') or {}).items():
                self.cells[cid] = c
                st = c.get('style')
                self.style[cid] = (st if isinstance(st, dict) else parse_style(st or ''))
                self.label[cid] = str(c.get('value') or '')

    def vertices(self):
        return [c for c, v in self.cells.items()
                if v.get('vertex') in ('1', 1, True)]

    def parent(self, cid):
        return self.cells[cid].get('parent')

    def is_zone(self, cid):
        st = self.style.get(cid, {})
        role = architecture_role(st)
        if role is not None:
            return role == 'zone'
        return bool(st.get('swimlane')) and st.get('dashed') == '1' \
            and str(st.get('strokeWidth')) == '2'

    def is_container(self, cid):
        st = self.style.get(cid, {})
        role = architecture_role(st)
        if role is not None:
            return role == 'container'
        return bool(st.get('swimlane')) and not self.is_zone(cid)

    def rel(self, cid):
        c = self.cells[cid]
        if hasattr(c, 'find'):
            return rel_geo(c)
        g = c.get('mxGeometry') or c.get('-0-mxGeometry') or {}
        if not g:
            return None
        try:
            return tuple(float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
        except (TypeError, ValueError):
            return None


def overlaps_1d(a0, a1, b0, b1):
    return min(a1, b1) - max(a0, b0)


def check(model, tolerance, align="both"):
    errs, warns, stats = [], [], []
    verts = model.vertices()

    # 按父容器分组，取"叶子"（非容器非分区）
    groups = {}
    for cid in verts:
        if model.is_zone(cid):
            continue
        p = model.parent(cid)
        if model.is_zone(cid) or model.is_container(cid):
            continue
        groups.setdefault(p, []).append(cid)

    worst = []
    for pid, kids in groups.items():
        rows = {}
        for k in kids:
            r = model.rel(k)
            if not r:
                continue
            rows.setdefault(round(r[1]), []).append((k, r))
        if not rows:
            continue

        # G1 同层宽度方差：只看多元素行（align 含 width 时）
        row_spreads = []
        for y, items in rows.items():
            if len(items) < 2:
                continue
            ws = [r[2] for _k, r in items]
            med = statistics.median(ws)
            if med <= 0:
                continue
            spread = (max(ws) - min(ws)) / med
            row_spreads.append((spread, y, len(items)))
            if align in ('width', 'both') and spread > tolerance:
                worst.append({
                    'rule': 'G1-width-spread', 'parent': pid, 'row_y': y,
                    'count': len(items),
                    'min_w': round(min(ws), 1), 'max_w': round(max(ws), 1),
                    'spread': round(spread, 3), 'tolerance': tolerance,
                    'why': f'同排 {len(items)} 个图元宽度 {min(ws):.0f}–{max(ws):.0f}，'
                           f'极差达中位数的 {spread:.0%}，应统一档位',
                })

        # G2 行高一致
        heights = sorted({round(r[3]) for y, items in rows.items() for _k, r in items})
        if len(heights) > 2:
            errs.append({'rule': 'G2-row-height', 'parent': pid,
                         'heights': heights,
                         'why': f'同一容器内出现 {len(heights)} 种行高 {heights}，应 ≤2 种'})

        # G3 左边缘对齐：同列（x 相近）左边缘偏差
        xs = sorted({round(r[0]) for y, items in rows.items() for _k, r in items})
        if len(xs) > 1:
            near = []
            for i in range(len(xs)):
                col = [x for x in xs if abs(x - xs[i]) <= 6]
                if len(col) > 1:
                    near.append(col)
            for col in near:
                if max(col) - min(col) > 2:
                    errs.append({'rule': 'G3-left-align', 'parent': pid,
                                 'columns': col,
                                 'why': f'近似同列的左边缘散布 {min(col)}–{max(col)}px，偏差 >2px'})

        # G4 槽位等距
        for y, items in rows.items():
            if len(items) < 3:
                continue
            starts = sorted(r[0] for _k, r in items)
            gaps = [b - a for a, b in zip(starts, starts[1:])]
            if len(gaps) < 2:
                continue
            med = statistics.median(gaps)
            if med <= 0:
                continue
            sd = statistics.pstdev(gaps)
            if sd / med > 0.20:
                errs.append({'rule': 'G4-slot-pitch', 'parent': pid, 'row_y': y,
                             'gaps': [round(g) for g in gaps],
                             'sd_ratio': round(sd / med, 3),
                             'why': f'同排起点间距不匀 {[round(g) for g in gaps]}，'
                                    f'应等距槽位（变异 >20%）'})

        # G5 通栏占比
        full_rows = [y for y, items in rows.items()
                     if len(items) == 1 and items[0][1][2] > 300]
        if len(rows) and len(full_rows) / len(rows) > 1 / 3:
            warns.append({'rule': 'G5-full-row', 'parent': pid,
                          'full_rows': len(full_rows), 'total_rows': len(rows),
                          'why': '通栏行占比过高，考虑拆分子容器'})

        if row_spreads:
            stats.append({'parent': pid, 'rows': len(rows),
                          'max_spread': round(max(s for s, _y, _n in row_spreads), 3)})

    # G6 同层容器等高（align 含 height 时）：同一父容器下并排的子容器高度应一致
    if align in ('height', 'both'):
        cont_by_parent = {}
        for cid in verts:
            if model.is_zone(cid) or not model.is_container(cid):
                continue
            p0 = model.parent(cid)
            r = model.rel(cid)
            if r:
                cont_by_parent.setdefault(p0, []).append((cid, r))
        for pid, items in cont_by_parent.items():
            if len(items) < 2:
                continue
            # 只比并排的（y 重叠）
            items.sort(key=lambda t: t[1][0])
            hgroups = []
            cur = [items[0]]
            for prev, nxt in zip(items, items[1:]):
                pr, nr = prev[1], nxt[1]
                y_ov = overlaps_1d(pr[1], pr[1] + pr[3], nr[1], nr[1] + nr[3])
                if y_ov > min(pr[3], nr[3]) * 0.5:
                    cur.append(nxt)
                else:
                    hgroups.append(cur)
                    cur = [nxt]
            hgroups.append(cur)
            for group in hgroups:
                if len(group) < 2:
                    continue
                # 排除 sidecar（并排沙箱）：它与主列高度天然不同，不参与等高对齐
                group = [t for t in group
                         if not any(h in str(model.label.get(t[0]) or '')
                                    for h in ('沙箱', 'Guest'))]
                if len(group) < 2:
                    continue
                hs = [r[3] for _c, r in group]
                med = statistics.median(hs)
                if med <= 0:
                    continue
                spread = (max(hs) - min(hs)) / med
                if spread > tolerance:
                    worst.append({
                        'rule': 'G6-height-spread', 'parent': pid,
                        'group': [c for c, _r in group],
                        'heights': [round(h) for h in hs],
                        'spread': round(spread, 3), 'tolerance': tolerance,
                        'why': f'并排容器高度 {[round(h) for h in hs]}，极差达中位数的 '
                               f'{spread:.0%}，应等高对齐（align-height）',
                    })

    # G7 文字溢出：估算文字所需宽度 > 实际宽度 → 文字装不下（应换档或改 full 通栏）
    import re as _re

    def _plain(t):
        return _re.sub(r'<[^>]+>', '', t or '')

    def _need_w(t):
        # 中文 12px/字、英文数字 6.5px/字 + 左右内边距 14
        # 多行文本（<br/> 或换行）按"最长行"判定，不是把全部文字当一行累加——
        # 否则 3~4 行的说明块会被误判为溢出（实测反例：图例块 h=78 被判超 113%）。
        raw = _re.sub(r'<br\s*/?>', '\n', t or '')
        lines = [ln for ln in (_plain(raw)).split('\n')]
        if not lines:
            return 14
        return max(sum(12 if ord(ch) > 127 else 6.5 for ch in ln) for ln in lines) + 14

    def _has_children(cid):
        # 兼容 drawio(Element) 与 mxjson(dict) 两种载体
        for c in model.cells.values():
            par = c.get('parent') if hasattr(c, 'get') else None
            if par == cid:
                return True
        return False

    for cid in verts:
        # 只有"真的装着子图元的容器"才跳过；无子元素的文本块（swimlane 但实为多行说明）
        # 仍要检查文字装不装得下——实测反例：n131/n146/n148 是文本块却被当容器绕过。
        if model.is_zone(cid) or (model.is_container(cid) and _has_children(cid)):
            continue
        r = model.rel(cid)
        if not r or r[2] <= 0:
            continue
        need = _need_w(model.label.get(cid, ''))
        # 自动换行块（whiteSpace=wrap / html=1）只要"换行后总行高装得下"即可，
        # 不能只按单行宽度判定——否则合法的多行说明会被误报。
        st = model.style.get(cid, {})
        wrap = str(st.get('whiteSpace', '')).lower() == 'wrap' or st.get('html') == '1'
        if wrap and r[3] > 0:
            # 估算某行宽度容量（扣内边距），算出所需行数，再与可用行数比较
            cap = max(r[2] - 14, 12)
            plain = _plain(_re.sub(r'<br\s*/?>', '\n', model.label.get(cid, '')))
            total_lines = 0
            for seg in plain.split('\n'):
                wsum = sum(12 if ord(ch) > 127 else 6.5 for ch in seg)
                total_lines += max(1, int(-(-wsum // cap)))
            line_h = 16.0
            need_h = total_lines * line_h + 8
            if need_h <= r[3] * 1.05:
                continue          # 换行后装得下 → 合规
            worst.append({
                'rule': 'G7-text-overflow', 'cell': cid,
                'label': plain.replace('\n', ' ')[:30],
                'width': round(r[2], 1), 'need_width': round(need, 1),
                'ratio': round(need_h / r[3], 2),
                'why': f'换行需 {total_lines} 行（约 {need_h:.0f}px 高）但框高仅 {r[3]:.0f}px，'
                       f'应加大高度或缩短文本',
            })
            continue
        if need > r[2] * 1.10:      # 单行块：超 10% 即判定装不下
            worst.append({
                'rule': 'G7-text-overflow', 'cell': cid,
                'label': _plain(model.label.get(cid, ''))[:30],
                'width': round(r[2], 1), 'need_width': round(need, 1),
                'ratio': round(need / r[2], 2),
                'why': f'文字需 {need:.0f}px 但框宽仅 {r[2]:.0f}px（超 {need/r[2]-1:.0%}），'
                       f'应升档位或改 full 通栏',
            })

    report_errs = errs + worst
    return report_errs, warns, {
        'containers': len(groups),
        'leaves': sum(len(k) for k in groups.values()),
        'tolerance': tolerance,
        'per_container': sorted(stats, key=lambda s: -s['max_spread'])[:12],
    }


def main():
    ap = argparse.ArgumentParser(
        description='校验同层图元尺寸一致性与槽位对齐（grid-and-size.md）',
        epilog='退出码：0 通过 · 1 存在尺寸/对齐问题 · 2 参数或 IO 错误')
    ap.add_argument('source', help='.drawio 或 mxjson 文件路径')
    ap.add_argument('--format', choices=['drawio', 'mxjson'], default='drawio')
    ap.add_argument('--align', choices=['width', 'height', 'both'], default='both',
                    help='校验哪个对齐维度（默认 both）')
    ap.add_argument('--tolerance', type=float, default=0.25,
                    help='同排宽度极差/中位数的上限（默认 0.25 = 25%%）')
    ap.add_argument('--report', required=True, help='输出 JSON 报告路径')
    args = ap.parse_args()

    try:
        model = Model(args.source, args.format)
    except (OSError, ValueError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2

    errs, warns, stats = check(model, args.tolerance, args.align)
    report = {'source': args.source, 'format': args.format,
              'verdict': 'pass' if not errs else 'misaligned',
              'stats': stats, 'errors': errs[:40], 'warnings': warns[:20]}
    with open(args.report, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)

    print(json.dumps({'verdict': report['verdict'],
                      'containers': stats['containers'],
                      'leaves': stats['leaves'],
                      'errors': len(errs), 'warnings': len(warns)},
                     ensure_ascii=False))
    return 0 if not errs else 1


if __name__ == '__main__':
    sys.exit(main())