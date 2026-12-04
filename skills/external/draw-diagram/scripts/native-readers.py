"""Small, coverage-reporting native readers for non-drawio engine sources.

These are deliberately partial parsers: unsupported syntax is reported, never
silently reinterpreted. A partial/empty result is eligible for visual fallback.
"""
import hashlib
import json
from pathlib import Path
import re


def result(title=""):
    return {"title": title, "zones": [], "elements": [], "relations": [], "_coverage": {"native_cells": None, "warnings": [], "status": "complete"}}


def warn(data, message):
    data["_coverage"]["warnings"].append(message)
    data["_coverage"]["status"] = "partial"


def excalidraw(source):
    raw = json.loads(source.read_text(encoding="utf-8"))
    items = [e for e in raw.get("elements", []) if isinstance(e, dict) and not e.get("isDeleted")]
    data = result(source.stem)
    data["_coverage"]["native_cells"] = len(items)
    texts = {e.get("containerId"): e.get("text", "") for e in items if e.get("type") == "text" and e.get("containerId")}
    frames = {e["id"]: e for e in items if e.get("type") == "frame" and e.get("id")}
    group_members = {}
    for e in items:
        for gid in e.get("groupIds") or []:
            group_members.setdefault(gid, []).append(e.get("id"))
    for fid, frame in frames.items():
        data["zones"].append({"id": fid, "label": frame.get("name") or "Frame", "members": [], "box": box(frame)})
    for gid, members in group_members.items():
        data["zones"].append({"id": "group:" + gid, "label": "Group " + gid[:8], "members": members})
    for e in items:
        ident, kind = e.get("id"), e.get("type")
        if not ident or kind in ("text", "frame"):
            if kind == "text" and not e.get("containerId"):
                data["elements"].append({"id": ident, "label": e.get("text", ""), "kind": "text", "box": box(e)})
            continue
        parent = e.get("frameId") or (("group:" + e["groupIds"][0]) if e.get("groupIds") else None)
        if kind in ("arrow", "line"):
            start, end = ((e.get(k) or {}).get("elementId") for k in ("startBinding", "endBinding"))
            if start and end:
                data["relations"].append({"id": ident, "from": start, "to": end, "label": texts.get(ident, ""), "kind": kind, "style": excalidraw_style(e)})
            else:
                data["elements"].append({"id": ident, "label": texts.get(ident, ""), "kind": "unbound-" + kind, "zone": parent, "box": box(e), "style": excalidraw_style(e)})
                warn(data, "unbound connector retained as element: " + ident)
            continue
        data["elements"].append({"id": ident, "label": texts.get(ident, e.get("text", "")), "kind": kind, "zone": parent, "box": box(e), "style": excalidraw_style(e)})
    for zone in data["zones"]:
        if not zone.get("members"):
            zone["members"] = [e["id"] for e in data["elements"] if e.get("zone") == zone["id"]]
    return data


def box(e):
    return {"x": e.get("x", 0), "y": e.get("y", 0), "w": e.get("width", 0), "h": e.get("height", 0)}


def excalidraw_style(e):
    return {k: e[k] for k in ("strokeColor", "backgroundColor", "strokeWidth", "strokeStyle", "roughness", "opacity") if k in e}


def mermaid(source):
    lines = source.read_text(encoding="utf-8").splitlines()
    data = result(source.stem)
    data["_coverage"]["native_cells"] = len([line for line in lines if line.strip() and not line.strip().startswith("%%")])
    nodes, stack = {}, []
    sequence = False
    for lineno, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith("%%") or line.startswith("%%{"):
            continue
        loc = "line:%d" % lineno
        header = re.match(r"(?:flowchart|graph)\s+(TD|TB|LR|RL|BT)", line, re.I)
        if header:
            data["layout_intent"] = header.group(1)
            continue
        if re.match(r"sequenceDiagram\b", line, re.I):
            sequence = True
            continue
        sub = re.match(r"subgraph\s+([\w.-]+)(?:\s*\[(.*?)\])?", line)
        if sub:
            stack.append(sub.group(1))
            data["zones"].append({"id": sub.group(1), "label": sub.group(2) or sub.group(1), "members": [], **({"parent": stack[-2]} if len(stack) > 1 else {})})
            continue
        if line == "end" and stack:
            stack.pop()
            continue
        participant = re.match(r"(?:participant|actor)\s+([\w.-]+)(?:\s+as\s+(.+))?", line)
        if sequence and participant:
            ident = participant.group(1)
            nodes[ident] = {"id": ident, "label": (participant.group(2) or ident).strip(), "kind": "actor", "evidence": loc}
            continue
        message = re.match(r"([\w.-]+)\s*(-+>>?|-+x|-+\))\s*([\w.-]+)\s*:\s*(.*)", line)
        if sequence and message:
            data["relations"].append({"id": "r%d" % lineno, "from": message.group(1), "to": message.group(3), "label": message.group(4), "kind": "message", "evidence": loc})
            continue
        edge = re.match(r"(.+?)\s*(--+>|==+>|-\.+-+>|--+|==+|-\.+-)\s*(?:\|([^|]*)\|)?\s*(.+)", line)
        if edge and not sequence:
            left, label, right = edge.group(1), edge.group(3) or "", edge.group(4)
            a = mermaid_node(left, nodes, stack[-1] if stack else None)
            b = mermaid_node(right, nodes, stack[-1] if stack else None)
            data["relations"].append({"id": "r%d" % lineno, "from": a, "to": b, "label": label, "kind": "relation", "style": {"strokeStyle": "dashed" if ".-" in edge.group(2) else "solid"}, "evidence": loc})
            continue
        if re.match(r"([\w.-]+)\s*[\[\(\{]", line) and not sequence:
            mermaid_node(line, nodes, stack[-1] if stack else None)
            continue
        if line.startswith(("title ", "direction ", "class ", "classDef ", "linkStyle ", "style ", "click ")):
            continue
        warn(data, "unparsed Mermaid line %d: %s" % (lineno, line[:120]))
    data["elements"] = list(nodes.values())
    members = {z["id"]: [] for z in data["zones"]}
    for e in data["elements"]:
        if e.get("zone") in members:
            members[e["zone"]].append(e["id"])
    for zone in data["zones"]:
        zone["members"] = members[zone["id"]]
    return data


def mermaid_node(text, nodes, zone):
    match = re.match(r"\s*([\w.-]+)\s*(.*)", text)
    ident = match.group(1)
    rest = match.group(2).strip()
    label = None
    shape = re.search(r"[\[\(\{]+[\"']?(.*?)[\"']?[\]\)\}]+", rest)
    if shape:
        label = shape.group(1).strip()
    if ident not in nodes:
        nodes[ident] = {"id": ident, "label": label or ident, "kind": "node", **({"zone": zone} if zone else {})}
    elif label:
        nodes[ident]["label"] = label
    return ident


def plantuml(source):
    lines = source.read_text(encoding="utf-8").splitlines()
    data = result(source.stem)
    data["_coverage"]["native_cells"] = len([line for line in lines if line.strip()])
    nodes, stack = {}, []
    for lineno, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith(("'", "@start", "@end", "skinparam", "title ", "legend", "end legend", "!")):
            continue
        opening = re.match(r"(package|frame|node|cloud|rectangle|folder)\s+([^\{]+)\{", line)
        if opening:
            label = opening.group(2).strip().strip('"')
            ident = re.sub(r"\W+", "_", label)
            stack.append(ident)
            data["zones"].append({"id": ident, "label": label, "members": [], **({"parent": stack[-2]} if len(stack) > 1 else {})})
            continue
        if line == "}" and stack:
            stack.pop()
            continue
        edge = re.match(r"\s*\[?([\w .]+?)\]?\s*(-+\.?-*>|<-+\.?-*)\s*\[?([\w .]+?)\]?\s*(?::\s*(.*))?$", line)
        if edge:
            data["relations"].append({"id": "r%d" % lineno, "from": edge.group(1).strip(), "to": edge.group(3).strip(), "label": edge.group(4) or "", "kind": "relation", "evidence": "line:%d" % lineno})
            continue
        declaration = re.match(r"(component|node|database|actor|class|interface|queue|card|artifact)\s+(?:\[([^]]+)\]|([\w.-]+))(?:\s+as\s+(.+))?", line)
        if declaration:
            bracket, plain, alias = declaration.group(2), declaration.group(3), declaration.group(4)
            ident = alias or plain or re.sub(r"\W+", "_", bracket)
            label = bracket or plain or alias
            nodes[ident] = {"id": ident, "label": label.strip(), "kind": declaration.group(1), **({"zone": stack[-1]} if stack else {})}
            continue
        warn(data, "unparsed PlantUML line %d: %s" % (lineno, line[:120]))
    data["elements"] = list(nodes.values())
    for zone in data["zones"]:
        zone["members"] = [e["id"] for e in data["elements"] if e.get("zone") == zone["id"]]
    return data


def echarts(source):
    try:
        option = json.loads(source.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise ValueError("ECharts JS requires rendering before visual fallback; JSON option is parsed natively") from exc
    data = result(source.stem)
    series = option.get("series", [])
    data["_coverage"]["native_cells"] = len(series)
    title = option.get("title", {})
    if isinstance(title, dict) and title.get("text"):
        data["title"] = title["text"]
    for index, row in enumerate(series):
        nodes = row.get("data", row.get("nodes", []))
        if row.get("type") in ("graph", "sankey"):
            for n, item in enumerate(nodes):
                if isinstance(item, str):item = {"name": item}
                ident = "%d:%s" % (index, item.get("id", item.get("name", n)))
                data["elements"].append({"id": ident, "label": item.get("name", ident), "kind": row.get("type"), "style": item.get("itemStyle", {})})
            for n, link in enumerate(row.get("links", row.get("edges", []))):
                source_id = "%d:%s" % (index, link.get("source"))
                target_id = "%d:%s" % (index, link.get("target"))
                data["relations"].append({"id": "%d:link:%d" % (index, n), "from": source_id, "to": target_id, "label": str(link.get("value", "")), "kind": row.get("type")})
        else:
            data["elements"].append({"id": "series:%d" % index, "label": row.get("name", "series %d" % index), "kind": row.get("type", "series"), "style": {"data_count": len(nodes) if isinstance(nodes, list) else None}})
    return data


def d3js(source):
    try:
        raw = json.loads(source.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise ValueError("D3 JavaScript requires rendering before visual fallback; native nodes/links JSON is parsed natively") from exc
    data = result(source.stem)
    nodes, links = raw.get("nodes", []), raw.get("links", [])
    data["_coverage"]["native_cells"] = len(nodes) + len(links)
    for n, item in enumerate(nodes):
        ident = str(item.get("id", n))
        data["elements"].append({"id": ident, "label": str(item.get("label", item.get("name", ident))), "kind": item.get("kind", "node"), **({"box": {"x": item["x"], "y": item["y"], "w": item.get("w", 0), "h": item.get("h", 0)}} if "x" in item and "y" in item else {})})
    for n, item in enumerate(links):
        data["relations"].append({"id": "link:%d" % n, "from": str(item.get("source")), "to": str(item.get("target")), "label": str(item.get("label", "")), "kind": item.get("kind", "link")})
    return data


def read(engine, source):
    return {"excalidraw": excalidraw, "mermaid": mermaid, "plantuml": plantuml, "echarts": echarts, "d3js": d3js}[engine](Path(source))
