#!/usr/bin/env python3
"""Read an existing diagram into the front-door Diagram Reading Model.

Native formats are parsed first. Raster/PDF/SVG inputs, or a failed native read,
produce a visual-request contract; the agent must obtain --visual-candidate from
an actual multimodal model. This script never invents visual observations.
"""
import argparse
import hashlib
import html
import importlib.util
import json
import math
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role

ENGINES = ("drawio", "mermaid", "plantuml", "excalidraw", "echarts", "d3js")
VISUAL_FORMATS = {"png", "jpg", "jpeg", "webp", "gif", "bmp", "pdf", "svg"}
SKILL_HOME = Path(__file__).resolve().parent.parent


class ReadError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ReadError(message)


def evidence(source, locator):
    return {"source": source, "locator": locator}


def blank_reading(source, mode):
    return {
        "schema_version": "1.0",
        "source": {"path": str(source), "format": detect_format(source), "sha256": hashlib.sha256(source.read_bytes()).hexdigest(), "reading_mode": mode},
        "title": source.stem,
        "canvas": None,
        "groups": [],
        "elements": [],
        "relations": [],
        "visual_encodings": [],
        "ambiguities": [],
        "coverage": {"status": "complete", "native_cells": None, "extracted_cells": 0, "warnings": []},
    }


def detect_format(path):
    suffix = path.suffix.lower().lstrip(".")
    if suffix in ("mmd", "mermaid"):
        return "mermaid"
    if suffix in ("puml", "plantuml"):
        return "plantuml"
    if suffix in VISUAL_FORMATS:
        return suffix
    data = path.read_bytes()
    text = data[:200000].decode("utf-8", "replace")
    if "<mxGraphModel" in text or "<mxfile" in text:
        return "drawio"
    try:
        value = json.loads(text)
        if isinstance(value, dict) and isinstance(value.get("elements"), list) and "appState" in value:
            return "excalidraw"
        if isinstance(value, dict) and isinstance(value.get("series"), list):
            return "echarts"
        if isinstance(value, dict) and isinstance(value.get("nodes"), list) and isinstance(value.get("links"), list):
            return "d3js"
    except ValueError:
        pass
    if suffix == "js":
        return "echarts" if re.search(r"\bseries\s*:", text) else "d3js"
    if suffix in ("json", "excalidraw", "drawio", "xml"):
        return suffix if suffix != "xml" else "drawio"
    raise ReadError("unknown diagram format; supply --engine for a supported native source or use an image/PDF/SVG")


def plain_label(value):
    value = html.unescape(value or "")
    value = re.sub(r"<br\s*/?>|</div\s*>|</p\s*>", "\n", value, flags=re.I)
    value = re.sub(r"<[^>]+>", "", value)
    return re.sub(r"[ \t]+", " ", value).strip()


def style_dict(raw):
    result = {"tokens": []}
    for part in (raw or "").split(";"):
        if not part:
            continue
        if "=" in part:
            key, value = part.split("=", 1)
            result[key] = value
        else:
            result["tokens"].append(part)
    if not result["tokens"]:
        result.pop("tokens")
    return result


def number(value, default=0.0):
    try:
        result = float(value if value is not None else default)
        require(math.isfinite(result), "nonfinite geometry")
        return result
    except (TypeError, ValueError) as exc:
        raise ReadError("invalid numeric geometry") from exc


def read_drawio(source):
    text = source.read_text(encoding="utf-8")
    require(not re.search(r"<!DOCTYPE|<!ENTITY", text, re.I), "DTD/entity is unsupported")
    root = ET.fromstring(text)
    cells = list(root.iter("mxCell"))
    require(cells, "no mxCell records")
    by_id = {c.get("id"): c for c in cells if c.get("id")}
    require(len(by_id) == len([c for c in cells if c.get("id")]), "duplicate mxCell id")
    structural = {cells[0].get("id")}
    if len(cells) > 1 and cells[1].get("vertex") is None and cells[1].get("edge") is None:
        structural.add(cells[1].get("id"))
    reading = blank_reading(source, "native")
    reading["source"]["format"] = "drawio"
    model = next(root.iter("mxGraphModel"), None)
    if model is not None:
        reading["title"] = model.get("name") or source.stem
        if model.get("pageWidth") and model.get("pageHeight"):
            reading["canvas"] = {"w": number(model.get("pageWidth")), "h": number(model.get("pageHeight"))}
    def local_geometry(cid):
        cell = by_id[cid]
        geometry = cell.find("mxGeometry")
        if geometry is None:
            return None
        if geometry.get("width") is None or geometry.get("height") is None:
            return None
        return {"x": number(geometry.get("x")), "y": number(geometry.get("y")), "w": number(geometry.get("width")), "h": number(geometry.get("height"))}
    def absolute_box(cid):
        box = local_geometry(cid)
        if box is None:
            return None
        result = dict(box)
        seen = {cid}
        parent = by_id[cid].get("parent")
        while parent in by_id:
            require(parent not in seen, "cyclic geometry parent")
            seen.add(parent)
            geometry = by_id[parent].find("mxGeometry")
            if geometry is not None:
                result["x"] += number(geometry.get("x"))
                result["y"] += number(geometry.get("y"))
            parent = by_id[parent].get("parent")
        return result
    parent_vertices = {c.get('parent') for c in cells if c.get('vertex') == '1' and
                       (c.find('mxGeometry') is None or c.find('mxGeometry').get('relative') != '1')}
    for cid, cell in by_id.items():
        if cid in structural:
            continue
        common = {"id": cid, "label": plain_label(cell.get("value")), "parent": cell.get("parent"), "evidence": evidence("native", "mxCell[@id='%s']" % cid), "confidence": 1.0}
        if cell.get("edge") == "1":
            geometry = cell.find("mxGeometry")
            via = []
            if geometry is not None:
                parent_box = absolute_box(cell.get("parent")) if cell.get("parent") in by_id else None
                offset = (parent_box["x"], parent_box["y"]) if parent_box else (0, 0)
                array = geometry.find("Array[@as='points']")
                if array is not None:
                    via = [{"x": number(p.get("x")) + offset[0], "y": number(p.get("y")) + offset[1]} for p in array.findall("mxPoint")]
            reading["relations"].append({**common, "from": cell.get("source"), "to": cell.get("target"), "kind": "relation", "style": style_dict(cell.get("style")), "via": via})
            continue
        if cell.get("vertex") != "1":
            reading["coverage"]["warnings"].append("nonstandard cell retained as ambiguity: " + cid)
            reading["ambiguities"].append({"kind": "unsupported_cell", "affected_ids": [cid], "message": "mxCell is neither vertex nor edge"})
            continue
        style = style_dict(cell.get("style"))
        box = absolute_box(cid)
        record = {**common, "kind": "node", "bounds": box, "style": style}
        role = architecture_role(cell.get('style'))
        tokens = style.get('tokens', [])
        if role is not None:
            record['kind'] = 'group' if role == 'container' else role
        elif 'group' in tokens:
            record['kind'] = 'group'
        elif 'swimlane' in tokens or style.get('shape') == 'swimlane' or style.get('container') == '1':
            record['kind'] = 'zone'
        elif cid in parent_vertices:
            record['kind'] = 'group'
        if record['kind'] in ('group', 'zone'):
            reading["groups"].append(record)
        else:
            if role is None and box is not None and box["w"] == 0 and box["h"] == 0:
                record["kind"] = "marker"
            reading["elements"].append(record)
    reading["coverage"]["native_cells"] = len(by_id) - len(structural)
    reading["coverage"]["extracted_cells"] = sum(len(reading[k]) for k in ("groups", "elements", "relations"))
    if reading["coverage"]["warnings"]:
        reading["coverage"]["status"] = "partial"
    return reading


def load_native_readers():
    path = SKILL_HOME / "scripts" / "native-readers.py"
    spec = importlib.util.spec_from_file_location("draw_diagram_native_readers", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_engine(source, engine):
    require(engine != "drawio", "drawio uses its generic reader")
    ldm = load_native_readers().read(engine, source)
    reading = blank_reading(source, "native")
    reading["source"]["format"] = engine
    for zone in ldm.get("zones", []):
        reading["groups"].append({"id": zone["id"], "label": zone.get("label", ""), "kind": "zone", "parent": zone.get("parent"), "bounds": zone.get("box"), "style": zone.get("style", {}), "members": zone.get("members", []), "evidence": evidence("native", zone.get("evidence", "native-parser.zones")), "confidence": 1.0})
    for item in ldm.get("elements", []):
        reading["elements"].append({"id": item["id"], "label": item.get("label", ""), "kind": item.get("kind", "node"), "parent": item.get("zone"), "bounds": item.get("box"), "style": item.get("style", {}), "evidence": evidence("native", item.get("evidence", "native-parser.elements")), "confidence": 1.0})
    for index, item in enumerate(ldm.get("relations", [])):
        reading["relations"].append({"id": item.get("id") or "r%d" % index, "label": item.get("label") or "", "from": item.get("from"), "to": item.get("to"), "kind": item.get("kind", "relation"), "style": item.get("style", {}), "via": item.get("via", []), "evidence": evidence("native", item.get("evidence", "native-parser.relations")), "confidence": 1.0})
    reading["coverage"].update(ldm.get("_coverage", {}))
    reading["coverage"]["extracted_cells"] = sum(len(reading[k]) for k in ("groups", "elements", "relations"))
    return reading


def visual_request(source, output, reason):
    reading = blank_reading(source, "visual")
    request = {
        "schema_version": "1.0",
        "source": reading["source"],
        "reason": reason,
        "instruction": "Read the actual image. Return JSON only. Extract every visible group, element, directed relation and visual encoding. Never infer hidden semantics. Use stable IDs; give every item evidence{source:'visual',locator} and confidence 0..0.99. Put uncertain labels, endpoints, grouping and meanings in ambiguities. Set coverage.visual_full_scene=true only after inspecting the whole image.",
        "response_contract": {"title": "string", "canvas": "{w,h}|null", "groups": "array", "elements": "array", "relations": "array", "visual_encodings": "array", "ambiguities": "array", "coverage": "{visual_full_scene:boolean}"},
    }
    path = output.with_name(output.stem + ".visual-request.json")
    require(not path.exists(), "refusing to overwrite visual request: " + str(path))
    path.write_text(json.dumps(request, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def visual_reading(source, candidate):
    require(isinstance(candidate, dict), "visual candidate must be an object")
    reading = blank_reading(source, "visual")
    for key in ("title", "canvas", "groups", "elements", "relations", "visual_encodings", "ambiguities"):
        if key in candidate:
            reading[key] = candidate[key]
    reading["coverage"]["visual_full_scene"] = bool(candidate.get("coverage", {}).get("visual_full_scene", False))
    reading["coverage"]["status"] = "complete" if reading["coverage"]["visual_full_scene"] and not reading["ambiguities"] else "partial"
    reading["coverage"]["extracted_cells"] = sum(len(reading[k]) for k in ("groups", "elements", "relations"))
    return reading


def validate_reading(reading, require_complete=False):
    errors = []
    require(isinstance(reading, dict), "reading must be an object")
    for key in ("schema_version", "source", "groups", "elements", "relations", "visual_encodings", "ambiguities", "coverage"):
        if key not in reading:
            errors.append("missing field: " + key)
    if errors:
        return errors
    if reading["schema_version"] != "1.0":
        errors.append("unsupported schema_version")
    source = reading["source"]
    if source.get("reading_mode") not in ("native", "visual"):
        errors.append("invalid reading_mode")
    source_path = Path(source.get("path", ""))
    if source_path.is_file() and hashlib.sha256(source_path.read_bytes()).hexdigest() != source.get("sha256"):
        errors.append("source sha256 mismatch")
    ids = {}
    for collection in ("groups", "elements", "relations"):
        if not isinstance(reading[collection], list):
            errors.append(collection + " must be an array")
            continue
        for index, item in enumerate(reading[collection]):
            if not isinstance(item, dict):
                errors.append("%s[%d] must be an object" % (collection, index))
                continue
            ident = item.get("id")
            if not isinstance(ident, str) or not ident.strip():
                errors.append("%s[%d] missing stable id" % (collection, index))
            elif ident in ids:
                errors.append("duplicate id: " + ident)
            else:
                ids[ident] = collection
            ev = item.get("evidence", {})
            if ev.get("source") != source.get("reading_mode") or not ev.get("locator"):
                errors.append("missing/mismatched evidence: " + str(ident))
            confidence = item.get("confidence")
            if not isinstance(confidence, (int, float)) or isinstance(confidence, bool) or not 0 <= confidence <= 1:
                errors.append("invalid confidence: " + str(ident))
            elif source.get("reading_mode") == "native" and confidence != 1.0:
                errors.append("native fact confidence must be 1.0: " + ident)
            elif source.get("reading_mode") == "visual" and confidence >= 1.0:
                errors.append("visual observation cannot claim certainty: " + ident)
            box = item.get("bounds")
            if box is not None:
                if not isinstance(box, dict) or not all(isinstance(box.get(k), (int, float)) and not isinstance(box.get(k), bool) and math.isfinite(box[k]) for k in ("x", "y", "w", "h")):
                    errors.append("invalid bounds: " + str(ident))
                elif box["w"] < 0 or box["h"] < 0:
                    errors.append("negative bounds: " + str(ident))
    for relation in reading["relations"]:
        for role in ("from", "to"):
            endpoint = relation.get(role)
            if endpoint not in ids or ids.get(endpoint) == "relations":
                errors.append("unresolved relation endpoint: %s.%s=%s" % (relation.get("id"), role, endpoint))
    for item in reading["visual_encodings"]:
        if not isinstance(item, dict) or not item.get("channel") or not item.get("value"):
            errors.append("visual encoding requires channel and value")
        elif "meaning" in item and item["meaning"] and not item.get("evidence"):
            errors.append("encoding meaning requires evidence")
    if require_complete and reading["coverage"].get("status") != "complete":
        errors.append("reading is partial")
    if reading["ambiguities"] and reading["coverage"].get("status") == "complete":
        errors.append("ambiguous reading cannot be complete")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    read = sub.add_parser("read")
    read.add_argument("--source", type=Path, required=True)
    read.add_argument("--engine", choices=ENGINES)
    read.add_argument("--output", type=Path, required=True)
    read.add_argument("--visual-candidate", type=Path)
    read.add_argument("--allow-partial-native", action="store_true")
    read.add_argument("--require-complete", action="store_true")
    check = sub.add_parser("validate")
    check.add_argument("--reading", type=Path, required=True)
    check.add_argument("--require-complete", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.command == "validate":
            reading = json.loads(args.reading.read_text(encoding="utf-8"))
            errors = validate_reading(reading, args.require_complete)
            print(json.dumps({"ok": not errors, "errors": errors}, ensure_ascii=False))
            return 1 if errors else 0
        source, output = args.source, args.output
        require(source.is_file(), "source not found: " + str(source))
        require(output.parent.is_dir(), "output parent does not exist")
        require(not output.exists() and not output.is_symlink(), "refusing to overwrite output")
        engine = args.engine or detect_format(source)
        native_failure = None
        if engine in ENGINES:
            try:
                reading = read_drawio(source) if engine == "drawio" else read_engine(source, engine)
                if not reading["elements"] and not reading["relations"]:
                    raise ReadError("native parser extracted no elements or relations")
                if reading["coverage"]["status"] == "partial" and not args.allow_partial_native:
                    raise ReadError("native read partial: " + " | ".join(reading["coverage"].get("warnings", [])))
            except (ReadError, ET.ParseError, UnicodeError, ValueError) as exc:
                native_failure = str(exc)
                reading = None
        else:
            reading = None
        if reading is None:
            if args.visual_candidate is None:
                request = visual_request(source, output, native_failure or "visual input format")
                print(json.dumps({"ok": False, "status": "visual_input_required", "visual_request": str(request), "reason": native_failure}, ensure_ascii=False))
                return 4
            candidate = json.loads(args.visual_candidate.read_text(encoding="utf-8"))
            reading = visual_reading(source, candidate)
            if native_failure:
                reading["coverage"]["warnings"].append("native fallback reason: " + native_failure)
        errors = validate_reading(reading, args.require_complete)
        require(not errors, "; ".join(errors))
        output.write_text(json.dumps(reading, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"ok": True, "mode": reading["source"]["reading_mode"], "groups": len(reading["groups"]), "elements": len(reading["elements"]), "relations": len(reading["relations"]), "ambiguities": len(reading["ambiguities"]), "coverage": reading["coverage"]["status"], "output": str(output)}, ensure_ascii=False))
        return 0
    except (ReadError, OSError, ValueError, ET.ParseError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    sys.exit(main())
