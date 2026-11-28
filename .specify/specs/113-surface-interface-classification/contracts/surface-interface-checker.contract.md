# Contract: 分类检查器的动作、输出与退出语义（surface-interface-checker）

**Feature**: 113-surface-interface-classification → Feature 113 Surface Interface Classification（表面接口分类）
**FR 覆盖**: FR-003, FR-004, FR-008, FR-011, FR-018
**载体**: `scripts/python/surface-interface-check.py`（新引擎；镜像 `.specify/scripts/python/surface-interface-check.py`）；所有者页 `shared/definitions/surface-interface-definitions.md` 拥有判据与取值含义。

本契约规定检查器的调用面、动作、输出字段与退出语义。它不重新定义分类判据（归 `surface-classification.contract.md`）也不定义人读/机读契约（归另两份契约）。

## 条款

- **C-201** (CLI surface): the engine MUST accept `--action {check,inventory,lookup}` (required), `--repo <root>` (default the current directory), `--format {text,json}` (default text) and, for `lookup`, `--unit-id <id>`; it MUST answer `-h` / `--help` / `--version` through the shared guard before any action and MUST reject undeclared options non-zero. (FR-004)
- **C-202** (check enumeration): `check` MUST enumerate the authoritative tree for the detected mode, parse every surface's frontmatter (or a client command copy's generated marker line), and evaluate every surface against the classification contract; it MUST also scan the declaration roots for markers outside the enumerated surfaces under the classification contract's dangling scope (excluding `tests/`, `.specify/archive/`, `.specify/specs/`, `.specify/history/` and ignored paths); it MUST NOT read a hand-written list or a cached inventory. (FR-003, FR-004)
- **C-203** (finding set): every finding MUST carry one `kind` from the closed set `missing-classification`, `duplicate-classification`, `invalid-classification`, `layer-conflict`, `command-entry-conflict`, `dangling-classification`, `inventory-truncated`, `copy-disagreement`, and MUST name the surface (or path) and what was observed. (FR-004, FR-018)
- **C-204** (exit semantics): `check` MUST exit `0` with zero findings, `1` when at least one finding exists (including `inventory-truncated` for a missing or empty root inside a detected mode), and `2` for an input error or an unreadable owner / undetectable tree mode (`owner-unavailable`); an empty or unreadable tree MUST NOT exit `0`. (FR-004, FR-011)
- **C-205** (inventory view): `inventory` MUST emit the single derived view with `mode`, `roots`, `generated_at`, `coverage` and one row per surface carrying `unit_id`, `kind`, `path`, `layer`, `classification` and, for internal skills, `human_entry`; a missing declaration appears as the literal `unclassified` in the view, never as an omitted row. (FR-003)
- **C-206** (lookup): `lookup --unit-id <id>` MUST return exactly one surface record with the same fields as the inventory row; exit `0` found, `1` not found, `2` input error; a request for an internal skill MUST include its declared `human_entry` value or the literal `none`. (FR-008)
- **C-207** (read-only and honest help): every action MUST be read-only (no file created, modified or deleted by the engine), and the help body MUST state the actions, options, side effects (none) and exit codes. (FR-004)
- **C-208** (client-mode agreement): in client-install mode the engine MUST deduplicate command copies by stem, require every present copy to agree, and report `copy-disagreement` naming the stem and the conflicting values; it MUST NOT prefer one tool tree silently. (FR-003, FR-004)
- **C-209** (face parity): the text and JSON faces MUST expose the same fields; a field present only in one face is a defect; the JSON face is the machine contract and MUST carry `mode`, `roots`, `coverage`, `findings` and `red_kind`. (FR-004)
- **C-210** (no second data file): the engine MUST NOT create or read a per-surface classification table; its two value literals are pinned copies of the owner page's declared values and a contract test MUST assert equality in both directions. (FR-003, FR-011)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-201 | FR-004 | `test_surface_interface_check.py::test_cli_surface_and_guard` |
| C-202 | FR-003, FR-004 | `test_surface_interface_check.py::test_check_enumerates_source_tree` |
| C-203 | FR-004, FR-018 | `test_surface_interface_check.py::test_finding_kinds_closed` |
| C-204 | FR-004, FR-011 | `test_surface_interface_check.py::test_exit_codes_and_truncation` |
| C-205 | FR-003 | `test_surface_interface_check.py::test_inventory_view_fields` |
| C-206 | FR-008 | `test_surface_interface_check.py::test_lookup_returns_human_entry` |
| C-207 | FR-004 | `test_surface_interface_check.py::test_read_only_and_help` |
| C-208 | FR-003, FR-004 | `test_surface_interface_check.py::test_client_mode_agreement` |
| C-209 | FR-004 | `test_surface_interface_check.py::test_text_json_parity` |
| C-210 | FR-003, FR-011 | `test_surface_interface_contract.py::test_engine_literals_pinned` |

## 守卫义务

- The engine is a script under the script-interface contract: it answers `-h`, `--help` and `--version`, rejects unknown options and writes nothing when a flag is present.
- A mutation fixture MUST prove the checker turns red on a doctored surface (missing key, second key, wrong value, wrong layer) and green on the control tree.
- The `inventory` action is the requested presentation view, not a gate; only `check` carries the pass/fail verdict.