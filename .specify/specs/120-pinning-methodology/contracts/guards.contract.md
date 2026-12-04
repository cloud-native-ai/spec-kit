# Contract: 确定性守卫（guards）

**Feature**: 120-pinning-methodology → Feature 120 Pinning Methodology（钉住方法论）
**FR 覆盖**: FR-009, FR-018, FR-019, FR-021；SC-001…SC-008 的读数来源
**载体**: `tests/contract/test_pinning_owner_page.py`、`tests/contract/test_pinning_distribution.py`、`tests/integration/test_pinning_fresh_init.py`；基线冻结件在 `test-evidence/`。

本契约规定本特性新增守卫的模块划分、每项检查的逆样本义务、容器审计的比较单元与边界。它不规定守卫断言的文档内容（归各 owner 契约）。

## 条款

- **C-37** (module partition): the new guards MUST live in three modules — `test_pinning_owner_page.py`（owner page faces、closed sets、计数单位扫描、指导决策分支与模式集结构断言）、`test_pinning_distribution.py`（常驻节双侧、接线指针、指针解析、109 包含性、镜像、命令副本、容器审计）、`tests/integration/test_pinning_fresh_init.py`（fresh init 安装与生成）— and MUST NOT introduce a new blocking scanner, gate surface or widened existing scanner pattern. (FR-018)
- **C-38** (inverse sample per new check): every new check MUST carry an inverse sample — break the input（delete/replace one face, plant a duplicate, plant a dead pointer, add an extra line, invent a member）in a `tmp_path` copy, assert the check turns red, restore and assert green. A check whose red leg is missing or unrecorded MUST NOT be claimed as a guard. The mutation legs are exercised across the stage's targeted runs — the main set except the US5 legs（containment / second-evaluation）at T029, those two at T032 — never as a claim of one all-inclusive run. (FR-018)
- **C-39** (definition scan): the "no second functional definition" check MUST parse the counting unit from the owner page（`owner-page.contract.md` C-08）and assert zero re-anchored duplicates across `shared/`, `skills/` and `templates/`, excluding the owner page, its `.specify` mirror and dated records; a prose mention or a pointer line MUST NOT be counted; matching follows C-08's exact-match and table-mode rules（no case folding, no normalization; only cells inside a table whose header row exactly equals one of the owner page's declared header rows count, so a same-named key cell of another owner's table with a different header row does not）. The scan covers the three closed-set tables only; the bilingual concept line is a naming declaration and is never counted（C-08；user adjudication 2026-12-03T12:22Z）. (FR-018, A-10)
- **C-40** (pointer resolver): every newly added pointer in this feature's artifacts and wiring MUST be asserted repository-relative and resolvable（path exists; `§` anchor matches a heading）；a dead-pointer inverse sample MUST turn the guard red. (FR-018, FR-021)
- **C-41** (container audit): the audit MUST freeze and compare the following seven lists captured at implementation entry and MUST assert an empty allowed delta on each; together they cover every member of FR-019's closed member set（the member enumeration lives only in FR-019）. Member → frozen list → derivation: (1) command, skill → `inventory.txt`: the `scripts/python/surface-interface-check.py --action inventory` output **excluding the volatile `generated_at:` line**（every other line, member rows and `coverage:` included）；(2) scanner → `scanners.txt`: scanner-like script paths（`scripts/python/*check*.py`, `scripts/python/*scan*.py`, `skills/external/*/scripts/*check*.py`, `skills/internal/*/scripts/*check*.py`）；(3) network face → `network.txt`: sorted repository-relative paths under the `scripts/`, `skills/` and `src/` trees importing `httpx` / `requests` / `socket` / `urllib.request`（pure-parsing imports such as `urllib.parse` do not count）；a network import added to an existing file makes that path enter the re-derived list, and a new carrier file is additionally caught by `executables.txt`（5）, so an empty delta over the seven lists decides this member；(4) store → `stores.txt`: store names declared by `shared/declarations/facts/runtime-store-layout.yaml`；(5) collector, scoring surface, scheduler → `executables.txt`: the sorted `*.py` / `*.sh` path set under `scripts/`, `skills/` and `src/`（`__pycache__` excluded）— each of these three members necessarily has an executable carrier, so an empty delta proves none was added；(6) runtime directory → `runtime-dirs.txt`: the store-root projections from the same declaration plus the non-comment rule lines of `.specify/.gitignore`；(7) gate scanner findings → `gate-hits.txt`: the existing gate scanner's **per-finding output**（`scripts/python/scan-confirmation-gates.py --json` at implementation entry；comparison unit = its finding lines）. An invented member inverse sample MUST turn the guard red. The seven lists are written one file each under `test-evidence/container-baseline/`. (FR-018, FR-019)
- **C-42** (109 containment guard): the check described in `boundaries.contract.md` C-24 MUST be implemented in `test_pinning_distribution.py`, including the second-line inverse sample. (FR-009, FR-018)
- **C-43** (existing gates stay green): the touched `SKILL.md` shape gate, the instructions section-count/propagation guards, the mirror/copy checks and 109's existing contract suites MUST be re-run as a targeted selection; the criterion is zero NEW failures against the recorded baseline, never an absolute all-green pre-write. (FR-018)
- **C-44** (single test entry): all new and affected tests MUST run through `scripts/bash/run-tests.sh`（default parallel form；targeted paths forwarded）；no direct interpreter-level test invocation, no full-suite addition and no new blocking gate on downstream projects. (FR-018, FR-019)

## 可追溯性

| 条款 | FR / SC | 计划测试 |
|------|---------|----------|
| C-37 | FR-018 | 三个模块的存在与 `pytestmark`；无新扫描器（C-41） |
| C-38 | FR-018, SC-001…SC-007 | 各模块的 `INVERSE_SAMPLES` 参数化腿 |
| C-39 | FR-018, SC-002 | `test_pinning_owner_page.py::test_no_second_definition_scan`（+ 种入逆样本） |
| C-40 | FR-018, FR-021, SC-007 | `test_pinning_distribution.py::test_all_new_pointers_resolve`（+ 死指针逆样本） |
| C-41 | FR-018, FR-019, SC-006 | `::test_container_audit_empty_delta`（七清单覆盖 FR-019 成员集：inventory 输出减 `generated_at`、scanner 路径、network 脚本、store 名、`scripts/`+`skills/`+`src/` 可执行文件集、运行时目录、门禁 finding 输出；+ 虚构成员逆样本） |
| C-42 | FR-009, FR-018, SC-005 | `::test_prompt_adherence_containment`（+ 第二行逆样本） |
| C-43 | FR-018, SC-004, SC-006 | 定向集运行记录（stage-status E3 行）；`skill-shape.py` 退出码；既有守卫零新失败 |
| C-44 | FR-018 | 证据中的 command 列恒为 `bash scripts/bash/run-tests.sh …` |

## 守卫义务

- Each module's mutation legs are parametrized like `tests/contract/test_decision_tension_validator.py`: a mutate callable produces the broken artifact in `tmp_path`; the assertion is `red` for the mutated run and `green` for the restored run. The mutation callables are part of the test module and MUST be exercised in the stage's targeted run.
- The baseline for C-43 is recorded in `test-evidence/` at implementation entry; a guard that would not go red when its subject breaks MUST NOT be cited as evidence（constitution XVI）.
- The container audit runs read-only subprocesses only（`surface-interface-check.py --action inventory`, directory/path listings）；it writes nothing and touches no network.