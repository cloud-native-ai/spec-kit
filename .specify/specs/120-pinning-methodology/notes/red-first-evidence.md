# Red-first Evidence — 120-pinning-methodology

**Stage**: implement · **Created**: 2026-12-04
**Owner schema**: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this file does not restate the schema; `verification.md` carries the machine-checked `## Red-run record — ` blocks in that schema.

Each slot records the red run at the moment it executed: the verbatim command, the real output pointer, the exit code and the failing-name list. Nothing here is back-filled after the fact (single-run evidence discipline).

## Gate binding — GATE-5 (verbatim, from `tasks.md` § Completion Gate)

- GATE-5: 红跑记录完整且有效 — check: 对 `.specify/specs/120-pinning-methodology/verification.md`: (A) 单次块扫描 `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/120-pinning-methodology/verification.md` exit 0（每个 `## Red-run record — ` 块恰含五键各一次、无块外键、至少一块）；(B) `grep -cE '^red_run_exit_code='` 与 `grep -cE '^red_run_exit_code=[1-9][0-9]*$'` 计数相等；(C) `grep -cE '^red_run_failing_count='` 与 `grep -cE '^red_run_failing_count=[1-9][0-9]*$'` 计数相等；(D) 每条 `grep -oE '^red_run_evidence_path=.*'` 的值指向存在且非空的文件；(E) `grep -cE '^red_run_command='` 与 `grep -cE '^red_run_command=.+'` 计数相等（命令值非空）；随后 RUN→READ 确认失败名条目数与计数相等（或 `none reported:` 哨兵 + 依据）、每条 red-first 声称引用的标签存在且覆盖同一测试集合，并在失败时点名缺失或无效要素；缺失或无效即本项失败并阻断收口（条件集 owner：`shared/workflow/acceptance-hardening.md` § Verification Vocabulary；本行只给检查，不复制 schema）。

## Red run — one batch, 2026-12-04T02:26:31Z (executed at T009, before any story implementation)

- command (verbatim): `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py -q --names-out .specify/specs/120-pinning-methodology/test-evidence/red-first-guard-names.txt`
- exit code: **1**; collected: 81; failed: **73** (owner module 54, distribution module 17, fresh-init module 2)
- capture (full stdout/stderr): `test-evidence/red-first-guard-run.txt`; failing-name list: `test-evidence/red-first-guard-names.txt`
- machine-checked block: `verification.md` § Red-run record — 2026-12-04T02:26:31Z (five-key owner schema)
- the 8 non-failing tests are the sensitivity legs and the two already-satisfied policy checks: `test_container_audit_empty_delta`, `test_inverse_samples[container-audit|mirror-pairs|no-mirror-registration]`, `test_dated_records_untouched`, `test_glossary_senses_separate`, `test_inverse_samples[dated-records|glossary-senses-separate]`

## Slot 1 — owner page faces (label `rf-owner-guards`; guard groups: owner 面 / 闭集与计数单位)

- status: red captured (54 failures in the batch above); turns green at T012
- label: `rf-owner-guards`
- strings covered: [[STR-001]] (owner page path), [[STR-002]] (guidance path), [[STR-003]] (pattern set path), [[STR-004]] (`## Pinning (钉住)` heading)

## Slot 2 — guidance branches (label `rf-guidance-guards`; slot: 指导分支)

- status: red captured in the same batch (`test_guidance_decision_branches`, `test_guidance_no_literal_restatement`); turns green at T016
- label: `rf-guidance-guards`
- strings covered: [[STR-002]]

## Slot 3 — pattern set structure (label `rf-pattern-guards`; slot: 模式集)

- status: red captured in the same batch (`test_pattern_set_five_patterns`, `test_pattern_no_closed_set_inline`); turns green at T019
- label: `rf-pattern-guards`
- strings covered: [[STR-003]]

## Slot 4 — distribution wiring (label `rf-distribution-guards`; slot: 分发接线 / 容器审计)

- status: red captured in the same batch (ambient both sides, section-count literals, skill/command pointers, framework map, mirrors, resolver); turns green at T029
- label: `rf-distribution-guards`
- strings covered: [[STR-001]], [[STR-004]]

## Slot 5 — 109 containment (label `rf-109-containment-guards`; slot: 109 包含性)

- status: red captured in the same batch (`test_prompt_adherence_containment`, `test_no_second_evaluation_surface` + their sensitivity legs); turns green at T032
- label: `rf-109-containment-guards`
- strings covered: [[STR-001]]

## Slot 6 — fresh-init (label `rf-fresh-init-guards`; slot: fresh-init)

- status: red captured in the same batch (both legs: install, generator); turns green at T029
- label: `rf-fresh-init-guards`
- strings covered: [[STR-001]], [[STR-002]], [[STR-003]], [[STR-004]]