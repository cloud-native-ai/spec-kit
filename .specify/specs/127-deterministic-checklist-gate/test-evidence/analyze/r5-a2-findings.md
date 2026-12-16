# analyze-r5-a2 findings — 127-deterministic-checklist-gate

- run: `r20261216T075306Z-127a` / package: `analyze-r5-a2`
- read domain: `.specify/specs/127-deterministic-checklist-gate/{plan.md,data-model.md,quickstart.md,feature-ref.md,research.md}`
- rubric: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- concurrency: requested=24 / effective=1 / effective_reason=single-unit
- 异常行: 未发现异常
- totals: CRITICAL=0 / HIGH=0 / MEDIUM=4 / LOW=5（共 9 条）

---

### r5-a2-F001

- id: r5-a2-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:66`（Scale/Scope）
- statement: Scale/Scope 写“测试面 3 个新模块 + 6 个受钉测试更新”，但 Expected Artifact Set 的 `pinned-test | modify` 行有 7 个文件，Fact Impact Sweep 也自报 `affected: 7 test files`；同一 plan 内规模计数与 EAS/FIS 不一致（3+6=9 vs 3+7=10 个测试面文件）。
- evidence: `grep -c '| pinned-test | modify' plan.md` → 7（行 509–515：`test_compile_propagation_order.py`、`test_feedback_step_reference_form.py`、`test_docs_step_injection.py`、`test_review_p1_recheck_waiver.py`、`test_expression_compatibility.py`、`test_store_layout_migration_us1_us2.py`、`test_store_layout_migration_us3_us6.py`）；`plan.md:545` “`affected: 7 test files / 7 fact entries`”；Source Code 块 `plan.md:198-204` 亦列 7 个 pinned-test。
- propagation_surface: none

### r5-a2-F002

- id: r5-a2-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:22-24`（Summary）对照 `plan.md:72`（PA3）、`data-model.md:49-53`（E-7）、`research.md:57-62`（C-D4）、`research.md:175-176`
- statement: Summary 把“闭合词汇与阈值（…9 个标识符…）为引擎模块级常量唯一定义点”作为枚举口径，但遗漏了 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`；PA3（11 项）、E-7（11 项）与 C-D4 都明定二者为引擎模块级常量，导致同一“唯一定义点”清册出现 9 vs 11 的成员差。
- evidence: `plan.md:22-24` 列 9 个（FORBIDDEN_LEADING、TRACE_MARKERS、MODAL_VERBS、CREDENTIAL_TERMS、CHANNEL_TERMS、QUANTIFIERS、CONDITION_LEADERS、TRACEABILITY_FLOOR_PERCENT、SOFT_CAP_ITEMS）；`plan.md:72` 列 11 个（增 `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`）；`data-model.md:51-53` 在 lint 常量中列二者；`research.md:58-59`、`research.md:175-176` 明定二者为引擎模块级封闭常量。
- propagation_surface: plan → tasks / implementation（引擎闭合常量清单）

### r5-a2-F003

- id: r5-a2-F003
- severity: MEDIUM
- category: coverage gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:555-561`（Fact Impact Sweep F2 标题 vs pattern/command）
- statement: F2 标题范围为“新规则名 / 检查标签 / 闭合常量标识符”，但 pattern/command 仅枚举 14 个 token，遗漏四个闭合常量标识符（`QUANTIFIERS`、`CONDITION_LEADERS`、`QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`，均为 PA3/E-7 声明的引擎模块级常量），也遗漏检查标签 `traceability`、`file-line`（E-4/E-7 五项检查标签中只含 `chk-contiguous`、`forbidden-leading`、`soft-cap`）与告警 label `repo-unresolvable`（E-3/E-4/V-03）；因此“零命中”读数只覆盖已列 token，不能支撑标题声称的闭合常量/检查标签全量扫描。
- evidence: `plan.md:557` pattern 含 14 个 token（3 规则名 + 3 检查标签 + `soft-cap-overflow-undeclared` + 7 常量）；对 `plan.md:72` 的 11 个常量做差集得缺 4 项；对 `data-model.md:54` 的检查标签元组做差集得缺 `traceability`、`file-line`；对 `data-model.md:26-27`/`plan.md:73` 的 `repo-unresolvable` 做差集得缺该项。
- propagation_surface: plan → implementation（Fact Impact Sweep 的 re-pin 判定）

### r5-a2-F004

- id: r5-a2-F004
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:108`（Constitution Check 行 XVI）对照 `research.md:168-171`（C-D2）、`research.md:133-135`（M-16）、`plan.md:77`（PA8）、`plan.md:610-611`（F7）
- statement:  Constitution Check 行 XVI 的 Evidence 把“陈旧尺寸注释”标注为 `C-D2`，但 research.md 中 `C-D2` 是“manifest 变更的全量扇出”；陈旧尺寸注释记录在 M-16、PA8 与 Fact Impact Sweep F7，并无对应 C-D 编号。引用错位。
- evidence: `plan.md:108` 原文“既存 069a 归档路径缺陷（C-D1）与陈旧尺寸注释（C-D2）”；`research.md:168` 标题“C-D2 — manifest 变更的全量扇出”；`research.md:133-135` 记录 `~2135 B`/`~1777 B` 陈旧注释；`plan.md:610-611` F7 给出刷新 re-pin。
- propagation_surface: none

### r5-a2-F005

- id: r5-a2-F005
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:100, plan.md:169, plan.md:719` 对照 `research.md`（M 条目编号）
- statement: plan 三处把 research.md 的测量范围记为 `M-01…M-20`，但 research.md 实际条目为 M-01…M-18 与 M-20（共 19 个），全文件无 `M-19`；测量编号存在缺口，范围描述与实际条目不符。
- evidence: `grep -nE '^- \*\*M-[0-9]{2}' research.md` → M-01…M-18（行 11…153）与 M-20（行 158），无 M-19；`grep -n 'M-19' plan.md data-model.md quickstart.md feature-ref.md research.md` 无命中；`plan.md:100`“`research.md` M-01…M-20”、`plan.md:169`“Q1–Q8、M-01…M-20、C-D1…C-D6”、`plan.md:719`“Q1–Q8 + M-01…M-20 + C-D1…C-D6”。
- propagation_surface: plan.md（Constitution Check 行 VIII / Project Structure / Phase 1 摘要）

### r5-a2-F006

- id: r5-a2-F006
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:680`（Execution Premises EP-003）对照 `research.md:11-14`（M-01）、`research.md:66-70`（M-08）、`research.md:158-160`（M-20）
- statement: EP-003 的 Evidence 标注 “M-01/M-08：`pre-analyze-check.py` L99–103 `STAGES` 三值、L211–216 `_DECLARED_STAGES`；声明层 `driver-gate-roster.yaml` stages 同三值”，但 research.md 的 M-01（校验器家族形态）与 M-08（run-determination manifest/parser）条目均不含 pre-analyze-check、STAGES、driver-gate-roster 的任何事实；research.md 全文仅 M-20 提及 `pre-analyze-check.py` 的 `declared_dependency_files`（无关）。该前提的已验证证据无法从所引锚点复算。
- evidence: `plan.md:680` EP-003 行；“`pre-analyze` in research.md” 只命中 `research.md:158`（M-20 `declared_dependency_files`）；`research.md:11-14` M-01 只列 validate-requirements/validate-tasks 家族与 checklist 校验器缺席；`research.md:66-70` M-08 只列 run-determination/probe-utils。
- propagation_surface: none

### r5-a2-F007

- id: r5-a2-F007
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:71`（PA2）对照 `feature-ref.md:62`（FR-008 行）、`plan.md:716`（契约条款区间）
- statement: PA2 把“四项结构检查”的条款范围写作 `C-08…C-12`，但 feature-ref 的 FR-008 行映射到 `C-04, C-12, C-13, C-16`（其中 C-12/C-13 属 check-rules 的 `file:line` 检查），且 `plan.md:716` 规定 check-rules=C-08…C-16；`C-08…C-12` 既不含 `C-13`，又是 5 个条款号对应 4 项检查，条款号范围不精确。
- evidence: `plan.md:71` “四项结构检查（C-08…C-12）加 soft-cap 检查（C-14…）”；`feature-ref.md:62` “FR-008 | C-04, C-12, C-13, C-16”；`plan.md:716` “check-rules（C-08…C-16）”。
- propagation_surface: none

### r5-a2-F008

- id: r5-a2-F008
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:51`（Fidelity ledger 第 2 条 source_span）对照 `plan.md:716`、`feature-ref.md:65`（FR-011 行）
- statement: Fidelity ledger 的 backlog 377 行 `target_span` 写 “Summary 引擎与结构检查 / C-01…C-18”，但按本 plan 自己的契约分区（engine-interface C-01…C-07、check-rules C-08…C-16），引擎与结构检查仅到 C-16；C-17、C-18 按 feature-ref FR-011 属 lint-rules 条款（scope-predicate-drift/lint），不属于“引擎与结构检查”。条款范围越界 2 条。
- evidence: `plan.md:51` 原文 `target_span`: `Summary 引擎与结构检查 / C-01…C-18`；`plan.md:716` 区间声明；`feature-ref.md:65` “FR-011 | C-17, C-18 | `contracts/lint-rules.contract.md`”。
- propagation_surface: none

### r5-a2-F009

- id: r5-a2-F009
- severity: LOW
- category: coverage gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:606-611`（Fact Impact Sweep F7 pattern/hits）对照 `research.md:78-81`（M-10）
- statement: F7 pattern 为 `'MAX_SECTION_BYTES|2389|2135|1777'`，但本条 hits 自己引用命令面基线 `2008 B`（`~1777 B → ~2028 B（2008 B baseline + 20 B）`），pattern 缺 `2008`（且对另一文件却纳入了当前基线 `2389`）；若测试面存在 `2008` 字面钉值/注释，按所列 command 复算会漏检，sweep 自洽性不完整。
- evidence: `plan.md:606` pattern；`plan.md:611` “（2008 B baseline + 20 B；implement 重测确认）”；`research.md:80-81` M-10 “当前最大命令段 `templates/commands/requirements.md` **2008 B**”；`plan.md:610` 同 pattern 对 feedback 文件使用了 2389 B 基线。
- propagation_surface: plan → implementation（Fact Impact Sweep F7）

---

## 域外提示（cross-domain，非判定依据，未计入 findings）

- F10 的 `:118` 命中理由（`checklist` 在 `FROZEN_COMMANDS` 名单，`plan.md:642`）与所列 pattern `'create-checklist|templates/commands/checklist'` 的关系需读域外测试文件复核；域内无法判定，未计为 finding。
