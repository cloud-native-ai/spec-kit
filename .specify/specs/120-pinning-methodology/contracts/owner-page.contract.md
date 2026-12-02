# Contract: owner 页的结构、自声明与计量单位（owner-page）

**Feature**: 120-pinning-methodology → Feature 120 Pinning Methodology（钉住方法论）
**FR 覆盖**: FR-001, FR-002, FR-005, FR-006, FR-007, FR-008, FR-011, FR-020（计量单位）/ A-10
**载体**: `shared/definitions/pinning-definitions.md`（[[STR-001]]，唯一 owner；安装副本 `.specify/shared/definitions/pinning-definitions.md` 经既有镜像投影派生）。

本契约规定 owner 页必须自声明并携带哪些事实面、每个面以何种可判定形态存在、以及「第二份功能定义」的计量单位。它不规定层令牌/钉形态的具体成员（归 `layer-model.contract.md`）、不规定指导与模式的内容（归 `guidance-patterns.contract.md`）、不规定分发面与守卫（归 `distribution.contract.md` / `guards.contract.md`）。

## 条款

- **C-01** (single owner and declaration): the pinning methodology MUST be defined exactly once, in `shared/definitions/pinning-definitions.md`（[[STR-001]]）, and the page MUST open with an owner declaration naming every fact face it owns: the pinned object and definition, the layer model, the pin forms, disclosure and priority semantics, the emphasis boundary, the anti-pattern list, the observability criterion, the boundaries with adjacent disciplines, the terminology disambiguations, and the definition-vs-mention counting unit. The framework source and its `.specify/shared/` mirror MUST be byte-identical. (FR-001)
- **C-02** (pinned object): the page MUST define the pinned object as a normative statement（rule / contract line）owned by an existing owner page, and MUST define **pinning** as the cross-layer placement act that decides (a) at which moments of the consumption chain the rule's text is disclosed and (b) which carrying copy wins when several layers carry it. A pin MUST NOT be the rule's first or only definition; a rule without an owner MUST first be given one (one-source-of-truth first act). (FR-002)
- **C-03** (disclosure semantics): the page MUST state the two things pinning changes — disclosure moment / frequency, and precedence — and MUST delegate each layer's actual mechanism to its owner by path (no mechanism detail restated). (FR-005)
- **C-04** (precedence): the owner statement MUST outrank every pin; and among pins the pin-form order declared in `layer-model.contract.md` C-13 MUST decide. A disagreement MUST be repaired in the one-source-of-truth direction: the losing layer converts to a pointer, never to a re-worded second copy. No rule of "voting by occurrence count" exists. (FR-005)
- **C-05** (emphasis): the page MUST define 「强调」 as restating the rule's concrete contract sentence at its decision point（problem-time）, not as copying the same content into several places, and MUST reference the measured evidence by path — `skills/external/improve-skills/references/constraint-placement.md` — without copying its numeric table. Repetition is legal only over a single owner statement and only in pointer / contract-line form; content duplication is an anti-pattern. (FR-006)
- **C-06** (anti-pattern list): the page MUST carry a closed list of exactly five anti-patterns AP-01…AP-05 — (1) pin-as-copy, (2) emphasis-as-bloat, (3) generic reminder instead of a problem-time contract line, (4) pin without owner, (5) pinning a position-immune or fully mechanical rule in prose — each with symptom, failure cause and repair form; the repair form MUST point at the pattern file（[[STR-003]]）rather than inline a whole guidance passage. (FR-007)
- **C-07** (observability criterion): the page MUST define "did the pin take effect?" as a composition of two existing sources — Feature 109's adherence readings（owner: `shared/definitions/prompt-adherence-definitions.md`）and the existing deterministic gates（`skills/external/improve-skills/scripts/skill-shape.py`, `skills/external/improve-skills/scripts/redline-check.py`, existing contract tests, `scripts/python/surface-interface-check.py`）— each reached by path. An absent reading MUST read `Unobserved` and MUST NOT be read as success. No new sensor, store, collector, composite score or ranking may be declared. (FR-008)
- **C-08** (definition-vs-mention counting unit): the page MUST declare the mechanical counting unit for "a second functional definition": the anchored key cells of its three closed-set tables（layer tokens, pin forms, anti-pattern ids）plus the bilingual concept line `Pinning（钉住）`. The guard MUST parse these keys from the owner page itself and count their re-anchored occurrences outside the owner page, its `.specify` mirror and dated records. Prose mentions and path pointers do not count. (A-10, FR-018)
- **C-09** (bilingual form and disambiguation): the page MUST carry the bilingual concept form `Pinning（钉住）` and MUST disambiguate five neighbours with resolvable path anchors — Anchor（`shared/definitions/anchor-definitions.md`）、Re-Anchoring（`shared/definitions/re-anchoring-definitions.md`）、dependency version pinning（`pyproject.toml`）、Seal Record's pinned commit（`scripts/python/seal-utils.py`, `pinned_commit`）、and the **prompt-adherence layer tokens**（`host-prompt` / `project-rules`; owner `shared/declarations/facts/prompt-adherence-layers.yaml`）which MUST stay distinct from this page's **pin-layer tokens**（钉住层令牌）— two different closed sets that MUST NOT share the bare term or each other's members. The glossary entry `Pinning (钉住)` MUST exist exactly once（`auto` / `proposed`）and point at this owner; the distinct meanings MUST NOT be merged into one synonym. (FR-011)
- **C-10** (no threshold literals): the page MUST NOT carry budget numbers, shape-gate thresholds or instructions byte limits; every threshold stays with its owner（skill-shape / skill-slimming-principles / manage-instructions）. (A-04)
- **C-11** (dated records untouched): historical documents that already use 「钉住」 in another sense MUST NOT be rewritten; they remain dated records. (FR-020)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-01 | FR-001 | `test_pinning_owner_page.py::test_owner_declares_all_faces`; `::test_owner_mirror_identity` |
| C-02 | FR-002 | `::test_object_and_definition_present`（+ mutation leg） |
| C-03 | FR-005 | `::test_disclosure_and_precedence_present` |
| C-04 | FR-005 | `::test_precedence_no_voting_rule` |
| C-05 | FR-006 | `::test_emphasis_definition_and_evidence_pointer` |
| C-06 | FR-007 | `::test_anti_pattern_closed_list`（AP-01…AP-05 五条、三段式、repair 指向 STR-003） |
| C-07 | FR-008 | `::test_observability_composition`（109 + 四门路径解析；无新评分措辞断言） |
| C-08 | A-10, FR-018 | `::test_counting_unit_declared`; `::test_no_second_definition_scan`（含逆样本） |
| C-09 | FR-011 | `::test_bilingual_and_disambiguation`（五项近邻；钉住层令牌与 109 层令牌分名）; `::test_glossary_single_entry` |
| C-10 | FR-012, FR-019（A-04） | `::test_no_threshold_literals`（扫描 owner 页不含 budget/threshold 字面量；阈值仅以指针抵达） |
| C-11 | FR-020 | `::test_dated_records_untouched`（对既有 dated 文件无 diff 的包含性检查） |

## 守卫义务

- C-01's declaration is a face-presence assertion over the owner file's opening block; the mirror half is covered by `sync-mirrors.py --check --only shared` plus a per-pair `cmp`.
- C-02…C-07 are content assertions: each named face MUST be found by its heading or declared anchor; a mutation drill deletes or weakens one face in a `tmp_path` copy and asserts the corresponding assertion fails, then restores and asserts green（SC-001 变异腿）.
- C-08's counting-unit scan reads the three tables from the owner page at test time（it MUST NOT hard-code the key list a second time）. Its inverse sample plants one duplicated key row in a `tmp_path` scan root and asserts red.
- C-09's glossary leg reads `.specify/glossary.md` through the glossary engine's row model（no substring match）and asserts exactly one `Pinning (钉住)` row.
- A dead pointer inside any face assertion（example: a renamed disambiguation target）MUST turn the guard red; restoration MUST turn it green（FR-021）.