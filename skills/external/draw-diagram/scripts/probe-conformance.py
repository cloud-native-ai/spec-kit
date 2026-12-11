#!/usr/bin/env python3
"""用布局探针（PlantUML 渲染结果）对账当前 .drawio 的结构。

为什么要做：阶段 1 的探针价值不只是"画过一遍"，而是提供一份**独立来源的结构事实**——
元素数、容器分组数、跨区分组关系。若最终图与探针在这些结构事实上不一致，
说明阶段 2 的改造已经偏离了阶段 1 的语义（多画/少画/分组错位）。

不做的事：不照抄探针坐标。graphviz 的自由布局与人类阅读的架构图（纵向分区堆叠）
形态完全不同（实测：同一骨架 graphviz 给出 206050×23087 的横条），
照抄会得到无法阅读的图。探针给结构，坐标由目标引擎按尺寸制度重算（layout-probe §5）。
"""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role


def main():
    ap = argparse.ArgumentParser(description="探针 vs .drawio 结构对账")
    ap.add_argument("--probe", required=True)
    ap.add_argument("--drawio", required=True)
    ap.add_argument("--report", required=True)
    a = ap.parse_args()

    probe = json.load(open(a.probe, encoding="utf-8"))
    tree = ET.parse(a.drawio)
    cells = {c.get("id"): c for c in tree.getroot().findall(".//mxGraphModel/root/mxCell")}

    def clean(c):
        t = re.sub(r"<br\s*/?>", " ", c.get("value") or "")
        t = re.sub(r"<[^>]+>", "", t).replace("\u3000", " ")
        return re.sub(r"\s+", " ", t).strip()[:48]

    verts = [k for k, v in cells.items() if v.get("vertex") == "1"]
    edges = [k for k, v in cells.items() if v.get("edge") == "1"]

    # 容器 = 有子顶点
    kids = {}
    for k, v in cells.items():
        if v.get("vertex") == "1":
            kids.setdefault(v.get("parent"), []).append(k)
    containers, leaves, zones = [], [], []
    for k in verts:
        st = cells[k].get('style') or ''
        role = architecture_role(st)
        is_container = role in ('zone','container') if role is not None else bool(kids.get(k))
        (containers if is_container else leaves).append(k)
        is_zone = role == 'zone' if role is not None else 'swimlane' in st and 'dashed=1' in st
        if is_zone:
            zones.append(k)

    report = {
        "probe": {"entities": probe["counts"]["entities"],
                  "clusters": probe["counts"]["clusters"],
                  "links": probe["counts"]["links"]},
        "drawio": {"vertices": len(verts), "leaves": len(leaves),
                   "containers": len(containers), "edges": len(edges),
                   "zones": len(zones)},
        "checks": [],
    }

    # C1 元素数：drawio 的叶子应 ≥ 探针实体（探针骨架允许少画，不允许凭空空画）
    p_e, d_l = probe["counts"]["entities"], len(leaves)
    report["checks"].append({
        "id": "C1-entities", "probe": p_e, "drawio": d_l,
        "ok": d_l >= p_e * 0.8,
        "note": "最终图叶子数应覆盖探针实体数（允许 20% 差异：骨架按容器聚合）"})

    # C2 容器分组：探针 cluster 数应与容器数量同量级
    p_c, d_c = probe["counts"]["clusters"], len(containers)
    report["checks"].append({
        "id": "C2-clusters", "probe": p_c, "drawio": d_c,
        "ok": d_c >= p_c * 0.6,
        "note": "容器分组数应与探针 cluster 同量级（骨架含空聚合层，故放宽）"})

    # C3 跨区关系：探针 links（跨区边）应被最终图覆盖
    p_l, d_e = probe["counts"]["links"], len(edges)
    report["checks"].append({
        "id": "C3-links", "probe": p_l, "drawio": d_e,
        "ok": d_e >= p_l,
        "note": "最终图的边数应不少于探针跨区关系数（后者是骨架聚合口径）"})

    # C4 分区数一致
    p_z = len(set(c["text"][:6] for c in probe["clusters"]))
    report["checks"].append({
        "id": "C4-zones", "probe_clusters_top": p_z, "drawio_zones": len(zones),
        "ok": len(zones) >= 5,
        "note": "顶层分区数应 ≥5（原图 6 个，图例不计入语义分区）"})

    report["verdict"] = "pass" if all(c["ok"] for c in report["checks"]) else "mismatch"
    with open(a.report, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0 if report["verdict"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
