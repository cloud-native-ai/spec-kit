---
id: "20261225T083231Z-skill-create-tasks"
unit_id: "skill:create-tasks"
unit_type: "skill"
run_id: "r20261225T072425Z-140a"
scope: "local"
probe: "skill-create-tasks-wrapup"
kind: "internal"
slice: "skills"
feature: "140-legacy-cleanup-boundaries"
feature_id: "140"
partial: false
created: "2026-12-25T08:32:31Z"
summary: "Tasks stage for line 140-legacy-cleanup-boundaries: authored dependency-ordered tasks.md with 56 task rows (Setup 5 / Foundational 5 / US1 6 / US2 6 / US3 7 / US4 10 / US5 7 / US6 4 / Polish 6); Tests"
---

## Review
Tasks stage for line 140-legacy-cleanup-boundaries: authored dependency-ordered tasks.md with 56 task rows (Setup 5 / Foundational 5 / US1 6 / US2 6 / US3 7 / US4 10 / US5 7 / US6 4 / Polish 6); Tests Mode ON (Constitution IV red-first) with fixture extension tests/fixtures/ai_tools_support.py, new guards tests/contract/test_legacy_cleanup_boundaries_contract.py and tests/contract/test_legacy_cleanup_single_source_guard_contract.py, re-pinned tests/contract/test_legacy_asset_cleanup_contract.py and red-run barrier T010; 36 contract clauses C-01..C-36 each claimed exactly once with monotonic order (13/14/9); Plan-Derived Coverage 21 rows = EAS 18 members + 3 Fact Impact Sweep affected unique paths; coverage-baseline frozen 787 lines base-sha d1f2aab7efc6; gates validate-tasks PASS 0 error/0 warning (56 rows), decomposition-check --mode tasks proceed (fr=24 task=56), pre-analyze-check --stage tasks pass 0 error/44 expected missing-path advisories, account-clause-coverage status ok claimed 36 / FR 24/24 / beyond-baseline 0, flow-class execution/-/source=declaration; E3 tasks.jsonl not-run-docs-only stage_base=d1f2aab7efc6; lifecycle carriers keep Planned, Total Features 134 unchanged; no --full at tasks stage; PLAN-EDIT: none.

## Optimization Points
- 1) 新守卫与 fixture 扩展、既有契约重钉置于 Foundational（T006–T009）并以 T010 红跑屏障先于任何实现编辑；后续按故事用 -k 选中守卫节点验收，36 条款 [green:] 认领零重复且每契约行序严格递增。 2) Plan-Derived Coverage 以 plan 两个声明为唯一来源（EAS 18 + affected 3 = 21 行，uncovered 0/orphan 0）；边界含文档受影响条目。 3) 拆包按写面不相交：6 个 WP（10/12/7/10/11/6，最大 12 ≤16）；仅 Setup T002–T005 为并行波，其余因单一 src/specify_cli/__init__.py 写面串行。 4) token-efficiency: 生成前以单次 Python 聚合与 validate-tasks/decomposition/pre-analyze/account-clause-coverage 程序判定取证，未整文件转储 plan 或 contracts；精确 token 数无源未编造；共享 owner 文件在任务行以 read-only 指针标注。
