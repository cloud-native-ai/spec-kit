# Contract: 表面分类的声明、枚举与冲突（surface-classification）

**Feature**: 113-surface-interface-classification → Feature 113 Surface Interface Classification（表面接口分类）
**FR 覆盖**: FR-001, FR-002, FR-003, FR-004, FR-011, FR-015, FR-016, FR-017, FR-018
**载体**: `shared/definitions/surface-interface-definitions.md`（新所有者页）拥有原则、取值含义、约定与边界；`shared/definitions/script-interface-definitions.md` 拥有标记的键与语法；消费面 = 检查器、模板、技能声明、文档投影。

本契约规定「一个表面如何携带分类、分类从哪里读、什么算冲突、什么算悬空」。它不规定检查器的动作形态（归 `surface-interface-checker.contract.md`），也不规定人读/机读契约的内容（归另两份契约）。

## 条款

- **C-101** (closed vocabulary and equivalence): the classification vocabulary MUST be the closed two-value set `external` and `internal`; `external` is the human-facing value and `internal` the machine-facing value, and the equivalence between the two spellings MUST be declared exactly once on the owner page; no third value, no `unclassified` member and no second classification data file may exist. (FR-002)
- **C-102** (marker carrier split): the marker key `classification` and its grammar (`classification: <value>` in a surface's YAML frontmatter) MUST remain owned by `shared/definitions/script-interface-definitions.md`; the values' meaning, the equivalence and the conflict rules MUST be owned by `shared/definitions/surface-interface-definitions.md`; neither document may restate the other's fact. (FR-002)
- **C-103** (exactly one marker): every surface MUST carry exactly one marker; zero occurrences, two occurrences in one frontmatter, or a value outside the closed set MUST be reported as findings naming the surface, and MUST NOT be repaired by inference or by a silent default. (FR-003, FR-004)
- **C-104** (command namespace convention): `templates/commands/*.md` is the human-entry namespace; every command MUST declare `external`, and a command declaring `internal` MUST be a `command-entry-conflict` finding. (FR-003, FR-004)
- **C-105** (skill layer convention): a skill under `skills/external/` MUST declare `external`, and a skill under `skills/internal/` MUST declare `internal`; a contradiction MUST be a `layer-conflict` finding that names both the value and the layer, and the checker MUST NOT pick one silently. (FR-004)
- **C-106** (one authoritative tree, two modes): each installation MUST have exactly one authoritative surface tree; framework-source mode enumerates `templates/commands/*.md`, `skills/external/*/SKILL.md` and `skills/internal/*/SKILL.md`; client-install mode enumerates `.specify/skills/<name>/SKILL.md`, `.specify/skills/internal/<name>/SKILL.md` and the present per-tool command-copy trees; a tree matching neither mode MUST be `owner-unavailable` and MUST NOT be a green empty run. (FR-003)
- **C-107** (projection inheritance): in framework-source mode installed skill mirrors and per-tool command copies MUST NOT be enumerated or counted, and they inherit the source value; the command generator MUST copy the template's value into the generated marker line so a client installation without a source tree remains self-describing; in client-install mode the generated marker line is the authoritative declaration of that copy tree, copies of one stem are deduplicated and required to agree (C-208), and no copy is ever separately classified from its siblings. (FR-003)
- **C-108** (derived inventory only): the single surface inventory MUST be derived at run time from the authoritative tree; a hand-written per-surface classification table, a second data file, or a cached inventory used as a gate input MUST NOT exist. (FR-003, FR-011)
- **C-109** (rename, merge and dangling): a renamed or merged surface MUST carry its marker with the file; a marker found inside the declaration roots but outside the enumerated surface set MUST be a `dangling-classification` finding; because classification lives on the surface file, no separate ledger entry may be left dangling. The dangling scan scope is the declaration roots (`templates/commands/`, `skills/`, and in client mode `.specify/skills/`) excluding `tests/`, `.specify/archive/`, `.specify/specs/`, `.specify/history/` and `.gitignore`-ignored paths, so marker-shaped examples in fixtures and dated records are not surface declarations. (FR-018)
- **C-110** (declared, not inferred): the classification MUST be read from the marker; executor type, model, prompt wording, author, directory convenience or self-description MUST NOT be used to infer or override it, and the directory layer may be used only to raise a conflict finding. (FR-017)
- **C-111** (documentation presentation): user-facing documentation that presents a surface MUST present its classification as a projection of the source marker, and a drift guard MUST compare the presented value with the source; documentation MUST NOT teach a programmatic usage block as the primary human experience. (FR-015)
- **C-112** (boundaries): this axis MUST remain distinct from the `flow_class` execution/expression axis, from the probe `kind` collection axis and from tool-record definitions; the change MUST NOT add network behavior, a second dispatch mechanism, a new runtime store or a new command/skill. (FR-001, FR-016)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-101 | FR-002 | `test_surface_interface_contract.py::test_vocabulary_closed_and_equivalence_once` |
| C-102 | FR-002 | `test_surface_interface_contract.py::test_marker_carrier_split` |
| C-103 | FR-003, FR-004 | `test_surface_interface_check.py::test_missing_duplicate_invalid_named` |
| C-104 | FR-003, FR-004 | `test_surface_interface_check.py::test_command_entry_conflict` |
| C-105 | FR-004 | `test_surface_interface_check.py::test_layer_conflict_no_silent_pick` |
| C-106 | FR-003 | `test_surface_interface_check.py::test_mode_detection_and_truncation` |
| C-107 | FR-003 | `test_surface_interface_contract.py::test_copy_projection_inherits` |
| C-108 | FR-003, FR-011 | `test_surface_interface_contract.py::test_no_second_data_file` |
| C-109 | FR-018 | `test_surface_interface_check.py::test_dangling_marker` |
| C-110 | FR-017 | `test_surface_interface_contract.py::test_declared_not_inferred` |
| C-111 | FR-015 | `test_surface_interface_declarations.py::test_docs_projection_drift` |
| C-112 | FR-001, FR-016 | `test_surface_interface_contract.py::test_axes_and_network_boundaries` |

## 守卫义务

- C-101, C-102, C-108, C-110, C-112 are owner/pointer guards read from the two definition pages and the diff surface; each carries a reverse sample under `tests/fixtures/surface-classification/`.
- C-103…C-107, C-109, C-111 are checker/declaration guards exercised by `tests/unit/test_surface_interface_check.py` and `tests/contract/test_surface_interface_declarations.py`; C-107's projection half is exercised by `test_surface_interface_contract.py::test_copy_projection_inherits` and the client-mode checker test.
- No clause in this contract may be satisfied by a second per-surface table; a fixture that introduces one must turn the guard red.