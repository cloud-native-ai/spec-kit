# analyze r2-a2 findings — 127-deterministic-checklist-gate

- **Line / run / package**: `127-deterministic-checklist-gate` / `r20261216T075306Z-127a` / `analyze-r2-a2`（Round 2，完整重读分析，不继承上一轮结论）
- **Read domain（file-level exclusive）**: `.specify/specs/127-deterministic-checklist-gate/{plan.md, data-model.md, quickstart.md, feature-ref.md, research.md}`
- **Write surface**: this file only（无既有文件被修改）
- **Concurrency reading**: `requested=24` / `effective=1` / `effective_reason=single-unit`
- **Anomaly line**: 未发现异常

## Findings

### r2-a2-F001

- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/plan.md:66`（`Scale/Scope`）↔ `plan.md:505-514`（EAS `pinned-test` 行）↔ `plan.md:544`（Fact Impact Sweep `Reading`）
- **statement**: `Scale/Scope` 写“测试面 3 个新模块 + **6** 个受钉测试更新”，但 EAS 表 `pinned-test | modify` 行共 **7** 个，Fact Impact Sweep 的 `Reading` 自己也是 `affected: 7 test files`。
- **evidence（可复算）**: `grep -nE '^\|.*\| pinned-test \|' plan.md` 得 3 个 `create`（L505-507）+ 7 个 `modify`：`test_compile_propagation_order.py`(L508)、`test_feedback_step_reference_form.py`(L509)、`test_docs_step_injection.py`(L510)、`test_review_p1_recheck_waiver.py`(L511)、`test_expression_compatibility.py`(L512)、`test_store_layout_migration_us1_us2.py`(L513)、`test_store_layout_migration_us3_us6.py`(L514)；`plan.md:544` 列出同样 7 个文件。
- **propagation_surface**: plan → tasks / review 的受钉测试更新清单与变更集计数（少计 1 个受钉测试）

### r2-a2-F002

- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/research.md:5`、`research.md:153-158`；`plan.md:100`（Constitution Check 行 VIII）、`plan.md:169`（Project Structure）、`plan.md:718`（Phase 1 汇总表）
- **statement**: 多处声称 `research.md` 覆盖 `M-01…M-20`，但 `research.md` 实际只有 M-01…M-18 与 M-20 共 19 条，**缺 M-19**。
- **evidence（可复算）**: `grep -oE 'M-[0-9]{2}' research.md | sort -u` 结果不含 `M-19`；`research.md` 最后一个 M-18 块止于 L157，下一条即 L158 的 M-20；`grep -n 'M-19' research.md plan.md` 无命中。范围声明见 `research.md:5`、`plan.md:100/169/718`。
- **propagation_surface**: plan 的 Phase 0 读数证据链 / review 对 `M-01…M-20` 的复算（引用编号不可解析）

### r2-a2-F003

- **severity**: MEDIUM
- **category**: coverage gap
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/plan.md:679`（EP-003 Evidence）↔ `research.md:11-14`（M-01）、`research.md:66-70`（M-08）、`research.md:158`（M-20，唯一提及 pre-analyze-check 处）
- **statement**: EP-003（`status=verified`）的 Evidence 引 `M-01/M-08` 支撑“`pre-analyze-check.py` L99–103 `STAGES` 三值、L211–216 `_DECLARED_STAGES`、`driver-gate-roster.yaml` stages 三值”，但 `research.md` 的 M-01（仅 validate-requirements/validate-tasks 家族）与 M-08（仅 run-determination/probe-utils）均未记录该读数；`research.md` 中 `pre-analyze-check.py` 只在 M-20 以 `declared_dependency_files` 出现，与 `--stage` 花名册无关。该前提在引用证据处不可复算。
- **evidence（可复算）**: `grep -nE 'pre-analyze|roster|_DECLARED|STAGES' research.md` 仅命中 L158（M-20，`declared_dependency_files`）；`sed -n '11,14p;66,70p' research.md` 无 pre-analyze-check 或 roster 事实。
- **propagation_surface**: plan 的 Execution Premises 证据链 → PA10 阶段边界裁定 / tasks 的实现约束（前提证据不可复算）

### r2-a2-F004

- **severity**: LOW
- **category**: coverage gap
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/plan.md:678`（EP-002 Evidence）↔ `research.md:26-29`（M-04）
- **statement**: EP-002 的 Evidence 把 `READER_MARKERS` L44–46、`READER_WINDOW = 40` L48 记在 `M-04` 名下，但 `research.md` M-04 只记录模板 44 行 / 1857 B、meta 块 L3–L7 缺两行、reader 检查 fail 输出；`READER_MARKERS` 仅在 `research.md:44`（约束推论）无行号出现，`READER_WINDOW` 未出现。该段读数在引用证据条目中不可复算。
- **evidence（可复算）**: `sed -n '26,29p' research.md`；`grep -nE 'READER_WINDOW|L44|L48' research.md` 无命中。
- **propagation_surface**: plan 的 Execution Premises 证据链（EP-002 的可复算性）

### r2-a2-F005

- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/data-model.md:34-35`（E-4 CheckResult 语义）↔ `data-model.md:134-135`（V-06）、`data-model.md:25-30`（E-3）
- **statement**: E-4 只给出 `count == 0 → pass`、存在该 label 的 error finding → `fail`、`file-line` 不可解析默认仓库根 → `degraded`；未定义 **`count > 0` 且仅 warning finding（非 degraded）** 时 `status`（域仅 `pass`/`fail`/`degraded`）取值。V-06 的“每 item 无追溯元素 → warning finding”在追溯率达标、无悬空锚时正好产生该状态（如 `traceability` 检查 count≥1 warning、0 error）。
- **evidence（可复算）**: `sed -n '32,36p' data-model.md`（E-4 三条规则无覆盖该情形）；`sed -n '134,135p' data-model.md`（V-06 warning）；`sed -n '25,30p' data-model.md`（E-3 warning finding 存在）。
- **propagation_surface**: contracts（check-rules / engine-interface 的 `checks[].status` 语义）/ `tests/contract/test_checklist_validator.py` / 实现

### r2-a2-F006

- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/plan.md:554-560`（Fact Impact Sweep F2 pattern/command）↔ `plan.md:72`（PA3）、`data-model.md:52-55`（E-7）、`research.md:57-62`（C-D4）
- **statement**: F2 标题为“新规则名 / 检查标签 / 闭合常量标识符”，但 pattern 只列 7 个常量（`TRACEABILITY_FLOOR_PERCENT`、`SOFT_CAP_ITEMS`、`FORBIDDEN_LEADING`、`TRACE_MARKERS`、`MODAL_VERBS`、`CREDENTIAL_TERMS`、`CHANNEL_TERMS`），遗漏同为引擎模块级闭合常量的 `QUANTIFIERS`、`CONDITION_LEADERS`、`QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`（PA3/E-7/C-D4 均列为唯一定义常量）；检查标签也只扫描 `chk-contiguous`/`forbidden-leading`，未列 `traceability`/`file-line`/`repo-unresolvable`。
- **evidence（可复算）**: 比对 `sed -n '556,558p' plan.md` 的 pattern 字面量与 `sed -n '72p' plan.md` / `sed -n '52,55p' data-model.md` 的 11 常量集合（缺 4 个）。
- **propagation_surface**: plan → tasks / implement 的既有钉值测试复核（若 `tests/` 存在上述常量断言，扫描面漏报）

### r2-a2-F007

- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/plan.md:22-24`（Summary 闭合词汇枚举）↔ `plan.md:72`（PA3）、`data-model.md:52-55`（E-7）
- **statement**: Summary 括号内枚举“闭合词汇与阈值”9 个常量，遗漏 PA3/E-7 同样钉为引擎模块级常量的 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`（未加“等”字，读作完整枚举）。
- **evidence（可复算）**: `sed -n '22,24p' plan.md` 常量名集合（9 个）vs `sed -n '72p' plan.md` / `sed -n '52,55p' data-model.md`（11 个）；差集恰为 `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`。
- **propagation_surface**: none（权威定义在 PA3/E-7，Summary 仅为叙述性枚举）

### r2-a2-F008

- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/plan.md:108`（Constitution Check 行 XVI Evidence）↔ `research.md:168`（C-D2）
- **statement**: 行 XVI 写“陈旧尺寸注释（C-D2）”，但 `research.md` 中 `C-D2` 是“manifest 变更的全量扇出”，并非陈旧尺寸注释；陈旧尺寸注释记录于 `research.md` M-10/M-16、`plan.md` F7（L603-613）与 PA8（L77），无对应 C-D 编号。该交叉引用指向错误对象。
- **evidence（可复算）**: `sed -n '108p' plan.md`；`sed -n '168p' research.md`（C-D2 标题）；`grep -n '陈旧尺寸注释' plan.md research.md` 仅命中 plan.md:108、plan.md:609-610 邻近注释与 `plan.md:77`。
- **propagation_surface**: none（Constitution Check 证据列引用）

### r2-a2-F009

- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/quickstart.md:14,18` ↔ `plan.md:32`、`plan.md:519`
- **statement**: Quickstart S-1 的流程落点省略 `<spec-dir>/` 前缀：step 2 写 `--json` 载荷写入 `test-evidence/checklist-validator-<stem>.json`，而 plan 写 `<spec-dir>/test-evidence/checklist-validator-<stem>.json`；step 1 的 `checklists/<domain>.md` 同样未标明 spec 目录基准（证据落点类钉为 `.specify/specs/127-deterministic-checklist-gate/checklists/`）。两处相对基准与 plan 不一致，落到仓库根会落到错误位置。
- **evidence（可复算）**: `sed -n '14p;18p' quickstart.md` vs `sed -n '32p' plan.md` 与 `sed -n '519p' plan.md`（evidence-sink class 全路径谓词）。
- **propagation_surface**: quickstart → implement 的产物落点（`test-evidence/checklist-validator-*.json`、`checklists/*.md` 路径）

## Summary

| Severity | Count | IDs |
|----------|-------|-----|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | 5 | F001, F002, F003, F005, F006 |
| LOW | 4 | F004, F007, F008, F009 |
| **Total** | **9** | |

- **按严重级条数**: C=0 / H=0 / M=5 / L=4
- **Fast-fail 异常行**: 未发现异常

## Cross-domain notes（未作判定依据）

- 宪法正文、`requirements.md`、`contracts/`、`tasks.md`、`test-evidence/*`、`checklists/*` 均在读域之外，未读、未据以判定；涉及 FR/SC/条款正文、registry 记录与实测原始读数的引用均按 `cross-domain` 标注，未验证。
- plan 行 VIII 的 `M-01…M-20`、EP-002/EP-003 的 M 引用、行 XVI 的 `C-D2` 判定均只基于读域内 `research.md` 的实际条目内容。
