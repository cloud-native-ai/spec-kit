# Contract: 封闭层令牌集与钉形态集（layer-model）

**Feature**: 120-pinning-methodology → Feature 120 Pinning Methodology（钉住方法论）
**FR 覆盖**: FR-003, FR-004, FR-005, FR-011, FR-020
**载体**: `shared/definitions/pinning-definitions.md`（[[STR-001]]）的层模型与钉形态两节；机制规则仍归各自 owner，本契约只规定成员封闭性与引用方向。

本契约规定钉住层模型的成员集合、每族机制 owner 的引用方向、钉形态的准入判据与次序、以及两套封闭集的增长规则。它不规定各层机制的细节（归各自 owner），也不规定指导与模式的内容。

## 条款

- **C-12** (closed pin-layer token set): the owner page MUST declare a closed **pin-layer token set（钉住层令牌）** of exactly **7 tokens in 4 families** — skill disclosure ladder `skill-l0`, `skill-l1`, `skill-l2`, `skill-l3`；project instructions ambient `instructions-ambient`；concept owner page `owner-page`；command template body `command-template` — and each family row MUST carry a path pointer to its mechanism owner: `skills/external/improve-skills/references/skill-slimming-principles.md`（L0–L3 ladder）、`shared/workflow/symlink-model.md` + `skills/internal/manage-instructions/`、`shared/definitions/` + `shared/guidelines/` + `shared/patterns/`（the concept-owner family — the definitions / guidelines / patterns documents themselves, whose trees resolve as paths）、`templates/commands/` + `scripts/python/regen-command-copies.py`. The token-set name qualification and the fifth disambiguation are defined once in `owner-page.contract.md` C-09（boundary side: `boundaries.contract.md` C-28）；this clause does not restate them. (FR-003, FR-011)
- **C-13** (no mechanism restatement): the layer section MUST NOT restate any family's budget, shape-gate rule, disclosure mechanism or copy-regeneration procedure; those remain with their owners. The page carries the token, the family, the mechanism-owner path and the one-line disclosure semantics only. (FR-003)
- **C-14** (closed pin-form set): the owner page MUST declare a closed pin-form set of exactly **4 forms** with one admission criterion each: `pointer`（path (+ `§` anchor); carries no normativity）、`contract-line`（FR-004's「摘要指针 / 契约行」as one form: one concrete normative sentence or its summary prompt + owner path; an acting reader still must open the owner）、`executable-pin`（a deterministic offline check implementing the owner's criterion, pinned by a test literal）、`regenerated-copy`（machine-regenerated mirror / per-tool copy; never hand-edited; regeneration command + drift check）. Content-form restatement（owner tables, thresholds, enumerations）MUST NOT be an admissible form. (FR-004)
- **C-15** (form rank and conflict rule): the forms MUST be ranked in the order `contract-line` (1) > `executable-pin` (2) > `regenerated-copy` (3); `pointer` carries no normativity and never wins. The owner statement outranks every pin; on a pin-vs-pin disagreement the higher-ranked form wins and the losing layer converts to a pointer. An executable pin that disagrees with the owner statement loses and is repaired with the owner winning. (FR-005)
- **C-16** (growth rule): adding or removing a layer token or a pin form MUST be one owner-page revision plus a same-batch guard update; no second "rule → layer" mapping table or registry may exist. The prohibition's detection domain is mapping-shaped tables — any table or registry outside the owner page whose rows map a rule identifier（owner path / statement）to a pin-layer token and/or a pin form counts, whatever its header wording; the C-08 anchored-copy scan is a separate leg and does not bound this one. Dated records MUST NOT be retroactively rewritten. (FR-020)
- **C-17** (projection discipline): layer tokens and form tokens are projections of the mechanism owners' names and paths; when a mechanism owner renames a path or a section, the owner page and all referencing guards MUST be updated in the same change（Grounded Naming / XIV）. (C-12, FR-020)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-12 | FR-003, FR-011 | `test_pinning_owner_page.py::test_layer_tokens_closed_set`（7 令牌 / 4 族；每族 owner 路径解析） |
| C-13 | FR-003 | `::test_layer_section_has_no_mechanism_restatement`（无预算/阈值字面量；仅指针） |
| C-14 | FR-004 | `::test_pin_forms_closed_set`（4 形态 + 准入判据；内容复制不在集合内） |
| C-15 | FR-005 | `::test_form_rank_and_conflict_rule` |
| C-16 | FR-020 | `::test_growth_rule_stated`（一次 owner 修订 + 同批守卫；无第二张映射表，异表头逆样本） |
| C-17 | FR-020 | `::test_token_projection_paths_resolve` |

## 守卫义务

- C-12/C-14 are closed-set assertions: the guard parses the two tables from the owner page and asserts exact membership（7 and 4）. An extra or missing row turns the guard red.
- C-13's no-restatement leg scans the layer section for budget / threshold / mechanism literals and asserts absence; the mechanism-owner paths are asserted to resolve.
- C-15's ranking is asserted as the declared order plus the conflict sentence; the sentence's presence is a content assertion with a mutation leg.
- C-16's no-second-map leg scans outside the owner page for mapping-shaped tables（differently-headed headers included — the detection domain is the mapping shape, not C-08's declared-header equality）; its inverse sample plants a differently-headed rule → layer table and asserts red, and restoration asserts green. The C-08 anchored-copy scan remains a separate leg.