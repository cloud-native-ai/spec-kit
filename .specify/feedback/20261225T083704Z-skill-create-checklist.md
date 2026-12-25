---
id: "20261225T083704Z-skill-create-checklist"
unit_id: "skill:create-checklist"
unit_type: "skill"
run_id: "r20261225T072425Z-140a"
scope: "local"
probe: "skill-create-checklist-wrapup"
kind: "internal"
slice: "skills"
feature: "140-legacy-cleanup-boundaries"
feature_id: "140"
partial: false
created: "2026-12-25T08:37:04Z"
summary: "Checklist stage for line 140-legacy-cleanup-boundaries: authored a new dated requirements-quality checklist (60 items, CHK001-CHK060, 8 high-risk themes: closed-set domains & single source, removed-pr"
---

## Review
Checklist stage for line 140-legacy-cleanup-boundaries: authored a new dated requirements-quality checklist (60 items, CHK001-CHK060, 8 high-risk themes: closed-set domains & single source, removed-product agent directory symlink/precedence, ignore digest families & plain-file/skills aliases, empty-directory safe prune, same-source disposal & preserved reporting, 138 FR-005 supersession & zero-touch, docs/tests/guards & stage boundaries, assumptions/open questions/premises/traceability). Coverage: 24/24 FR and 10/10 SC referenced, 15 Edge Cases anchor items, 15 section anchors. Gates: validate-checklist status=ok 0 error/0 warning 60 items/60 traceable ratio 1.0 (five checks pass); validate-requirements 0 error/0 warning 414 lines/34 definition rows; flow-class execution / - / source=declaration; doc-consistency reader=pass findings=0; E3 checklist.jsonl not-run-docs-only stage_base=167003a9a94a18770dd064b72479658d6e7314da; no test suite run / no --full. Existing checklists/requirements.md preserved, requirements.md and plan-owned artifacts untouched, status kept Planned, Total Features 134 unchanged, PLAN-EDIT: none.

## Optimization Points
- 1) 按 8 个高风险主题写 60 条问句型条目（每条带质量维度标签与 FR/SC/Edge Cases/[Req §...] 锚），并以程序自查确认 FR 24/24、SC 10/10、60/60 traceable ratio 1.0；头部 **Overflow** 行给出理由与逐节覆盖映射，soft-cap 检查零告警。
- 2) 追溯锚只取 requirements.md 可解析的 FR/SC/Edge Cases/[Req §...] 形态，契约条款仅以名称/文件指针作语境，不写 requirements 未收录的 C-NN token，避免 dangling anchor 误报。
- 3) token-efficiency: self-check 用单次 Python 聚合核验条目连续性、FR/SC 覆盖、维度标签与违禁起手式，validator 输出直接解析 JSON 载荷，未整文件转储 plan/contracts；精确 token 数无源未编造。
- 4) 门禁顺序固定为 validate-checklist（含 JSON 载荷落盘）→ validate-requirements 复核 → flow-class 复用读数 → self-check/reader-face → E3 checklist.jsonl，全部读数汇入 checklist-gates.txt 以便复算。
