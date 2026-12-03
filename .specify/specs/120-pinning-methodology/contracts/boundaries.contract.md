# Contract: 互引边界（boundaries）

**Feature**: 120-pinning-methodology → Feature 120 Pinning Methodology（钉住方法论）
**FR 覆盖**: FR-009, FR-010, FR-011
**载体**: `shared/definitions/pinning-definitions.md`（[[STR-001]]）；`shared/definitions/prompt-adherence-definitions.md`（109 唯一 owner，接收恰一条互引指针行）。

本契约规定钉住方法论与 Feature 109（提示遵从度评价）、Re-Anchoring（宪法 XXII）、One Source of Truth（宪法 XIV）、Anchor、依赖版本钉住与 Seal 的边界两侧形态。它不规定各对侧 owner 的内部规则。

## 条款

- **C-23** (109 division of labour): the pinning owner page MUST state the division — Feature 109 owns "how adherence is evaluated"（只读、确定、离线、仅消费既有传感器）, the pinning methodology owns "how rules are pinned" — and MUST reference the 109 owner page by path（`shared/definitions/prompt-adherence-definitions.md`）. (FR-009)
- **C-24** (109-side containment): the 109-side change MUST be a containment-decidable addition of **exactly one pointer line** to the framework-source `shared/definitions/prompt-adherence-definitions.md`: baseline = that file at the implementation-entry commit（frozen in `test-evidence/prompt-adherence-baseline.txt`）；comparison unit = the file's byte diff；allowed difference set = that one added line（a path pointer to [[STR-001]], uniquely identified as the file's only line containing the path segment `pinning-definitions.md`），everything else byte-identical；the added line's path MUST resolve. The installed copy `.specify/shared/definitions/prompt-adherence-definitions.md` derives from the existing mirror projection and MUST NOT be hand-edited. (FR-009)
- **C-25** (no second evaluation surface): the pinning page MUST NOT define a second adherence score, signal catalog or blind-spot table; the 109 side MUST NOT restate pinning rules. 109's red lines remain in force unchanged（owner: `shared/definitions/prompt-adherence-definitions.md`；本行不复述红线内容）. Measurement units: pinning→109 is decided by anchored copies of the 109 owner's declared keys（signal-catalog rows, blind-spot class names, reason-cause tokens — parsed from the 109 page）appearing on the pinning page, where this cross-page leg's anchor table mode is the 109 page's own table header rows parsed at scan time — a 109-declared key counts when it occurs inside a table on the pinning page whose header row exactly equals one of those parsed 109 header rows（a copied 109 table, header included, therefore counts by construction; prose mentions and path pointers do not）；109→pinning is decided by the C-08 counting-unit keys appearing on the 109 owner page under C-08's full rule（its declared header rows parsed from the pinning page）. `test_no_second_evaluation_surface` asserts both directions plus the container audit（C-41）; the 109-side leg runs 109's existing suites with zero new failures against the implementation-entry baseline（C-43 criterion）. (FR-009)
- **C-26** (Re-Anchoring boundary): the pinning page MUST reference `shared/definitions/re-anchoring-definitions.md` by path and MUST NOT restate its runtime re-read loop, its T0/T1/T2 tiers or its direction questions; re-anchoring owns runtime re-reading, pinning owns cross-layer placement. (FR-010)
- **C-27** (One Source of Truth compatibility): the pinning page MUST reference `shared/guidelines/one-source-of-truth.md` by path and MUST NOT invent a fourth legitimate-duplicate form（the three duplicate classes are owned by that guideline and are not re-enumerated here）；its admissible placement forms are exactly FR-004's declared pin-form set（members owned by `layer-model.contract.md` C-14; not re-enumerated here）— the duplicate-class count and the pin-form count are different counting bases and MUST NOT be mixed. (FR-010)
- **C-28** (terminological disambiguations — boundary side): the five-neighbour disambiguation set（五项近邻、逐项路径锚与「钉住层令牌 vs prompt-adherence 层令牌」分名）is defined once in `owner-page.contract.md` C-09 and MUST NOT be enumerated a second time; this clause asserts the boundary-side obligations only — the pinning page MUST reach that set by pointer, the glossary MUST keep the senses separate（no synonym merge）, and historical 「钉住」 usages remain dated records. (FR-011)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-23 | FR-009 | `test_pinning_owner_page.py::test_boundary_109_pointer` |
| C-24 | FR-009 | `test_pinning_distribution.py::test_prompt_adherence_containment`（基线 + 恰一行的逐字节断言；逆样本：再加一行 → 红） |
| C-25 | FR-009 | `::test_no_second_evaluation_surface`（双向锚定键计量单位：109 键腿的表头自 109 页解析、109 侧腿按 C-08 全规则；+ 容器审计；109 既有契约套件相对实现入口失败名基线零新增） |
| C-26 | FR-010 | `::test_boundary_reanchoring_pointer` |
| C-27 | FR-010 | `::test_boundary_one_source_compatibility` |
| C-28 | FR-011 | `::test_disambiguation_anchors_resolve`; `::test_glossary_senses_separate` |

## 守卫义务

- C-24 is the load-bearing containment check: the guard reconstructs the baseline by removing the single allowed line from the current file and compares bytes（or compares the stored copy）; a second added line, a changed existing line or an unresolvable pointer turns it red. Its inverse sample mutates the current file in `tmp_path`（adds a second line）and asserts red.
- C-25's second half re-runs 109's existing contract suites as a targeted selection; zero new failures is the criterion（baseline recorded at implementation entry）. The pinning→109 leg parses its anchor header rows from the 109 page at scan time（a copied 109 table counts; its inverse sample plants one and asserts red）；the 109→pinning leg applies C-08's full rule with the pinning page's own declared headers.
- C-26/C-27 are pointer-resolvability + content-absence assertions（no tier table, no fourth duplicate form）.
- C-28's anchor legs resolve each named path; the glossary leg asserts the two senses remain separate rows/senses.