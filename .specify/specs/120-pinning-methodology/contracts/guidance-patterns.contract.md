# Contract: 指导页与模式集（guidance-patterns）

**Feature**: 120-pinning-methodology → Feature 120 Pinning Methodology（钉住方法论）
**FR 覆盖**: FR-012, FR-013, FR-020, FR-021（范例指针部分）
**载体**: `shared/guidelines/pinning-guidelines.md`（[[STR-002]]）；`shared/patterns/pinning-pattern.md`（[[STR-003]] 指定目录下的模式集文件）；镜像 `.specify/shared/guidelines/…` 与 `.specify/shared/patterns/…`。

本契约规定 authoring 指导页必须覆盖的决策分支、模式集必须携带的五个模式与元素、以及范例指针的可解析性。它不规定定义层的闭集内容（归 `owner-page.contract.md` / `layer-model.contract.md`），也不规定分发面。

## 条款

- **C-18** (guidance decision branches): `shared/guidelines/pinning-guidelines.md` MUST carry six decision branches, each terminating in an executable outcome: (a) when to pin — evidence first, no observed symptom means no pin, position-immune trivial rules are not pinned in prose（「散文钉」 is defined once in FR-007(5): prose as the sole pin — no concrete contract line, no owner pointer; fully mechanical ones route to the L3 executable pin of branch (f), leaving at most a contract line + pointer in prose）; (b) which layer — selected by rule type and consumption moment using the layer tokens by pointer; (c) how many times — a single owner statement plus decision-point restatement, never quantity stacking; (d) how to verify "no longer ignored" — by reference to the observability criterion; (e) how to co-exist with the L1 budget — push detail to L2/L3 and keep a pointer, closing with the shape gate owner; (f) when to switch to an L3 executable pin — fully mechanical rules go to Program-First. (FR-012)
- **C-19** (guidance is pointer-shaped): the guidance page MUST reference the owner semantics and every threshold by path and MUST NOT restate the closed sets or numeric literals; the mechanical scan reuses the counting unit of `owner-page.contract.md` C-08 with an inverse sample — the mechanical scan is the acceptance evidence; human sampling is advisory only（requirements US2 Independent Test / clarify ruling 2026-12-02）. (FR-012, A-10)
- **C-20** (pattern set): `shared/patterns/pinning-pattern.md` MUST carry exactly five pattern sections A–E — (A) L1 contract line + L2 anchor + L3 script; (B) cross-layer pointer-form repetition（emphasis with a single source of truth）; (C) problem-time pointer（decision-point restatement + owner pointer）; (D) contract-inline vs descendable-content decision; (E) anti-patterns and repairs — and each section MUST carry: applicability criteria, non-applicability criteria, one real in-repo example, and an owner pointer to `shared/definitions/pinning-definitions.md`. Pattern E may name the anti-pattern IDs（AP-NN）in prose; those are not anchored key declarations and do not count under `owner-page.contract.md` C-08's matching rule. The set is closed at exactly five: the owner page declares the closed membership（the five pattern names, with a pointer to the pattern file），while each pattern's body is carried by the pattern file（[[STR-003]] 指定目录下的模式集文件）; growth or deletion is one owner-page revision（membership）plus the matching pattern-file section change in the same change plus a same-batch guard update（FR-020），and the exact-five assertion below is therefore also the growth/deletion leg. The same guard leg asserts the owner-page membership half — the five pattern names present in the owner page's declaration with a resolving pointer to the pattern file — so a missing or renamed declaration turns it red. (FR-013, FR-020)
- **C-21** (examples are real and resolvable): every example in the pattern set and guidance MUST be an existing repository carrier whose path and `§` anchor resolve at landing time; invented files or anchors MUST NOT be cited. Every path MUST be written repository-relative and every anchor MUST reproduce the target heading exactly（no truncated heading, no relative shorthand such as `references/…` or `scripts/…` — a shortened form would escape the resolver）. Renaming an example heading MUST update every reference in the same change（titles are addresses, owner: `skills/external/improve-skills/references/pushdown-optimization.md` § Pass 2）. (FR-013, FR-021)
- **C-22** (no definition-layer inline): the pattern set MUST NOT inline the definition layer's closed sets or thresholds; each pattern reaches them by the owner pointer. (FR-013)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-18 | FR-012 | `test_pinning_owner_page.py::test_guidance_decision_branches`（六分支在场且各终结于动作；分支 (a) 的「散文钉」经 FR-007(5) 定义指针形态在场、机械可判者走 L3 且散文至多留契约行+指针） |
| C-19 | FR-012 | `::test_guidance_no_literal_restatement`（复用计数单位；逆样本） |
| C-20 | FR-013, FR-020 | `::test_pattern_set_five_patterns`（A–E；四要素齐备；恰五节断言兼作增删腿；owner 页成员半逐名断言） |
| C-21 | FR-013, FR-021 | `test_pinning_distribution.py::test_all_new_pointers_resolve`（含死指针逆样本） |
| C-22 | FR-013 | `::test_pattern_no_closed_set_inline` |

## 守卫义务

- C-18's branches are asserted by heading/anchor presence and by a terminal-action sentence per branch; branch (a)'s assertion additionally requires the 「散文钉」 FR-007(5) definition reference（pointer form; an FR-007(5) reference carrying a short one-line definition gloss is the accepted contract-line pin form — user adjudication 2026-12-03T11:49Z）and the L3 route that leaves at most a contract line + pointer in prose; a missing branch, a branch ending in description only, or a branch (a) lacking either element turns the guard red.
- C-20's five patterns are asserted by section presence and by the four element labels per section（适用判据 / 不适用判据 / 本仓范例 / owner 指针）. The owner-page membership half is asserted by the five-name declaration and its resolving pattern-file pointer.
- C-21's resolver extracts every repository-relative path + `§` anchor written in the two documents and asserts resolution; its inverse sample writes a dead pointer into a `tmp_path` copy and asserts red（SC-007）.
- The fixture application from US2/US3（a high-risk ignored rule routed to a problem-time contract line; a fully mechanical rule routed to an L3 pin）is exercised in `quickstart.md` S-5 as an authoring walk-through, not as a machine assertion.