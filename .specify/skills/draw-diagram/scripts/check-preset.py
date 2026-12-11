#!/usr/bin/env python3
"""check-preset.py — 校验产物是否套用了默认样式预设（references/style-preset.md）。

默认样式是 CSS 式单点默认值：图元出生即带这套值。本脚本检查"是否真的套用了"：
  P1 最小间隙   任意相邻图元间距 >= gap.min（默认 4pt）
  P2 线宽上限   所有边 strokeWidth <= line.width.max（默认 2pt）
  P3 字号下限   所有标签 fontSize >= font.min（默认 10pt）
  P4 尺寸一致   同容器叶子行高统一
  P5 语义色数   填充色种类 <= fill.semantic.max（默认 5）

单位换算：1pt = 4/3 px（96dpi）。

退出码：0 通过 · 1 存在越界 · 2 参数/IO 错误
"""
import argparse
from html import unescape
import json
import re
import sys
import xml.etree.ElementTree as ET

PT2PX = 4.0 / 3.0

DEFAULT_PRESET = {
    'gap.min': 4,             # pt
    'line.width.max': 2,      # pt
    'font.min': 10,           # pt
    'fill.semantic.max': 5,   # 种类数
}

# 硬底线：不可被覆盖
HARD_FLOOR = {'gap.min', 'line.width.max'}


def parse_style(st):
    out = {}
    for part in (st or '').split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            out[k.strip()] = v.strip()
        elif part.strip():
            out[part.strip()] = True
    return out


def to_float(v, default=None):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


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
                self.style[cid] = st if isinstance(st, dict) else parse_style(st or '')
                self.label[cid] = str(c.get('value') or '')

    def vertices(self):
        return [c for c, v in self.cells.items() if v.get('vertex') in ('1', 1, True)]

    def edges(self):
        return [c for c, v in self.cells.items() if v.get('edge') in ('1', 1, True)]

    def parent(self, cid):
        return self.cells[cid].get('parent')

    def rel(self, cid):
        c = self.cells[cid]
        if hasattr(c, 'find'):
            g = c.find('mxGeometry')
            if g is None:
                return None
            return tuple(to_float(g.get(k), 0) for k in ('x', 'y', 'width', 'height'))
        g = c.get('mxGeometry') or c.get('-0-mxGeometry') or {}
        if not g:
            return None
        return tuple(to_float(g.get(k), 0) for k in ('x', 'y', 'width', 'height'))

    def abs_rect(self, cid):
        x = y = 0.0
        cur, n = cid, 0
        while cur and cur in self.cells and n < 80:
            r = self.rel(cur)
            if r:
                x += r[0]
                y += r[1]
            cur = self.parent(cur)
            n += 1
        r = self.rel(cid)
        return (x, y, r[2], r[3]) if r else None

    def is_container(self, cid):
        return bool(self.style.get(cid, {}).get('swimlane'))


def load_preset(path):
    """从 YAML 加载覆盖（无 YAML 依赖时退化为 key: value 行解析）。"""
    preset = dict(DEFAULT_PRESET)
    if not path:
        return preset
    txt = open(path, encoding='utf-8').read()
    for line in txt.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        m = re.match(r'^([\w.]+)\s*:\s*([\d.]+)\s*$', line)
        if not m:
            continue
        key, val = m.group(1), float(m.group(2))
        if key in HARD_FLOOR:
            # 硬底线不可放宽：只接受比默认更严格的覆盖
            if key == 'gap.min' and val < DEFAULT_PRESET[key]:
                print(f'warning: {key}={val} 低于硬底线 {DEFAULT_PRESET[key]}，已忽略',
                      file=sys.stderr)
                continue
            if key == 'line.width.max' and val > DEFAULT_PRESET[key]:
                print(f'warning: {key}={val} 超过硬上限 {DEFAULT_PRESET[key]}，已忽略',
                      file=sys.stderr)
                continue
        preset[key] = val
    return preset


def check(model, preset):
    errs, warns, stats = [], [], {}

    # P1 最小间隙：同父容器内横向相邻
    gap_min_px = preset['gap.min'] * PT2PX
    min_gap = None
    by_parent = {}
    for cid in model.vertices():
        by_parent.setdefault(model.parent(cid), []).append(cid)
    for pid, kids in by_parent.items():
        rows = {}
        for k in kids:
            r = model.rel(k)
            if r:
                rows.setdefault(round(r[1]), []).append((k, r))
        for _y, items in rows.items():
            items.sort(key=lambda t: t[1][0])
            for (k1, g1), (k2, g2) in zip(items, items[1:]):
                gap = g2[0] - (g1[0] + g1[2])
                if min_gap is None or gap < min_gap:
                    min_gap = gap
                if gap < gap_min_px:
                    errs.append({
                        'rule': 'P1-min-gap', 'parent': pid,
                        'pair': [k1, k2], 'actual_px': round(gap, 1),
                        'need_px': round(gap_min_px, 1),
                        'need_pt': preset['gap.min'],
                        'why': f'相邻图元间隙 {gap:.1f}px < {preset["gap.min"]}pt'
                               f'（{gap_min_px:.1f}px），会糊在一起',
                    })

    # P2 线宽上限
    wmax_pt = preset['line.width.max']
    widest = 0.0
    for eid in model.edges():
        st = model.style.get(eid, {})
        w = to_float(st.get('strokeWidth'), 1.0)
        if w is not None and w > widest:
            widest = w
        if w is not None and w > wmax_pt:
            errs.append({'rule': 'P2-line-width', 'edge': eid,
                         'actual_pt': w, 'need_max_pt': wmax_pt,
                         'why': f'线宽 {w}pt 超过上限 {wmax_pt}pt'})
    for cid in model.vertices():
        st = model.style.get(cid, {})
        w = to_float(st.get('strokeWidth'), 1.0)
        if w is not None and w > wmax_pt and not model.is_container(cid):
            warns.append({'rule': 'P2-line-width', 'cell': cid,
                          'actual_pt': w, 'need_max_pt': wmax_pt,
                          'why': f'图元描边 {w}pt 超过上限'})

    # P3 字号下限
    fmin = preset['font.min']
    smallest = None
    for cid in model.cells:
        st = model.style.get(cid, {})
        fs = to_float(st.get('fontSize'))
        if fs is None:
            continue
        if smallest is None or fs < smallest:
            smallest = fs
        if fs < fmin:
            errs.append({'rule': 'P3-font-size', 'cell': cid,
                         'label': str(model.label.get(cid) or '')[:24],
                         'actual_pt': fs, 'need_min_pt': fmin,
                         'why': f'字号 {fs}pt 小于最小可读字号 {fmin}pt'})

    # P6 边标签无填充（line.labelFill = none）
    for eid in model.edges():
        st = model.style.get(eid, {})
        bg = st.get('labelBackgroundColor')
        if bg is None:
            continue
        bg = str(bg).strip().lower()
        if bg not in ('none', ''):
            errs.append({'rule': 'P6-label-fill', 'edge': eid,
                         'actual': bg,
                         'why': f'边标签背景 {bg} 不透明，会遮断其下方穿过的线；应设 none'})

    # P4 尺寸一致：同容器叶子行高种类
    for pid, kids in by_parent.items():
        hts = {round(model.rel(k)[3]) for k in kids
               if model.rel(k) and not model.is_container(k)}
        if len(hts) > 2:
            warns.append({'rule': 'P4-row-height', 'parent': pid,
                          'heights': sorted(hts),
                          'why': f'同容器内 {len(hts)} 种行高，建议统一'})

    # P5 语义色数
    fills = set()
    for cid in model.vertices():
        f = (model.style.get(cid, {}).get('fillColor') or 'none').lower()
        if f not in ('none', '#ffffff', 'default'):
            fills.add(f)
    if len(fills) > preset['fill.semantic.max']:
        errs.append({'rule': 'P5-semantic-color', 'actual': len(fills),
                     'need_max': preset['fill.semantic.max'],
                     'colors': sorted(fills)[:8],
                     'why': f'填充色 {len(fills)} 种，超过语义上限'})

    stats = {'min_gap_px': round(min_gap, 1) if min_gap is not None else None,
             'min_gap_pt': round(min_gap / PT2PX, 2) if min_gap is not None else None,
             'max_stroke_pt': widest,
             'min_font_pt': smallest,
             'fill_colors': len(fills)}
    return errs, warns, stats


def architecture_label_issues(model):
    """High-confidence D3 violations only. This does not assess natural language or the companion notes."""
    issues = []
    folders = {cid for cid in model.vertices() if model.style[cid].get('shape') == 'folder'}
    for cid in model.vertices() + model.edges():
        raw = re.sub(r'<(?:br\b[^>]*|/div|/p)>', '\n', model.label[cid], flags=re.I)
        text = unescape(re.sub(r'<[^>]+>', '', raw)).strip()
        reason = None
        # Check even annotations: a directory listing inside the picture is not an appendix.
        if (re.search(r'(?:^|\n)[\s│|]*(?:[├└╰][─━-]+|[|`]--)', text)
                or (cid in folders and model.parent(cid) in folders
                    and any(model.parent(k) == cid for k in model.vertices()))):
            reason = '复杂文件树应放入独立文件视图；主图只保留有架构含义的实体。'
        elif model.style[cid].get('architectureRole') != 'annotation' and (
                re.search(r'\bv\d+(?:\.\d+)*\s*[/、,，]\s*v\d+\b', text, re.I)
                or re.search(r'(?:同左|同上)(?:[：:，（(]|$)', text)):
            reason = '使用独立可辨认的名称或动作，版本清单与实现说明按稳定 ID 移到说明区。'
        if reason:
            issues.append({'rule': 'D3-architecture-text', 'cell': cid, 'label': text[:96], 'why': reason})
    return issues


def main():
    ap = argparse.ArgumentParser(
        description='校验产物是否套用默认样式预设（style-preset.md）',
        epilog='退出码：0 通过 · 1 存在越界 · 2 参数或 IO 错误')
    ap.add_argument('source', help='.drawio 或 mxjson 文件路径')
    ap.add_argument('--format', choices=['drawio', 'mxjson'], default='drawio')
    ap.add_argument('--preset', default='', help='覆盖预设的 YAML/键值文件')
    ap.add_argument('--architecture-labels', action='store_true', help='架构图 D3：检查显式目录树、版本清单和位置指代')
    ap.add_argument('--report', required=True, help='输出 JSON 报告路径')
    args = ap.parse_args()

    try:
        model = Model(args.source, args.format)
        preset = load_preset(args.preset)
    except (OSError, ValueError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2

    errs, warns, stats = check(model, preset)
    if args.architecture_labels:
        text_issues = architecture_label_issues(model)
        stats['architecture_label_issues'] = len(text_issues)
        errs.extend(text_issues)
    report = {'source': args.source, 'format': args.format,
              'verdict': 'pass' if not errs else 'off-preset',
              'preset': {k: v for k, v in preset.items()},
              'stats': stats, 'errors': errs[:40], 'warnings': warns[:20]}
    with open(args.report, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)

    print(json.dumps({'verdict': report['verdict'], **stats,
                      'errors': len(errs), 'warnings': len(warns)},
                     ensure_ascii=False))
    return 0 if not errs else 1


if __name__ == '__main__':
    sys.exit(main())