#!/usr/bin/env python3
"""extract-ldm.py — project an EXISTING engine artifact back onto the front-door LDM.

Why: the front door (SKILL.md Step 1) builds an LDM from context, then one engine renders it.
There was no path from "an artifact I already have" to "the LDM another engine needs".
Every engine layer already ships a `native-readback.py` with the SAME CLI
(`--source <artifact> --semantics <json> [--svg] --output <report>`) and the same canonical
report shape, and its `actual` block is extracted from the artifact alone (never copied from
`--semantics`). This script reuses that: it feeds a minimal empty semantics so `semantic`
comes back `fail` on purpose, then projects `actual` onto the LDM schema of
`references/semantic-model.md`. It adds nothing the readback did not extract.

Supported sources (the six engine layers): drawio (.drawio) · mermaid (.mmd) · plantuml (.puml)
· excalidraw (.excalidraw) · echarts (option json / .js) · d3js (native json).
Geometry: only engines whose native format carries coordinates (drawio, excalidraw, d3js) can
yield boxes; for the others the LDM is semantic-only and the conversion must run with
`layout_policy: optimize` (the target engine lays it out). The script records this in
`geometry_available` and never invents coordinates.

Usage
  extract-ldm.py --source FILE --engine <drawio|mermaid|plantuml|excalidraw|echarts|d3js> \
                 --output NEW-ldm.json [--title T] [--readback-report NEW-rb.json]

Exit  0 ok · 1 readback could not extract (actual absent / zero elements) · 2 usage or I/O · 3 unsupported engine
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

SKILL_HOME = Path(__file__).resolve().parent.parent
ENGINES = ("drawio", "mermaid", "plantuml", "excalidraw", "echarts", "d3js")
GEOMETRY_ENGINES = {"drawio", "excalidraw", "d3js"}
EMPTY_SEMANTICS = {"title": "", "canvas": {"w": 800, "h": 600}, "zones": [], "elements": [], "relations": []}


def fail(msg, code):
    print(json.dumps({"ok": False, "error": msg, "exit": code}, ensure_ascii=False))
    sys.exit(code)


def readback_path(engine):
    p = SKILL_HOME / "references" / "types" / engine / "scripts" / "native-readback.py"
    if not p.is_file():
        fail(f"engine layer has no native-readback.py: {engine} ({p})", 3)
    return p


def plain_label(s):
    s = s or ""
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("\u200b", "").replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    s = s.strip()
    # an unparsed Mermaid shape body arrives verbatim, e.g. '["结束"]' or '("过程")' — keep the inner text only
    m = re.fullmatch(r'[\[\(\{][\[\(\{]?"([^"]*)"[\]\)\}]?[\]\)\}]', s) or re.fullmatch(r'[\[\(\{]"?([^\]\)\}"]*)"[\]\)\}]', s)
    if m:
        s = m.group(1).strip()
    return s


def run_readback(engine, source, sem_file, report_file):
    cmd = [sys.executable, str(readback_path(engine)), "--source", str(source), "--semantics", str(sem_file), "--output", str(report_file)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    # exit 0/1 = pass / semantic differences vs the empty semantics (expected);
    # exit 3 = partial (e.g. no --svg so geometry is not_evaluated) — still a report.
    # Only exit 2 (usage/IO) and "no report file" are failures for extraction purposes.
    if r.returncode not in (0, 1, 3) or not Path(report_file).is_file():
        fail(f"native-readback did not produce a report (exit {r.returncode}): {r.stdout[-300:]} {r.stderr[-300:]}", 1)
    return json.loads(Path(report_file).read_text(encoding="utf-8"))


def actual_records(rb):
    """Return (classified, flat): `classified` when the readback already grouped actual into
    elements/zones/relations (mermaid-style), else `flat` = list of per-cell records (drawio-style)."""
    a = rb.get("actual")
    if isinstance(a, dict) and isinstance(a.get("elements"), list) and isinstance(a.get("relations"), list):
        return a, None
    if isinstance(a, list):
        return None, a
    if isinstance(a, dict):
        for k in ("cells", "records", "elements"):
            if isinstance(a.get(k), (list, dict)):
                v = a[k]
                return None, (list(v.values()) if isinstance(v, dict) else v)
    rec = rb.get("records")
    if isinstance(rec, dict) and isinstance(rec.get("cells"), dict):
        return None, list(rec["cells"].values())
    if isinstance(rec, list):
        return None, rec
    return None, []


def project_classified(a):
    zones = []
    for z in a.get("zones") or []:
        zones.append({"id": z.get("id"), "label": plain_label(z.get("label")) or z.get("id"), "members": [],
                      "layout": "free", **({"parent": z["parent"]} if z.get("parent") else {})})
    zmap = {z["id"]: z for z in zones}
    elements = []
    for e in a.get("elements") or []:
        el = {"id": e.get("id"), "label": plain_label(e.get("label")) or e.get("id"), "kind": "node"}
        z = e.get("zone")
        if z and z in zmap:
            el["zone"] = z
            zmap[z]["members"].append(e.get("id"))
        elements.append(el)
    relations = []
    for i, r in enumerate(a.get("relations") or []):
        rel = {"id": r.get("id") or f"r{i}", "from": r.get("from"), "to": r.get("to"), "kind": "depends"}
        lab = plain_label(r.get("label"))
        if lab:
            rel["label"] = lab
        relations.append(rel)
    return zones, elements, relations


def project(engine, recs, title):
    zones, elements, relations = {}, {}, []
    for r in recs:
        kind = r.get("kind")
        rid = r.get("id")
        if not rid:
            continue
        if kind in ("zone", "cluster", "subgraph", "container", "swimlane"):
            zones[rid] = {"id": rid, "label": plain_label(r.get("label")) or rid, "members": [], "layout": "free"}
    for r in recs:
        kind = r.get("kind")
        rid = r.get("id")
        if kind == "edge" or r.get("source") and r.get("target"):
            relations.append({"id": rid, "from": r["source"], "to": r["target"], "kind": "depends",
                              "label": plain_label(r.get("label")) or None})
            continue
        if kind in zones or rid in zones:
            continue
        if kind in ("element", "node", "vertex") or (r.get("box") and not r.get("source")):
            el = {"id": rid, "label": plain_label(r.get("label")) or rid, "kind": "node"}
            parent = r.get("parent")
            if parent and parent in zones:
                el["zone"] = parent
                zones[parent]["members"].append(rid)
            elif parent and parent not in ("0", "1", None):
                el["zone"] = parent  # parent is another element (nesting) — kept as reference, not expanded
            if engine in GEOMETRY_ENGINES:
                box = r.get("box") or r.get("box_relative")
                if box and len(box) == 4:
                    x1, y1, x2, y2 = box
                    el["box"] = {"x": x1, "y": y1, "w": x2 - x1, "h": y2 - y1}
            elements[rid] = el
    # dangling edges (endpoints not among elements) are kept but flagged
    dangling = [e["id"] for e in relations if e["from"] not in elements or e["to"] not in elements]
    return {
        "diagram_class": "freeform",
        "title": title,
        "source": {"engine": engine, "extracted_by": "native-readback.actual", "dangling_relations": dangling},
        "elements": list(elements.values()),
        "relations": relations,
        "zones": [z for z in zones.values() if z["members"]],
        "layout_intent": "free",
        "layout_policy": "preserve" if engine in GEOMETRY_ENGINES else "optimize",
        "geometry_available": engine in GEOMETRY_ENGINES,
        "fidelity_intent": "reproduction",
        "style_intent": "monochrome",
        "weight_plan": {"tiers": [{"t": "T2", "targets": "element-borders"}, {"t": "T3", "targets": "flows"}], "key_paths": []},
        "interactivity_intent": {"level": "none", "forms": []},
        "editability_intent": "none",
        "provenance_note": "labels/relations/parents come from the artifact readback only; colors, stroke widths, "
                           "custom styles and edge-label geometry were NOT extracted and must be re-decided "
                           "or dropped per the conversion matrix (references/format-conversion.md)",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", action="version", version="extract-ldm.py 1.0.0")
    ap.add_argument("--source", required=True)
    ap.add_argument("--engine", required=True, choices=ENGINES)
    ap.add_argument("--output", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--readback-report", default="")
    args = ap.parse_args()

    src = Path(args.source)
    if not src.is_file():
        fail(f"source not found: {src}", 2)
    out = Path(args.output)
    if out.exists() or out.is_symlink():
        fail(f"refusing to overwrite existing --output: {out}", 2)
    work = out.parent
    work.mkdir(parents=True, exist_ok=True)
    # scratch files carry a run stamp: engine readbacks refuse to overwrite, and a failed
    # earlier run may have left its report behind
    import time
    stamp = time.strftime("%Y%m%d-%H%M%S")
    sem_file = work / f".{out.stem}.{stamp}.empty-semantics.json"
    rb_file = Path(args.readback_report) if args.readback_report else work / f".{out.stem}.{stamp}.readback.json"
    sem_file.write_text(json.dumps(EMPTY_SEMANTICS), encoding="utf-8")

    rb = run_readback(args.engine, src, sem_file, rb_file)
    classified, flat = actual_records(rb)
    if classified:
        zones, elements, relations = project_classified(classified)
        elements = {e["id"]: e for e in elements}
        ldm = {"diagram_class": "freeform", "title": args.title or src.stem,
               "source": {"engine": args.engine, "extracted_by": "native-readback.actual(classified)"},
               "elements": list(elements.values()), "relations": relations, "zones": [z for z in zones if z["members"]],
               "layout_intent": classified.get("direction") or "free"}
    elif flat:
        ldm = project(args.engine, flat, args.title or src.stem)
        elements = {e["id"]: e for e in ldm["elements"]}
    else:
        fail(f"readback produced no `actual` records for {args.engine}: {json.dumps(rb.get('unsupported') or rb.get('not_evaluated'))[:300]}", 1)
    if not ldm["elements"] and not ldm["relations"]:
        fail("readback `actual` had records but none projected to elements/relations", 1)
    ldm["source"]["dangling_relations"] = [e["id"] for e in ldm["relations"] if e["from"] not in elements or e["to"] not in elements]
    ldm["source"]["unsupported"] = (rb.get("unsupported") or [])[:20]
    ldm["source"]["readback_report"] = str(rb_file)
    ldm["source"]["readback_overall"] = rb.get("overall")
    for k, v in (("layout_policy", "preserve" if args.engine in GEOMETRY_ENGINES else "optimize"),
                 ("geometry_available", args.engine in GEOMETRY_ENGINES), ("fidelity_intent", "reproduction"),
                 ("style_intent", "monochrome"),
                 ("weight_plan", {"tiers": [{"t": "T2", "targets": "element-borders"}, {"t": "T3", "targets": "flows"}], "key_paths": []}),
                 ("interactivity_intent", {"level": "none", "forms": []}), ("editability_intent", "none"),
                 ("provenance_note", "labels/relations/parents come from the artifact readback only; colors, stroke widths, "
                                     "custom styles and edge-label geometry were NOT extracted and must be re-decided "
                                     "or dropped per the conversion matrix (references/format-conversion.md)")):
        ldm.setdefault(k, v)
    out.write_text(json.dumps(ldm, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not args.readback_report and sem_file.exists():
        sem_file.unlink()  # scratch file created by this run
    print(json.dumps({"ok": True, "engine": args.engine, "elements": len(ldm["elements"]), "relations": len(ldm["relations"]),
                      "zones": len(ldm["zones"]), "dangling": len(ldm["source"]["dangling_relations"]),
                      "geometry_available": ldm["geometry_available"], "layout_policy": ldm["layout_policy"],
                      "output": str(out)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
