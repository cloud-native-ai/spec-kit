#!/usr/bin/env python3
"""extract-svg-layout.py — 从 PlantUML 渲染的 SVG 提取「布局探针」（layout probe）。

用途（两阶段流程的阶段 1 末）：把 LDM 写成一版 PlantUML、渲染成 SVG，
再用本脚本抽出**真实布局引擎给出的几何**，作为阶段 2 的输入。
这样阶段 2 继承的是「布局引擎算出来的位置」，而不是人工规划的坐标。

提取内容：
  canvas      viewBox 宽高
  entities    每个 <g class="entity"> 的 id / 限定名 / 文本 / rect(x,y,w,h)
  clusters    每个 <g class="cluster"> 的 id / 限定名 / 文本 / 边界(由 path 求包围盒)
  links       每条 <g class="link"> 的两端 entity id / 类型 / 路径起止点

输出：一份 JSON（schema 见 references/layout-probe.md）

退出码：0 成功 · 1 解析失败（无 entity/cluster）· 2 参数/IO 错误
"""
import argparse
import html
import json
import re
import sys
import xml.etree.ElementTree as ET

NS = '{http://www.w3.org/2000/svg}'


def _tag(el):
    t = el.tag
    return t[len(NS):] if t.startswith(NS) else t


def text_of(el):
    """收集元素内所有 <text> 的文字并拼接。"""
    parts = []
    for t in el.iter():
        if _tag(t) == 'text' and t.text:
            parts.append(html.unescape(t.text))
    return ' '.join(p.strip() for p in parts if p.strip())


def path_bbox(d):
    """从 path 的 d 属性算包围盒。

    只取**命令目的点**（M/L/C 的终点、A 的终点），
    不取弧线 rx,ry 与 C 的控制点——否则会把包围盒撑大（实测 cluster B 被撑成含 A）。
    """
    d = d or ''
    xs, ys = [], []
    # 逐命令扫描
    for cmd_m in re.finditer(r'([MLCAZ])([^MLCAZ]*)', d):
        cmd, argstr = cmd_m.group(1), cmd_m.group(2)
        nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', argstr)]
        if cmd in ('M', 'L') and len(nums) >= 2:
            xs.append(nums[-2]); ys.append(nums[-1])
        elif cmd == 'C' and len(nums) >= 6:
            # 三次贝塞尔：取终点（最后两个数）
            xs.append(nums[-2]); ys.append(nums[-1])
        elif cmd == 'A' and len(nums) >= 7:
            # 弧线：rx ry rot laf sf x y → 取最后两个（终点）
            xs.append(nums[-2]); ys.append(nums[-1])
    if not xs:
        return None
    return (min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))


def first_rect(el):
    for c in el.iter():
        if _tag(c) == 'rect':
            try:
                return (float(c.get('x', 0)), float(c.get('y', 0)),
                        float(c.get('width', 0)), float(c.get('height', 0)))
            except (TypeError, ValueError):
                return None
    return None


def link_endpoints(el):
    """link 的起止点：取 <path> 的 M 起点与最后一个坐标点。"""
    for c in el.iter():
        if _tag(c) == 'path':
            d = c.get('d') or ''
            pts = [(float(m.group(1)), float(m.group(2)))
                   for m in re.finditer(r'(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)', d)]
            if pts:
                return {'start': list(pts[0]), 'end': list(pts[-1])}
    return None


def parse(svg_path):
    tree = ET.parse(svg_path)
    root = tree.getroot()
    vb = root.get('viewBox') or ''
    canvas = None
    m = re.match(r'\s*([\d.-]+)[\s,]+([\d.-]+)[\s,]+([\d.-]+)[\s,]+([\d.-]+)', vb)
    if m:
        canvas = {'w': float(m.group(3)), 'h': float(m.group(4))}

    entities, clusters, links = [], [], []
    for el in root.iter():
        if _tag(el) != 'g':
            continue
        cls = (el.get('class') or '').split()
        if 'entity' in cls:
            r = first_rect(el)
            entities.append({
                'id': el.get('id'),
                'qualified_name': el.get('data-qualified-name'),
                'text': text_of(el),
                'box': {'x': r[0], 'y': r[1], 'w': r[2], 'h': r[3]} if r else None,
            })
        elif 'cluster' in cls:
            box = None
            for c in el.iter():
                if _tag(c) == 'path':
                    box = path_bbox(c.get('d'))
                    if box:
                        break
            if box is None:
                box = first_rect(el)
            clusters.append({
                'id': el.get('id'),
                'qualified_name': el.get('data-qualified-name'),
                'text': text_of(el),
                'box': {'x': box[0], 'y': box[1], 'w': box[2], 'h': box[3]} if box else None,
            })
        elif 'link' in cls:
            ep = link_endpoints(el)
            links.append({
                'id': el.get('id'),
                'from': el.get('data-entity-1'),
                'to': el.get('data-entity-2'),
                'type': el.get('data-link-type'),
                'endpoints': ep,
            })
    return canvas, entities, clusters, links


def main():
    ap = argparse.ArgumentParser(
        description='从 PlantUML SVG 提取布局探针（entity/cluster/link 的绝对几何）',
        epilog='退出码：0 成功 · 1 解析失败 · 2 参数/IO 错误')
    ap.add_argument('svg', help='PlantUML 渲染出的 .svg')
    ap.add_argument('--out', required=True, help='输出 layout-probe.json')
    ap.add_argument('--source', default='', help='对应 .puml 路径（写入源信息）')
    args = ap.parse_args()

    try:
        canvas, entities, clusters, links = parse(args.svg)
    except (OSError, ET.ParseError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2

    if not entities and not clusters:
        print('error: no entity/cluster found in SVG（确认是 PlantUML 输出且含元素）',
              file=sys.stderr)
        return 1

    probe = {
        'schemaVersion': '1.0',
        'kind': 'draw-diagram.layout-probe',
        'source': {'svg': args.svg, 'puml': args.source or None,
                   'engine': 'plantuml'},
        'canvas': canvas,
        'entities': entities,
        'clusters': clusters,
        'links': links,
        'counts': {'entities': len(entities), 'clusters': len(clusters),
                   'links': len(links)},
    }
    with open(args.out, 'w', encoding='utf-8') as fh:
        json.dump(probe, fh, ensure_ascii=False, indent=1)

    print(json.dumps({'ok': True, 'canvas': canvas, **probe['counts'],
                      'out': args.out}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())