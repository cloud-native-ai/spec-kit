# analyze-r8-a2 findings — 127-deterministic-checklist-gate (round 8, package a2)

- Line: `127-deterministic-checklist-gate` · Run: `r20261216T075306Z-127a` · Package: `analyze-r8-a2`
- Mode: full re-read of the read domain (no inheritance of prior-round conclusions); read-only; no existing file modified
- Read domain (judgment basis): `plan.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `research.md`
- Concurrency reading: `requested=24` · `effective=1` · `effective_reason=single-unit`
- Anomaly line: 未发现异常（本包为只读分析，无就地修复）

## Summary

| Severity | Count | IDs |
|----------|-------|-----|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | 3 | r8-a2-F001, r8-a2-F002, r8-a2-F003 |
| LOW | 2 | r8-a2-F004, r8-a2-F005 |
| Total | 5 | |

## Findings

### r8-a2-F001 — plan Scope/Scope 计数与 EAS/Fact Impact Sweep 不一致（6 vs 7）

- **id**: r8-a2-F001
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `plan.md:66` (Scale/Scope)
- **statement**: plan.md:66 声称「测试面 3 个新模块 + 6 个受钉测试更新」，但 Expected Artifact Set 枚举了 7 条 `pinned-test | modify` 成员，Fact Impact Sweep 也给出 `affected: 7 test files`；同一 plan 内两处以 7 计、一处以 6 计。
- **evidence**（可复算）:
  - `sed -n '225,518p' plan.md | grep -E '^\| .* \| (standard-spec-stage|feature-delivery|pinned-test|lifecycle-target) \|' | awk -F'|' '{gsub(/ /,"",$3); gsub(/ /,"",$4); print $3, $4}' | sort | uniq -c` → `7 pinned-test modify`（行 510–516：test_compile_propagation_order / test_feedback_step_reference_form / test_docs_step_injection / test_review_p1_recheck_waiver / test_expression_compatibility / test_store_layout_migration_us1_us2 / test_store_layout_migration_us3_us6）。
  - `plan.md:546`：`affected: 7 test files / 7 fact entries`，并逐名列出上述 7 个文件。
  - `plan.md:66` 写作 `6 个受钉测试更新`，与 7 冲突。
- **propagation_surface**: `计划 → 任务 / 实现（测试面范围计数）`

### r8-a2-F002 — EP-003 的 Evidence 引用的测量号不支撑前提

- **id**: r8-a2-F002
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `plan.md:681` (Execution Premises, EP-003)
- **statement**: EP-003 的 Evidence 列写 `M-01/M-08：pre-analyze-check.py L99–103 STAGES 三值、L211–216 _DECLARED_STAGES；声明层 driver-gate-roster.yaml stages 同三值`，但 research.md 的 M-01 只记录 validate-requirements/validate-tasks 家族形态，M-08 只记录 run-determination.py 的 ARG_MANIFEST/parser；二者均未记录 `pre-analyze-check.py` 的 STAGES/`_DECLARED_STAGES` 或 `driver-gate-roster.yaml`。前提标为 `verified`，其引用的测量 ID 无法为其作证（域内其余 M 条目也无该前提的测量记录）。
- **evidence**（可复算）:
  - `plan.md:681` 引文如上。
  - `research.md:11–14`（M-01）：`validate-requirements.py`（555 行）/`validate-tasks.py`（704 行）/checklist 校验器缺席；无 pre-analyze-check。
  - `research.md:66–70`（M-08）：`run-determination.py`（1829 行）`ARG_MANIFEST` L103–113、parser L1664–1667、`probe-utils.py` L945/L1037–1044；无 pre-analyze-check。
  - `grep -n 'pre-analyze' research.md` 仅命中 M-20（L158，`declared_dependency_files`）与无关行，无 STAGES 读数。
- **propagation_surface**: `计划 → 任务 / 实现（Execution Premise EP-003 的证据链）`

### r8-a2-F003 — research.md 缺 M-19，与「M-01…M-20」范围声明不符

- **id**: r8-a2-F003
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `research.md:5` / `research.md:153–160`；`plan.md:100` / `plan.md:169` / `plan.md:720`
- **statement**: plan.md 三处（Constitution Check 行 VIII 的 `research.md M-01…M-20`、Project Structure 树注释、Phase 1 Summary 表）及 research.md 头部均声明 research 覆盖 `M-01…M-20`，但 research.md 实际只出现 `M-01…M-18` 与 `M-20`，`M-19` 在整个读域内无任何出现（M-18 → M-20 直接跳号）。声明的证据编号序列在交付文件内不可解析。
- **evidence**（可复算）:
  - `grep -o 'M-[0-9][0-9]' research.md | sort -u` → `M-01 … M-18 M-20`（无 M-19）。
  - `grep -n 'M-19' plan.md data-model.md quickstart.md feature-ref.md research.md` → 无命中。
  - `research.md:153` 为 M-18（Q8），`research.md:158` 为 M-20（Q8）；`plan.md:100`「`research.md` M-01…M-20」、`plan.md:169`「Q1–Q8、M-01…M-20、C-D1…C-D6」、`plan.md:720`「Q1–Q8 + M-01…M-20 + C-D1…C-D6」。
- **propagation_surface**: `计划 → 任务 / 评审（Phase 0 测量索引）`

### r8-a2-F004 — Constitution Check 行 XVI 把「陈旧尺寸注释」误引为 C-D2

- **id**: r8-a2-F004
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `plan.md:108` (Constitution Check, 行 XVI)
- **statement**: 行 XVI 写「plan 实测发现既存 069a 归档路径缺陷（C-D1）与陈旧尺寸注释（C-D2）」，但 research.md 的 C-D2 是「manifest 变更的全量扇出」（与陈旧尺寸注释无关）；陈旧尺寸注释实际登记在 M-10/M-16 与 plan PA8/F7（`F7 — count: 编译面字节上限与陈旧尺寸注释`）。C-D2 指针指向错误对象。
- **evidence**（可复算）:
  - `research.md:168–171`：`C-D2 — manifest 变更的全量扇出`（87 编译单面 + 108 副本 + 60 镜像，总数 255）。
  - `research.md:133–135`（M-16）：列出 `test_feedback_step_reference_form.py` L39 `~2135 B` 陈旧、`test_docs_step_injection.py` L163 `~1777 B` 陈旧，未给 C-D 编号。
  - `plan.md:77`（PA8）与 `plan.md:605–615`（F7）承载陈旧尺寸注释的处置；`plan.md:108` 误标 `（C-D2）`。
- **propagation_surface**: `none`

### r8-a2-F005 — Summary 闭合常量枚举漏列 QUESTION_AUXILIARIES / PREDICATE_LEADERS

- **id**: r8-a2-F005
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `plan.md:22–24` (Summary) vs `plan.md:72` (PA3) + `data-model.md:49–56` (E-7)
- **statement**: Summary 以括号枚举「闭合词汇与阈值」共 9 个常量名（无「等」字，读作闭集），未含 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`；PA3 与 data-model E-7 均将二者列为引擎模块级闭合常量（合计 11 个：4 结构 + 7 lint）。同一 plan 内两套常量清单不一致。
- **evidence**（可复算）:
  - `plan.md:22–24` 列：FORBIDDEN_LEADING、TRACE_MARKERS、MODAL_VERBS、CREDENTIAL_TERMS、CHANNEL_TERMS、QUANTIFIERS、CONDITION_LEADERS、TRACEABILITY_FLOOR_PERCENT、SOFT_CAP_ITEMS（9 项）。
  - `plan.md:72`（PA3）列 11 项（另有 QUESTION_AUXILIARIES、PREDICATE_LEADERS）。
  - `data-model.md:51–53`（E-7 lint 常量）含 `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`。
- **propagation_surface**: `none`

## Recheck notes (verified-consistent items, no finding)

- EAS 闭包：292 成员（standard-spec-stage 13 = 12 create + 1 modify；feature-delivery 267 = 2 create + 265 modify；pinned-test 10 = 3 create + 7 modify；lifecycle-target 2 modify）；无重复成员；27 编译命令模板 + 60 技能面（18 external + 42 internal）= 87；108 per-tool 副本 = 27×4；60 技能镜像与 60 技能面一一对应；非编译源镜像 5 个，镜像合计 65；上述与 plan.md:66 除「6 个受钉测试更新」外一致（见 r8-a2-F001）。
- data-model 计数：E-1…E-15（15）、I-01…I-12（12）、V-01…V-15（15），与 plan.md:170/716 一致；E-12/E-4/E-6 的退出码/status 派生（error > degraded > ok）、五项结构模式检查顺序与 PA2/quickstart S-1 一致。
- feature-ref：FR-001…FR-028（28 行）、SC-001…SC-009（9 行）、共享交付根 10 条、跨特性边界 6 行；FR→条款表 42 条款 C-01…C-42 全覆盖、无越界条款映射；SC 均有证据载体；与 plan 契约分卷范围（engine-interface C-01…C-07 / check-rules C-08…C-16 / lint-rules C-17…C-23 / template-methodology-wiring C-24…C-32 / adjacent-distribution-guard C-33…C-42）一致。
- Decision Tensions：`## Decision Tensions` 紧随 `## Constitution Check`、先于 `## Project Structure`；T-001…T-003 递增唯一，各含 decision/antithesis/binding_constraints(pole_a,pole_b)/discriminating_evidence/expected_sacrifice/revision_trigger，expected_sacrifice 指向 SC-001/SC-002/SC-004 的 Source。
- Constitution Check：26 行（I–XXVI）逐条 Pass，与 plan.md:5/87 声明的 26 条原则一致。
- Mirror Obligations / Quickstart S-3 / research M-12 的读数字面一致（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 140 / shared 140；compile-embeds 87 units zero drift；regen/sync rc 0）。
- Execution Premises EP-001…EP-008 共 8 行、全部 `verified`；除 EP-003 的 M-ID 引用外，EP-001/002/004/005/006/007/008 引用的 M-12/M-04/M-08/M-01/M-02/M-14/M-13/M-11 均在 research.md 有对应内容。
- quickstart：S-1…S-4 命令与 plan PA10/PA4/PA5/PA7、data-model E-12/V-10/V-03/V-09 一致；S-2 三个测试模块路径与 PA1/EAS 一致；S-3 三条 `--check` 命令与 research M-12 一致。
- 证据落点类/范围：plan.md:65/80/122/521、data-model.md:101–106/123–125、feature-ref.md:94/96 的 EvidenceSinkClass（test-evidence/、checkpoints/、checklists/、coverage-baseline.txt、baseline-failed.txt）一致；两者均不在 EAS 逐文件枚举内（已复核 EAS 表无 baseline 文件行）。

## Scope notes

- 域外文件（`requirements.md`、`contracts/`、`tasks.md`、`.specify/features.md`、`.specify/features/127-*.md`、`.specify/constitution.md`、`tests/`、scripts/）未读取、未作为判定依据；本文件所有 finding 仅基于读域五文件的内部证据。以上引用仅作 cross-domain 提示。
- 未修改任何既有文件；未提交、未派发、未写 journal/状态脊。
