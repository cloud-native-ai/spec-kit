#!/usr/bin/env python3
"""check-visual-encoding.py — validate layout planning and render a cross-engine legend.

The front door owns the semantic plan; engines may embed the legend natively or place the
rendered legend.svg beside the diagram inside the same <figure>. This script never edits the
native diagram and never invents meanings: every entry must be declared in encoding_plan.

Commands
  check  --semantics FILE [--legend-svg FILE] --output NEW-report.json
  render --semantics FILE --output NEW-legend.svg

Exit 0 pass/written · 1 validation errors (report still written) · 2 usage or I/O.
"""
import argparse, json, sys
from pathlib import Path
from xml.sax.saxutils import escape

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


def validate(s, legend_svg=None):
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
    return errors, {"complex_architecture":complex_arch,"semantic_colors":len(colors),"legend_entries":len(entries),"legend_required":bool(declared)}


def render_svg(s):
    legend=s.get("legend_plan") or {}; enc=s.get("encoding_plan") or {}
    defs={item.get("id"):(ch,item) for ch in CHANNELS for item in (enc.get(ch) or [])}
    entries=legend.get("entries") or []
    width=360; row=34; height=58+row*len(entries)
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(legend.get("title","图例"))}">',
         f'<rect width="{width}" height="{height}" rx="8" fill="#fff" stroke="#bdc1c6"/>',
         f'<text x="18" y="30" font-family="sans-serif" font-size="16" font-weight="600" fill="#202124">{escape(legend.get("title","图例"))}</text>']
    for i,e in enumerate(entries):
        eid=e.get("encoding_id"); ch,item=defs[eid]; y=52+i*row
        color=PALETTE.get(item.get("palette"),"#5f6368")
        if ch=="shapes":
            shape=item.get("shape","rect")
            if shape in ("ellipse","circle"):
                out.append(f'<ellipse cx="32" cy="{y}" rx="17" ry="9" fill="none" stroke="{color}" stroke-width="2"/>')
            elif shape in ("diamond","rhombus"):
                out.append(f'<path d="M15 {y} L32 {y-10} L49 {y} L32 {y+10} Z" fill="none" stroke="{color}" stroke-width="2"/>')
            else:
                out.append(f'<rect x="15" y="{y-10}" width="34" height="20" rx="{6 if shape=="rounded" else 0}" fill="none" stroke="{color}" stroke-width="2"/>')
        else:
            dash=' stroke-dasharray="6 4"' if item.get("style")=="dashed" else (' stroke-dasharray="2 3"' if item.get("style")=="dotted" else "")
            out.append(f'<line x1="12" y1="{y}" x2="52" y2="{y}" stroke="{color}" stroke-width="{item.get("width",3)}"{dash}/>' )
        out.append(f'<text x="66" y="{y+5}" font-family="sans-serif" font-size="14" fill="#202124">{escape(e.get("label") or item.get("meaning") or eid)}</text>')
    out.append('</svg>')
    return "\n".join(out)+"\n"


def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--version",action="version",version="check-visual-encoding.py 1.0.0")
    sub=ap.add_subparsers(dest="cmd",required=True)
    for name in ("check","render"):
        p=sub.add_parser(name); p.add_argument("--semantics",required=True); p.add_argument("--output",required=True)
        if name=="check": p.add_argument("--legend-svg",default="")
    a=ap.parse_args()
    try:
        s=load(a.semantics); out=new_output(a.output)
        if a.cmd=="render":
            errors,_=validate(s)
            if errors: out.write_text(json.dumps({"ok":False,"errors":errors},ensure_ascii=False,indent=1)); print(json.dumps({"ok":False,"errors":errors},ensure_ascii=False)); sys.exit(1)
            out.write_text(render_svg(s),encoding="utf-8"); print(json.dumps({"ok":True,"output":str(out)})); return
        errors,stats=validate(s,a.legend_svg or None)
        report={"ok":not errors,"errors":errors,**stats}
        out.write_text(json.dumps(report,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
        print(json.dumps(report,ensure_ascii=False)); sys.exit(0 if not errors else 1)
    except ValueError as e:
        print(json.dumps({"ok":False,"error":str(e)},ensure_ascii=False)); sys.exit(2)

if __name__=="__main__": main()
