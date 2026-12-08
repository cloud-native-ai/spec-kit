#!/usr/bin/env python3
"""check-legend-isolation.py — 校验"说明层"是否与业务图元视觉隔离。

说明层（legend layer）= 图例块 / 约束框 / 注释 / 待确认标记。
业务层（content layer）= 架构组件、分组容器、分区。

判据（references/visual-layering.md §3）：
  R1 shape      说明层不得与业务图元同形状（业务用 rect/swimlane，说明层须 note/text 等）
  R2 fill       说明层不得铺业务语义填充色
  R3 color-reuse 说明层文本内出现的色值，不得等于业务图元的填充色
  R4 stroke     说明层边框不得与业务图元同描边色 + 同线宽（样式指纹重合）
  R5 co-locate  说明层不得与业务图元同处一个父容器（须独立成区或图外）
  R6 layer-size 说明层字号须小于业务图元标签字号

说明项优先按 architectureRole=annotation 识别；无角色时用 --legend-id 或图例/legend/约束标记词。

退出码：0 通过 · 1 存在混淆 · 2 参数/IO 错误
"""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role

# 只认明确的说明层标记词（词头），避免把业务框里的'注：/待确认'误判为说明层
LEGEND_HINTS = ('图例', 'legend', 'Legend', '约束')


def parse_style(st):
    out = {}
    for part in (st or '').split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            out[k.strip()] = v.strip()
        elif part.strip():
            out[part.strip()] = True
    return out


def rel_geo(cell):
    g = cell.find('mxGeometry')
    if g is None:
        return None
    return tuple(float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))


class Model:
    def __init__(self, path, fmt):
        self.cells = {}
        self.style_of = {}
        self.label_of = {}
        if fmt == 'drawio':
            root = ET.parse(path).getroot()
            model = root.find('.//mxGraphModel')
            if model is None:
                raise ValueError('no mxGraphModel in file')
            for c in model.find('root').findall('mxCell'):
                cid = c.get('id')
                self.cells[cid] = c
                self.style_of[cid] = parse_style(c.get('style'))
                self.label_of[cid] = c.get('value') or ''
        else:
            data = json.load(open(path, encoding='utf-8'))
            for cid, c in (data.get('mxCellMap') or {}).items():
                self.cells[cid] = c
                st = c.get('style')
                if isinstance(st, dict):
                    self.style_of[cid] = {k: v for k, v in st.items() if v is not True}
                else:
                    self.style_of[cid] = parse_style(st or '')
                self.label_of[cid] = str(c.get('value') or '')

    def vertices(self):
        out = []
        for cid, c in self.cells.items():
            v = c.get('vertex')
            if v == '1' or v == 1 or v is True:
                out.append(cid)
        return out

    def parent(self, cid):
        return self.cells[cid].get('parent')

    def rect(self, cid):
        x = y = 0.0
        cur, n = cid, 0
        while cur and cur in self.cells and n < 80:
            c = self.cells[cur]
            if hasattr(c, 'find'):
                g = rel_geo(c)
            else:
                g = c.get('mxGeometry') or c.get('-0-mxGeometry') or {}
                if g:
                    try:
                        g = tuple(float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
                    except (TypeError, ValueError):
                        g = None
                else:
                    g = None
            if g:
                x += g[0]
                y += g[1]
            cur = c.get('parent')
            n += 1
        return (x, y)


def is_zone(m, cid):
    st = m.style_of.get(cid, {})
    role = architecture_role(st)
    if role is not None:
        return role == 'zone'
    return bool(st.get('swimlane')) and st.get('dashed') == '1' and str(st.get('strokeWidth')) == '2'


def is_legend(m, cid, explicit):
    role = architecture_role(m.style_of.get(cid))
    if role is not None:
        return role == 'annotation'
    if cid in explicit:
        return True
    if is_zone(m, cid):
        return False          # 分区是容器，本身不是说明层
    label = m.label_of.get(cid, '')
    head = label.strip()[:24]
    if any(head.startswith(h) or h in head[:12] for h in LEGEND_HINTS):
        return True
    # note 形状不作为判据：业务注解也用 note，单凭形状会误判。
    # 图例身份必须由标记词或 --legend-id 显式给出。
    return False


def main():
    ap = argparse.ArgumentParser(
        description='校验图例/说明层是否与业务图元视觉隔离',
        epilog='退出码：0 通过 · 1 存在混淆 · 2 参数或 IO 错误')
    ap.add_argument('source', help='.drawio 或 mxjson 文件路径')
    ap.add_argument('--format', choices=['drawio', 'mxjson'], default='drawio')
    ap.add_argument('--legend-id', action='append', default=[],
                    help='显式指定说明层元素 id（可多次）')
    ap.add_argument('--report', required=True, help='输出 JSON 报告路径')
    args = ap.parse_args()

    try:
        m = Model(args.source, args.format)
    except (OSError, ValueError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2

    verts = m.vertices()
    explicit = set(args.legend_id)
    legend = [c for c in verts if is_legend(m, c, explicit)]
    if not legend:
        report = {'source': args.source, 'verdict': 'no_legend',
                  'stats': {'vertices': len(verts), 'legend': 0},
                  'errors': [], 'warnings': [
                      {'rule': 'absent', 'why': '未识别到说明层元素；如确有图例请用 --legend-id 指定'}]}
        with open(args.report, 'w', encoding='utf-8') as fh:
            json.dump(report, fh, ensure_ascii=False, indent=1)
        print(json.dumps({'verdict': 'no_legend', 'legend': 0}, ensure_ascii=False))
        return 0

    content = [c for c in verts if c not in legend]
    errs, warns = [], []

    def sig(cid):
        st = m.style_of.get(cid, {})
        return {
            'shape': st.get('shape') or ('swimlane' if st.get('swimlane') else 'rect'),
            'fill': (st.get('fillColor') or 'none').lower(),
            'stroke': (st.get('strokeColor') or 'none').lower(),
            'sw': str(st.get('strokeWidth', '1')),
            'font': str(st.get('fontSize', '')),
        }

    content_sigs = {c: sig(c) for c in content}
    content_shapes = {s['shape'] for s in content_sigs.values()}
    content_fills = {s['fill'] for s in content_sigs.values()} - {'none', '#ffffff', 'default'}
    # 业务主填充色（被 ≥2 个业务图元使用，视为"语义色"）
    fill_freq = {}
    for s in content_sigs.values():
        if s['fill'] not in ('none', '#ffffff', 'default'):
            fill_freq[s['fill']] = fill_freq.get(s['fill'], 0) + 1
    semantic_fills = {f for f, n in fill_freq.items() if n >= 2}

    content_fonts = []
    for s in content_sigs.values():
        if s['font'].isdigit():
            content_fonts.append(int(s['font']))

    for c in legend:
        s = sig(c)
        label = m.label_of.get(c, '')[:26]
        # R1 shape
        if s['shape'] in content_shapes and s['shape'] in ('swimlane', 'rect'):
            errs.append({'rule': 'R1-shape', 'cell': c, 'label': label,
                         'actual': s['shape'],
                         'why': '说明层使用了业务图元的形状（swimlane/rect），读者会当成组件'})
        # R2 fill
        if s['fill'] in semantic_fills:
            errs.append({'rule': 'R2-fill', 'cell': c, 'label': label,
                         'actual': s['fill'],
                         'why': '说明层铺了业务语义填充色'})
        # R3 color-reuse：文本内色值撞业务填充色
        used = {v.lower() for v in re.findall(r"color=['\"]?(#[0-9A-Fa-f]{6})", m.label_of.get(c, ''))}
        clash = used & semantic_fills
        if clash:
            errs.append({'rule': 'R3-color-reuse', 'cell': c, 'label': label,
                         'actual': sorted(clash),
                         'why': '说明层正文直接复用业务填充色画色块，视觉上等同业务色'})
        # R5 co-locate：说明层不得与业务图元同处一行/一区
        #   - 同父容器直接判失败
        #   - 或父容器是分区，且该分区内还有业务图元，也判失败
        p = m.parent(c)
        siblings = [x for x in content if m.parent(x) == p]
        if siblings:
            errs.append({'rule': 'R5-co-locate', 'cell': c, 'label': label,
                         'actual': p, 'siblings': siblings[:4],
                         'why': f'说明层与 {len(siblings)} 个业务图元同处父容器 {p}，未独立成区'})
        elif is_zone(m, p):
            biz_children = [x for x in content if m.parent(x) == p]
            if biz_children:
                errs.append({'rule': 'R5-shared-zone', 'cell': c, 'label': label,
                             'actual': p, 'biz': biz_children[:4],
                             'why': f'说明层与 {len(biz_children)} 个业务图元同处分区 {p}'})
        # R6 font size
        if s['font'].isdigit() and content_fonts:
            if int(s['font']) >= max(content_fonts):
                warns.append({'rule': 'R6-font', 'cell': c, 'label': label,
                              'actual': int(s['font']), 'content_max': max(content_fonts),
                              'why': '说明层字号不小于业务标签最大字号，层级不分明'})

    # R4 stroke 指纹重合（同 stroke + 同线宽）
    for c in legend:
        s = sig(c)
        for cid, cs in content_sigs.items():
            if s['stroke'] == cs['stroke'] and s['sw'] == cs['sw'] and s['stroke'] != 'none':
                warns.append({'rule': 'R4-stroke', 'cell': c, 'label': m.label_of.get(c, '')[:26],
                              'matches': cid, 'stroke': s['stroke'], 'sw': s['sw'],
                              'why': '说明层与业务图元边框样式完全相同'})
                break

    report = {'source': args.source, 'verdict': 'pass' if not errs else 'confusable',
              'stats': {'vertices': len(verts), 'legend': len(legend),
                        'content': len(content),
                        'semantic_fills': sorted(semantic_fills)},
              'legend_ids': legend, 'errors': errs, 'warnings': warns[:30]}
    with open(args.report, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)
    print(json.dumps({'verdict': report['verdict'], 'legend': len(legend),
                      'content': len(content), 'errors': len(errs),
                      'warnings': len(warns)}, ensure_ascii=False))
    return 0 if not errs else 1


if __name__ == '__main__':
    sys.exit(main())