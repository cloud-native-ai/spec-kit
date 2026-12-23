# Independent Verification — Worker h2（Feature 137-file-spacetime-coordinate）

- **worker**: h2（fresh-context 只读独立验证叶子；不携带分析 worker a3 结论偏见）
- **验证时点**: 2026-12-23
- **待验证 findings**: a3-F001、a3-F002、a3-F003（`test-evidence/analyze/a3-findings.md` 中的 3 条 HIGH）
- **独立复现方式**: 逐文件读取 tasks.md / requirements.md / plan.md、owner 文档（efficiency-model §2、stage-prompts、implement-feature SKILL、verification-log-template）、checker 源码 `scripts/python/closure-acceptance-check.py`，并用 `python3 -B` 只读导入 checker 模块直接调用 `parse_requirements` / `parse_plan` / `runtime_reasons` / `completion_conditions` 机械复现判定路径；对照 135/136 先例。全过程未写任何非本文件路径。

---

## a3-F001

- **Verdict**: confirm
- **Severity_after**: HIGH（未降级）

### Independent_evidence

1. **Owner 两槽位纪律**（`skills/external/sdd-loop-driver/references/efficiency-model.md`）
   - `:87`：每条运行线「**恰好两个槽位**」；`:89-92` 表：`baseline` 时点 = implement 起点（首个任务前），程序 = `run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`；`:94` implement 内 MUST NOT 再运行第二次全量套件。
   - `:96`：「**证据路径拼写（本节唯一 owner）**：两个槽位名单文件的唯一拼写是 `<spec-dir>/baseline-failed.txt` 与 `<spec-dir>/final-failed.txt`」。
   - `:176`：「**禁止借用**：MUST NOT 借定向之名运行全量套件，MUST NOT 把全量槽位降级为定向小集」。
   - `stage-prompts.md:185-188`（implement block）：`before the first task, run exactly one full suite: bash .specify/scripts/bash/run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt` 并写状态脊 E2 baseline 行。
   - `.specify/skills/internal/implement-feature/SKILL.md:207-210`：全量槽位保持 `run-tests.sh --full --names-out` 默认并行；baseline 记录 `--names-out <spec-dir>/baseline-failed.txt`。

2. **137 tasks.md 无任何全量槽位任务行**
   - `grep -nE '^- \[.\] T[0-9]{3}.*--full' .specify/specs/137-file-spacetime-coordinate/tasks.md` 仅 1 行命中：`tasks.md:271`（T050），其文为「never `--full` at this stage」——是禁止而非执行。即全表 60 任务行 **0 行**执行 `--full`。
   - `grep -oE -- '--names-out [^ ]+' tasks.md` 仅两处：`<current>`（GATE-1，`tasks.md:34`）与 `test-evidence/baseline-failed-implement.txt`（T011，`tasks.md:179`）。二者均不等于 owner 唯一拼写 `<spec-dir>/baseline-failed.txt`。
   - `tasks.md:179`（T011）`[blockedBy: T010]`：运行 24 模块定向名单（非全量、带路径过滤器），位于 T004–T010 守卫重写与红跑之后——既不是 implement 起点（首个任务前），也不是全量运行（`efficiency-model.md:87` 定义全量 = 不带路径/测试过滤器）。
   - `tasks.md:160-162` T001–T003 只做测量/条款基线/委托逐字复核；T001 内文要求记录「failure-name baseline path / capture flag / comparison form by pointer: see implement-feature SKILL § Test runs」——按该指针只能是 `<spec-dir>/baseline-failed.txt`，与 T011 的 `test-evidence/baseline-failed-implement.txt` 不同。
   - `tasks.md:34` GATE-1 比较式 `LC_ALL=C comm -13 <baseline> <current>` 的 `<baseline>` owner 指向 implement-feature SKILL § Test runs，因此 `<baseline>` 应从任务表唯一解析，但任务表无槽位行且 T011 路径不匹配。

3. **137 要求遵守 136 两槽位，且 SC-009 允许差异集不含 spec 根 baseline 文件**
   - `requirements.md:207`（FR-017）：「后续 implement 如需全量仅按 136 两槽位约定」；`requirements.md:341`（SC-006）：「后续阶段的定向/全量约定遵守 136 两槽位」；`requirements.md:293`（A-15）同义；`plan.md:27`：「后续全量仅按 136 两槽位约定」；`tasks.md:94` 复述同一约定。
   - `requirements.md:344`（SC-009 ②）允许差异集「规格子树证据类」逐项枚举：`.specify/specs/137-file-spacetime-coordinate/` 下 `requirements.md`、`checklists/`、`test-evidence/`、`notes/`、`checkpoints/`、`journal.md`、`verification.md`、`coverage-baseline.txt`——**不含** `<spec-dir>/baseline-failed.txt`；FR-021（`requirements.md:211`）枚举一致。

4. **先例对照**
   - 136（同两槽位 owner 落地线）`tasks.md:226`（T004）是显式「implement-start full-suite baseline slot (E2)」任务行，命令逐字 `run-tests.sh --full --names-out .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt` 并记状态脊 E2 行；`tasks.md:446` 注明「baseline slot T004 only」。
   - 135 `verification.md:75-80` 实测披露：`baseline-failed.txt` 正因落在 SC-010 封闭枚举之外而被记为 `allowed-delta-outside` 1 条并需要五字段 ladder，`SC-010_unblock` 明写「requirements owner widens the SC-010 ② allowed difference set (spec-root driver baseline slot …)」。即本 finding 指出的路径/范围冲突在 135 已有同型实证。

### Rationale

F001 的每项事实均独立复现：137 是 `execution` 类（checker `parse_requirements` 实测 `flow_class: execution`），按 136 已合入的两槽位纪律与 implement block，implement 首个任务前 MUST 消费 `baseline` 全量槽位并以唯一拼写 `<spec-dir>/baseline-failed.txt` 落名单；但 137 tasks.md 无任何 `--full` 任务行，T011 用「红跑后的 24 模块定向名单」替代，并把名单写到另一拼写 `test-evidence/baseline-failed-implement.txt`。这同时造成两处确定性冲突：① GATE-1 的 `<baseline>`（owner 指针解析到 `<spec-dir>/baseline-failed.txt`）无法从任务表唯一解析，且若按 owner 拼写落盘则落入 SC-009 封闭允许集之外（135 已实证需 ladder）；② 只按任务表执行则 baseline E2 槽位缺失，`audit-test-budget --stage-check implement` 的 `baseline:1` 要求无法满足。属真实跨制品矛盾，维持 HIGH。

---

## a3-F002

- **Verdict**: confirm
- **Severity_after**: HIGH（未降级）

### Independent_evidence

1. **Checker 对 `in-scope` RS 行的硬性要求**
   - `scripts/python/closure-acceptance-check.py:210`：`R_RUNTIME = "runtime-dependency-not-owned"`。
   - `:305`：`JOINT_ACCEPTANCE_KEY_RE = re.compile(r"^(RS-\d{3})_joint_acceptance$")`；`:841-859` `parse_verification` 只收集匹配 `FIELD_RE` 的 `RS-NNN_joint_acceptance=` 行。
   - `:1047-1052`：对 `form == FORM_IN_SCOPE` 的行，`if _blank(row["joint_acceptance"]): problems = True`、`if rs_id not in verification["joint_acceptance"]: problems = True`；`:1077-1078` `if problems: reasons.append(_reason(R_RUNTIME, rs_id))`。

2. **独立机械复现（只读 `python3 -B` 导入 checker）**
   - 对 137 `requirements.md` 调 `parse_requirements` 实测：`runtime_row_count: 7`；`RS-001 form=in-scope`、`RS-002 form=in-scope`、`RS-003 form=in-scope`（三行 `Joint acceptance` 单元格均非空），`RS-004…RS-007 form=signed-contract`；`criteria`: SC-001…SC-005 `final`、SC-006…SC-010 `supporting`；`flow_class: execution`。
   - 以 T057 字面形态构造 verification 字典（SC-001…SC-010 全 `pass`、smoke 三键齐备、`joint_acceptance={}`）调用 `runtime_reasons(...)`，返回恰 3 条：
     `['runtime-dependency-not-owned: RS-001', 'runtime-dependency-not-owned: RS-002', 'runtime-dependency-not-owned: RS-003']`。
   - 若 verdict 要求 `accept` 且 `reasons`/`waived` 为空（T058 `tasks.md:299` 逐字要求），这 3 条阻断理由使 T058 不可能成立。

3. **T057 文本不含 RS/joint_acceptance 字段**
   - `tasks.md:298`（T057）仅要求每 SC 写 `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=` 及三键 smoke 记录（`smoke_command=`、`smoke_exit_code=0`、`smoke_evidence_path=`）。
   - `grep -cE 'joint_acceptance|RS-00[0-9]' .specify/specs/137-file-spacetime-coordinate/tasks.md` = **0**。
   - 模板 `.specify/templates/verification-log-template.md:205-210` 明写「`-- Joint acceptance (one row per in-scope runtime-stack row in requirements.md) --`」并给出 `RS-001_joint_acceptance=[…]`；`:61-65` 与 `:182-191` 明确 `blocked`/`deferred`/`partial` 行 MUST 携带五字段 ladder（`SC-NNN_blocked_at` / `_reduced_measurement` / `_reduced_measurement_run` / `_why_reduced_insufficient` / `_unblock`），T057 的显式键集同样未列这五字段。

4. **先例对照**
   - 136 `tasks.md:350`（T044）逐字要求写 `RS-001…RS-007 joint acceptance rows (RS-NNN_joint_acceptance= with evidence pointers; RS-001…RS-004 in-scope …)` 并「the five ladder fields for any non-pass」；136 `verification.md:146-152` 实测 7 条 RS 行，`:158-167` 有 ladder 先例。
   - 135 `verification.md:90-93` 实测含 RS-001…RS-004 joint acceptance 行，`:75-80` 为非 pass 的 SC-010 写了完整五字段 ladder。
   - 136 与 135 的 verification.md 同时经受 `closure-acceptance-check.py` 判定，说明该两处字段是 checker 强约束，不是可选记录。

### Rationale

RS 部分为**无条件确定性失败**：checker 对 RS-001/002/003 三行 `in-scope` 强制要求 `RS-NNN_joint_acceptance=` 键存在，而 T057 的显式字段清单不含该键，`tasks.md` 全文 0 次提及；按 T057 字面执行后 T058 的 `verdict=accept` + 空 reasons 必然失败（机械复现 3 条 `runtime-dependency-not-owned`）。ladder 部分为条件性触发（仅当 supporting SC 判非 pass；SC-010 存在真实非 pass 风险，见 a3-F007，但本裁决不依赖该条），其键集同样未在 T057 列出，模板明定为强制字段。任务表作为可立即执行的收口规范遗漏强制字段，且 136/135 先例均显式写入，属真实 HIGH 缺陷。

---

## a3-F003

- **Verdict**: confirm
- **Severity_after**: HIGH（未降级）

### Independent_evidence

1. **Checker 判定语义**
   - `scripts/python/closure-acceptance-check.py:803-824` `parse_tasks` 按任务行 checkbox 统计 `{open, in_progress, deferred, closed}`。
   - `:1365-1387` `completion_conditions`：`no_open_rows = tasks["open"] == 0 and tasks["in_progress"] == 0`；其余条件为 status 行齐全、final 路径全 pass、smoke 通过。
   - `:260` `CLAIMED_IMPLEMENTED = ("Implemented", "Ready for Review", "Sealed")`；`:1465-1467`：`if claimed_status in CLAIMED_IMPLEMENTED and not all(conditions.values()): reasons.append(_reason(R_CLAIMED))`，`R_CLAIMED = "status-claims-implemented-but-blocked"`（`:213`）。

2. **独立机械复现（只读 `python3 -B` 调用 checker 函数，137 实际 criteria）**
   - 场景 A（T058 candidate tree C：T059、T060 尚未执行 → `open=2`；`claimed=Planned`）：
     `completion_conditions = {'no_open_rows': False, 'status_row_per_criterion': True, 'every_final_path_pass': True, 'smoke_record_pass': True}`；`R_CLAIMED fires: False`。
     而 `tasks.md:299`（T058）明写要求 confirm `verdict accept` 且括号中列「**no open rows**」——在候选树 C 上 `no_open_rows` 为 False，T058 字面条件不可能满足（T058 自身之外，`blockedBy` 链 `T058 → T059 → T060`（`tasks.md:299-301`）保证 T059/T060 尚未执行）。
   - 场景 B（T059 close-out tree B：翻转两载体为 `Implemented` 后重跑；T060 尚为 `[ ]` → `open=1`；`claimed=Implemented`）：
     `completion_conditions` 含 `no_open_rows: False`；`R_CLAIMED fires: True` → verdict=block，**不可能是 `accept`**。`tasks.md:300`（T059）却要求「re-run … on the close-out tree B (verdict `accept`; …)」。
   - 场景 C（`open=0`、`Implemented`）：`no_open_rows: True`，`R_CLAIMED fires: False`——只有全部任务行闭合（即 T060 已完成）才可能 accept，而 T060 定义在 T059 之后。

3. **T058 缺少 candidate tree C 的提交步骤**
   - `tasks.md:299` 全行仅以「`CLOSURE_READING_COMMIT` = candidate tree C commit」与「`HARD_GATE_END_SHA=<candidate tree C commit>`」引用 C，但没有 `git commit` / `git status --porcelain` 指令：对该行 grep `commit|git status|porcelain` 只命中 `candidate tree C commit` 一处（无提交动作）。
   - 先例 136 `tasks.md:353`（T047）逐字：「with all task rows `[X]` and every implement product final, **commit the candidate close-out tree C (`git status --porcelain` empty) while both carriers still read `Planned`**; run closure-acceptance-check …; write stage-evidence-index …; … in the single implement close-out commit (including payload and identity rows) flip both carriers …」。

4. **T060 位于 close-out B 之后且无 post-B 提交任务**
   - `tasks.md:301`（T060，`[blockedBy: T059]`）：在 T059 之后运行 GATE-1…GATE-6 并把读数写入 `verification.md` § Completion Gate readings——即对 `verification.md` 的最终修改发生在 close-out 树 B 之后，无任务定义 post-B 提交，破坏 B 作为最终证据树的闭合性。
   - 先例：135 `tasks.md:369-370`（T089 载体同步 → T090 Completion Gate 终态复验，之后由 driver/integrator 做 close-out；135 `verification.md:102` 记录 close-out 提交 B 与 identity 行落 close-out，`HARD_GATE_*` 留给 U4）；136 `tasks.md:351-353`（T045 最终 Completion Gate → T046 保护面检查 → T047 close-out C→B）。两条先例均把最终 Completion Gate 置于 close-out 之前。

### Rationale

T058→T059→T060 的执行序与 checker 的 `no_open_rows` / `R_CLAIMED` 语义在两端同时矛盾，且经 checker 函数机械复现：树 C 上 T059/T060 必开放，T058 的「no open rows」确认项不可能为真；树 B 上载体为 `Implemented` 而 T060 开放，`R_CLAIMED` 必触发，T059 要求的 `verdict=accept` 不可能成立（仅全部行闭合才清除 R_CLAIMED，但那时已在 T060 之后）。此外 T058 未定义 candidate tree C 的提交动作（`<candidate tree C commit>` 无落点，与 136 T047 明确提交 C 相反），T060 的最终门禁读数写在 close-out B 之后且无 post-B 提交承载。三项均为可复现的确定性缺陷，维持 HIGH。

---

## 汇总

- **confirm**: 3（a3-F001, a3-F002, a3-F003）
- **downgrade**: 0
- **reject**: 0

## 验证过程说明

- 所有检查器调用均以 `python3 -B` 只读导入 `scripts/python/closure-acceptance-check.py` 进度复现，未写 pyc、未改制品。
- 唯一写面为本文件：`.specify/specs/137-file-spacetime-coordinate/test-evidence/analyze/verify-h2.md`。
