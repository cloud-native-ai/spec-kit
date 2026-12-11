#!/usr/bin/env python3
"""check-visual-encoding.py — validate layout planning and render a cross-engine legend.

The front door owns the semantic plan; engines may embed the legend natively or place the
rendered legend.svg beside the diagram inside the same <figure>. This script never edits the
native diagram and never invents meanings: every entry must be declared in encoding_plan.

Commands
  check  --semantics FILE [--drawio UNCOMPRESSED-FILE] [--legend-svg FILE] --output NEW-report.json
  render --semantics FILE --output NEW-legend.svg

Exit 0 pass/written · 1 validation errors (report still written) · 2 usage or I/O.
"""
import argparse, json, sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

PALETTE = {
    "red": "#D93025", "blue": "#1A73E8", "green": "#188038",
    "orange": "#F9AB00", "purple": "#9334E6",
}
CHANNELS = ("colors", "lines", "shapes")


def load(path):
    try: return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e: raise ValueError(f"cannot read JSON {path}: {e}")


def new_output(path):
    p=Path(path)
    if p.exists() or p.is_symlink(): raise ValueError(f"refusing to overwrite: {p}")
    if not p.parent.is_dir(): raise ValueError(f"parent missing: {p.parent}")
    return p


def drawio_cells(path):
    p = Path(path)
    if p.stat().st_size > 32 * 1024 * 1024:
        raise ValueError('drawio exceeds 32 MiB')
    raw = p.read_text(encoding='utf-8')
    if '<!DOCTYPE' in raw or '<!ENTITY' in raw:
        raise ValueError('drawio DTD/entities unsupported')
    try:
        graph = ET.fromstring(raw)
    except ET.ParseError as exc:
        raise ValueError(f'invalid drawio XML: {exc}') from exc
    if graph.tag == 'mxfile':
        pages = graph.findall('diagram')
        if len(pages) != 1 or len(pages[0].findall('mxGraphModel')) != 1:
            raise ValueError('expected one uncompressed drawio page')
        graph = pages[0].find('mxGraphModel')
    if graph.tag != 'mxGraphModel' or len(graph.findall('root')) != 1 or graph.find('mxStylesheet') is not None:
        raise ValueError('expected a plain mxGraphModel without a stylesheet')
    result, seen = {}, set()
    for c in graph.find('root'):
        cid = c.get('id')
        if c.tag != 'mxCell' or not cid or cid in seen:
            raise ValueError(f'unsupported or duplicate drawio cell: {cid}')
        seen.add(cid)
        if c.get('visible','1') != '1' or c.get('collapsed','0') != '0':
            raise ValueError(f'cell {cid}: hidden/collapsed content requires manual readback')
        flags = (c.get('vertex','0'), c.get('edge','0'))
        if flags == ('0','0') and c.find('mxGeometry') is None:
            continue
        if flags not in (('1','0'),('0','1')):
            raise ValueError(f'cell {cid}: unknown carrier')
        styles, names = {}, set()
        for token in c.get('style','').split(';'):
            key, sep, val = token.strip().partition('=')
            if sep:
                styles[key] = val
            elif key:
                names.add(key)
        if names - {'swimlane','text','group','edgeLabel','ellipse','rhombus','rounded'}:
            raise ValueError(f'cell {cid}: named stylesheet unsupported')
        stroke = styles.get('strokeColor','').lower()
        dashed = styles.get('dashed','0')
        shape = styles.get('shape','')
        if shape not in ('','rectangle','swimlane','note','ellipse','rhombus','connector','line','text','group'):
            raise ValueError(f'cell {cid}: unsupported shape {shape!r}; manual readback required')
        if stroke == 'none':
            style = 'none'
        else:
            try:
                visible = all(0 < float(styles.get(k,'1')) < float('inf') for k in ('opacity','strokeOpacity','strokeWidth'))
            except ValueError:
                visible = False
            if (not visible or dashed not in ('0','1') or stroke in ('inherit','swimlane','indicated','transparent')
                    or names.intersection({'text','group','edgeLabel'}) or shape in ('text','group')):
                raise ValueError(f'cell {cid}: ambiguous stroke; normalize style or read back manually')
            style = 'dashed' if dashed == '1' else 'solid'
        result[cid] = ('edge' if flags[1]=='1' else 'vertex', style, c.get('value',''))
    if not result:
        raise ValueError('drawio has no drawable cells')
    return result


def stroke_contract(s, drawio, legend_svg):
    enc = s.get('encoding_plan') or {}
    axis = enc.get('stroke_axis')
    errors = []
    stats = {'stroke_readback':'manual_required' if axis is not None else 'not_requested'}
    if axis is None and drawio is None:
        return errors, stats
    if not isinstance(axis,dict) or axis.get('mode') not in ('semantic','uniform'):
        return ['encoding_plan.stroke_axis requires mode semantic|uniform'], {'stroke_readback':'not_checked'}
    uniform = axis['mode'] == 'uniform'
    unknown = set(axis) - {'mode','no_stroke','style' if uniform else 'dimension'}
    if unknown:
        errors.append(f'stroke_axis: unexpected fields {sorted(unknown)}')
    def text(val):
        return isinstance(val,str) and bool(val.strip())
    styles = ('solid','dashed')
    if uniform and axis.get('style') not in styles:
        errors.append('uniform axis requires a solid|dashed style')
    if not uniform and not text(axis.get('dimension')):
        errors.append('semantic stroke_axis requires one named dimension')
    model = {}
    for field in ('elements','zones','relations'):
        for row in s.get(field,[]):
            cid = row.get('id')
            if not text(cid) or cid in model:
                errors.append(f'invalid or duplicate semantic ID: {cid}')
                continue
            model[cid] = 'edge' if field == 'relations' else 'vertex'
    absent = axis.get('no_stroke',{})
    if not isinstance(absent,dict):
        errors.append('stroke_axis.no_stroke must map individual cell IDs to reasons')
        absent = {}
    expected = {}
    def claim(cid, style):
        if cid in expected:
            errors.append(f'cell {cid}: multiple stroke assignments')
        expected[cid] = style
    for cid,reason in absent.items():
        if not text(cid) or not text(reason) or model.get(cid) == 'edge':
            errors.append(f'cell {cid}: no_stroke requires a vertex and a reason')
        claim(cid,'none')
    lines = enc.get('lines') or []
    if uniform and lines:
        errors.append('uniform strokes are not semantic legend entries; omit lines')
    if not uniform and not lines:
        errors.append('semantic stroke_axis needs at least one used line style')
    entries = {e.get('encoding_id'):e for e in (s.get('legend_plan') or {}).get('entries',[])}
    samples, seen_styles, meanings = {}, set(), set()
    if uniform:
        for cid in model.keys() - absent.keys():
            claim(cid,axis.get('style'))
    for line in lines:
        eid, style, meaning = line.get('id'),line.get('style'),line.get('meaning')
        extra = set(line) - {'id','style','meaning','targets'}
        if extra:
            errors.append(f'line {eid}: unexpected fields {sorted(extra)}; no carrier overrides')
        if style not in styles or style in seen_styles or not text(meaning) or meaning in meanings:
            errors.append(f'line {eid}: {style} and its meaning must be unique across carriers')
        seen_styles.add(style)
        meanings.add(meaning)
        targets = line.get('targets')
        if not isinstance(targets,list) or not targets or not all(text(cid) for cid in targets):
            errors.append(f'line {eid}: targets must be a nonempty list of cell IDs')
            continue
        for cid in targets:
            if cid not in model:
                errors.append(f'cell {cid}: target missing from elements/zones/relations')
            claim(cid,style)
        e = entries.get(eid,{})
        if set(e) - {'encoding_id','label','sample_cell'}:
            errors.append(f'line {eid}: legend entries cannot override the shared encoding')
        if e.get('label') != meaning:
            errors.append(f'line {eid}: legend label must equal the shared meaning')
        sample = e.get('sample_cell')
        if sample is not None:
            if not text(sample) or sample in samples or sample in model:
                errors.append(f'line {eid}: sample_cell must be a distinct auxiliary cell ID')
            else:
                samples[sample] = meaning
                claim(sample,style)
            if legend_svg:
                errors.append(f'line {eid}: choose embedded samples or external legend, not both')
        elif drawio and not legend_svg:
            errors.append(f'line {eid}: missing native sample_cell or --legend-svg')
    for cid in sorted(model.keys() - expected.keys()):
        errors.append(f'cell {cid}: no stroke assignment')
    if not (model.keys() - absent.keys()):
        errors.append('stroke plan has no stroked semantic objects')
    if not drawio:
        return errors, stats
    try:
        cells = drawio_cells(drawio)
    except ValueError as exc:
        return errors + [str(exc)], {'stroke_readback':'unsupported'}
    for cid in sorted(expected.keys() - cells.keys()):
        errors.append(f'cell {cid}: not found in drawio')
    for cid,(kind,style,label) in cells.items():
        if cid not in expected:
            errors.append(f'cell {cid}: unaccounted {kind} ({style})')
            continue
        if (cid in model and kind != model[cid]) or (cid in absent and kind != 'vertex'):
            errors.append(f'cell {cid}: wrong carrier {kind}')
        if style != expected[cid]:
            errors.append(f'cell {cid}: expected {expected[cid]}, got {style}')
        if cid in samples and label != samples[cid]:
            errors.append(f'cell {cid}: legend text differs from {samples[cid]}')
    stats.update(stroke_readback='failed' if errors else 'verified', stroke_cells=len(cells))
    return errors, stats


def validate(s, legend_svg=None, drawio=None):
    unchecked = {'stroke_readback':'not_checked'}
    if not isinstance(s,dict):
        return ['semantics must be an object'], unchecked
    enc, legend = s.get('encoding_plan',{}), s.get('legend_plan',{})
    if not isinstance(enc,dict) or not isinstance(legend,dict):
        return ['encoding_plan and legend_plan must be objects'], unchecked
    for owner, fields in ((s,('zones','elements','relations')), (enc,CHANNELS), (legend,('entries',))):
        for field in fields:
            rows = owner.get(field,[])
            if not isinstance(rows,list) or not all(isinstance(row,dict) for row in rows):
                return [f'{field} must be a list of objects'], unchecked
            for row in rows:
                for key in ('id','encoding_id','style','meaning','palette','label'):
                    if key in row and (owner is not s or key=='id') and not isinstance(row[key],str):
                        return [f'{field}.{key} must be a string'], unchecked
    errors=[]; zones=s.get("zones") or []; elements=s.get("elements") or []; relations=s.get("relations") or []
    complex_arch=(s.get("diagram_class") in ("topology","uml-component","uml-deployment","freeform")
                  and (len(zones)>=2 or len(elements)>=12 or len(relations)>=15))
    bp=s.get("layout_blueprint")
    if complex_arch and not bp: errors.append("complex architecture requires layout_blueprint before edge geometry")
    if bp:
        zone_ids={z.get("id") for z in zones}
        order=bp.get("zone_order") or []
        if len(order)!=len(set(order)): errors.append("layout_blueprint.zone_order has duplicates")
        missing=zone_ids-set(order)
        if missing: errors.append(f"layout_blueprint.zone_order missing zones: {sorted(missing)}")
        if bp.get("planned_before_edges") is not True: errors.append("layout_blueprint.planned_before_edges must be true")
        if bp.get("routing") not in ("orthogonal","straight","engine-default"): errors.append("layout_blueprint.routing invalid")
        if s.get("layout_policy","preserve")=="preserve" and bp.get("source_alignment") not in ("exact","relative"):
            errors.append("preserve requires source_alignment exact|relative")
        if s.get("layout_policy")=="optimize" and bp.get("source_alignment") not in ("authorized-relayout","not-applicable"):
            errors.append("optimize requires source_alignment authorized-relayout|not-applicable")
        for zid in order:
            zl=(bp.get("zone_layouts") or {}).get(zid)
            if not zl or not isinstance(zl.get("slot"),list) or len(zl["slot"])!=2:
                errors.append(f"zone_layouts.{zid}.slot must be [column,row]")
            if zl and (not isinstance(zl.get("columns"),int) or zl["columns"]<1): errors.append(f"zone_layouts.{zid}.columns must be >=1")
    enc=s.get("encoding_plan") or {}; legend=s.get("legend_plan") or {}
    declared=[]
    for channel in CHANNELS:
        items=enc.get(channel) or []
        if not isinstance(items,list): errors.append(f"encoding_plan.{channel} must be list"); continue
        for item in items:
            eid=item.get("id"); declared.append((channel,eid,item))
            if not eid or not item.get("meaning"): errors.append(f"{channel} entry needs id and meaning")
            if not item.get("targets"): errors.append(f"{channel}:{eid} needs targets")
    colors=[x for x in declared if x[0]=="colors"]
    if len(colors)>5: errors.append("semantic color count exceeds 5")
    used=set(); meanings=set()
    for _,eid,item in colors:
        name=item.get("palette")
        if name not in PALETTE: errors.append(f"color {eid}: palette must be one of {sorted(PALETTE)}")
        else:
            if name in used: errors.append(f"palette {name} used for more than one meaning")
            used.add(name)
        meaning=item.get("meaning")
        if meaning in meanings: errors.append(f"duplicate color meaning: {meaning}")
        meanings.add(meaning)
    entries=legend.get("entries") or []
    entry_ids=[e.get("encoding_id") for e in entries]
    declared_ids=[eid for _,eid,_ in declared]
    for eid in declared_ids:
        if entry_ids.count(eid)!=1: errors.append(f"legend must cover {eid} exactly once")
    for eid in entry_ids:
        if eid not in declared_ids: errors.append(f"legend entry {eid} has no encoding_plan declaration")
    if len(entry_ids)!=len(set(entry_ids)): errors.append("legend encoding_id duplicates")
    if declared and legend.get("required") is not True: errors.append("non-default encoding requires legend_plan.required=true")
    if not declared and entries: errors.append("legend entries require declared encodings")
    if legend_svg:
        p=Path(legend_svg)
        if not p.is_file() or p.stat().st_size==0: errors.append("legend_svg missing or empty")
        elif "<svg" not in p.read_text(encoding="utf-8",errors="replace")[:500]: errors.append("legend_svg is not SVG")
    if len(declared_ids) != len(set(declared_ids)):
        errors.append('encoding IDs must be unique across channels')
    stroke_errors, stroke_stats = stroke_contract(s, drawio, legend_svg)
    errors.extend(stroke_errors)
    if drawio and legend_svg and not errors and Path(legend_svg).read_text(encoding='utf-8') != render_svg(s):
        errors.append('external stroke legend differs from the plan-rendered SVG')
    if errors and stroke_stats['stroke_readback'] == 'verified':
        stroke_stats['stroke_readback'] = 'failed'
    return errors, {"complex_architecture":complex_arch,"semantic_colors":len(colors),"legend_entries":len(entries),"legend_required":bool(declared),**stroke_stats}


def render_svg(s):
    legend=s.get("legend_plan") or {}; enc=s.get("encoding_plan") or {}
    defs={item.get("id"):(ch,item) for ch in CHANNELS for item in (enc.get(ch) or [])}
    entries=legend.get("entries") or []
    width=360; row=34; height=58+row*len(entries)
    arch = 'stroke_axis' in enc
    frame = 'none' if arch else '#bdc1c6'
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label={quoteattr(legend.get("title","图例"))}>',
         f'<rect width="{width}" height="{height}" rx="8" fill="#fff" stroke="{frame}"/>',
         f'<text x="18" y="30" font-family="sans-serif" font-size="16" font-weight="600" fill="#202124">{escape(legend.get("title","图例"))}</text>']
    for i,e in enumerate(entries):
        eid=e.get("encoding_id"); ch,item=defs[eid]; y=52+i*row
        color=PALETTE.get(item.get("palette"),"#5f6368")
        if arch and ch=='colors':
            out.append(f'<text x="12" y="{y+5}" font-family="sans-serif" font-size="13" fill="{color}">{item["palette"]}</text>')
        elif ch=="shapes":
            paint = 'fill="#5f6368" stroke="none"' if arch else f'fill="none" stroke="{color}"'
            shape=item.get("shape","rect")
            if shape in ("ellipse","circle"):
                out.append(f'<ellipse cx="32" cy="{y}" rx="17" ry="9" {paint} stroke-width="2"/>')
            elif shape in ("diamond","rhombus"):
                out.append(f'<path d="M15 {y} L32 {y-10} L49 {y} L32 {y+10} Z" {paint} stroke-width="2"/>')
            else:
                out.append(f'<rect x="15" y="{y-10}" width="34" height="20" rx="{6 if shape=="rounded" else 0}" {paint} stroke-width="2"/>')
        else:
            dash=' stroke-dasharray="6 4"' if item.get("style")=="dashed" else (' stroke-dasharray="2 3"' if item.get("style")=="dotted" else "")
            line_width = 1 if arch else item.get('width',3)
            out.append(f'<line x1="12" y1="{y}" x2="52" y2="{y}" stroke="{color}" stroke-width={quoteattr(str(line_width))}{dash}/>' )
        out.append(f'<text x="66" y="{y+5}" font-family="sans-serif" font-size="14" fill="#202124">{escape(e.get("label") or item.get("meaning") or eid)}</text>')
    out.append('</svg>')
    return "\n".join(out)+"\n"


def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--version",action="version",version="check-visual-encoding.py 1.0.0")
    sub=ap.add_subparsers(dest="cmd",required=True)
    for name in ("check","render"):
        p=sub.add_parser(name); p.add_argument("--semantics",required=True); p.add_argument("--output",required=True)
        if name=="check":
            p.add_argument("--legend-svg",default="")
            p.add_argument("--drawio",help="verify a custom architecture stroke_axis against the actual single-page, uncompressed drawio source")
    a=ap.parse_args()
    try:
        s=load(a.semantics); out=new_output(a.output)
        if a.cmd=="render":
            errors,_=validate(s)
            if errors: out.write_text(json.dumps({"ok":False,"errors":errors},ensure_ascii=False,indent=1)); print(json.dumps({"ok":False,"errors":errors},ensure_ascii=False)); sys.exit(1)
            out.write_text(render_svg(s),encoding="utf-8"); print(json.dumps({"ok":True,"output":str(out)})); return
        errors,stats=validate(s,a.legend_svg or None,a.drawio)
        report={"ok":not errors,"errors":errors,**stats}
        out.write_text(json.dumps(report,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
        print(json.dumps(report,ensure_ascii=False)); sys.exit(0 if not errors else 1)
    except (ValueError, OSError) as e:
        print(json.dumps({"ok":False,"error":str(e)},ensure_ascii=False)); sys.exit(2)

if __name__=="__main__": main()
