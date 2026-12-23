# Analysis Findings — Worker a3（Feature 137-file-spacetime-coordinate）

- **worker**: a3（只读分析叶子；读域：tasks ↔ contracts ↔ requirements ↔ feature-ref 覆盖 / 依赖 / 范围）
- **读域**: `tasks.md`（60 任务）、`contracts/`（3 文件 52 条款 C-01…C-52）、`requirements.md`（22 FR / 10 SC）、`feature-ref.md`（§4/§5 映射、§7 overlap 裁决）、`plan.md`（EAS / Fact Impact Sweep / Execution Premises / Inherited Blockers）、`coverage-baseline.txt`、`test-evidence/coverage-accounting.txt`、`test-evidence/plan-derived-coverage.txt`、`test-evidence/fact-impact-sweep.txt`、`test-evidence/overlap-plan.json`、`test-evidence/eas-snapshot-a7e29a69f.txt`、`test-evidence/dirty-file-baseline.txt`；权威参照：`.specify/shared/guidelines/{one-source-of-truth,closed-set-claims,bilingual-expression,acceptance-hardening}.md`、`skills/external/sdd-loop-driver/references/efficiency-model.md` §2 / `stage-prompts.md`、`.specify/skills/internal/implement-feature/SKILL.md` § Test runs、`.specify/templates/verification-log-template.md`、`scripts/python/closure-acceptance-check.py`、brief `brief-requirements.md`。
- **分析时点**: 2026-12-23
- **扫描范围摘要**: 60 任务行逐行解析（blockedBy / green / 承载 / 阶段标签）；52 条款 `[green:]` 认领统计（52/52 唯一、按契约升序）；依赖图（无未知引用、无环、无自依赖）；EAS 27 成员 + Fact Impact Sweep affected 6 pinned-test 对照 33 行 Plan-Derived Coverage；FR/SC 条款尾标与特征引用 22/10 映射逐条比对；overlap-plan.json 35 条（same-path 23 / nested-path 12，26 specs）逐条对照 feature-ref §7.1；Fact Impact Sweep F-1…F-9 命中计数复算；闭环任务 T058–T060 与 `closure-acceptance-check.py` 条件、`efficiency-model.md` 两槽位/调用约定、`implement-feature` SKILL 基线约定、135/136 先例逐项核对。

---

### a3-F001

- **Severity**: HIGH
- **Location**: `tasks.md:156-162`（Phase 1 T001–T003）、`tasks.md:179`（T011）、`tasks.md:34`（GATE-1）；对照 `skills/external/sdd-loop-driver/references/efficiency-model.md:83-96`、`skills/external/sdd-loop-driver/references/stage-prompts.md:185-188`、`.specify/skills/internal/implement-feature/SKILL.md:208-209`、`requirements.md:207` / `requirements.md:341` / `requirements.md:344`
- **Evidence**:
  - `efficiency-model.md:87-92`：「每条运行线**恰好两个槽位**……`baseline` | implement 起点（首个任务前） | `run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`」；`efficiency-model.md:96` 规定唯一拼写 `<spec-dir>/baseline-failed.txt` 与 `<spec-dir>/final-failed.txt`。
  - `stage-prompts.md:185-188`：「TEST BUDGET: before the first task, run exactly one full suite: `bash .specify/scripts/bash/run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`」并写 E2 baseline 行。
  - `tasks.md` 全文无任何任务行执行 `--full`（`grep -n -- '--full' tasks.md` 仅命中前置说明/预算引用，任务行无）；T001–T003 只做测量/coverage 基线/Input 复核；T011（`tasks.md:179`）是在 T010 红跑之后运行的定向 24 模块名单基线，命令为 `run-tests.sh <24 modules> --names-out .specify/specs/137-file-spacetime-coordinate/test-evidence/baseline-failed-implement.txt`，不是 implement 起点全量 baseline 槽位，且路径拼写既不是 `<spec-dir>/baseline-failed.txt`，也不在 `requirements.md:344` SC-009 允许差异集的规格子树枚举（`requirements.md`、`checklists/`、`test-evidence/`、`notes/`、`checkpoints/`、`journal.md`、`verification.md`、`coverage-baseline.txt`）之内。
  - `requirements.md:341` SC-006 与 `requirements.md:207` FR-017 明确 137 为 `execution` 类并要求后续 implement 按 136 两槽位约定；`tasks.md:6` / `tasks.md:94` 也复述该约定，但任务表未落任何全量 baseline 槽位行。
- **Description**: 137 是 execution 类运行线，按 136 已合入的两槽位纪律，implement 首个任务前 MUST 消费 `baseline` 全量槽位（`--full --names-out <spec-dir>/baseline-failed.txt`，并写状态脊 E2 行）。当前任务表完全没有该槽位任务；T011 用定向 24 模块名单替代，既不能满足全量槽位/审计要求（`stage-check implement` 需要 baseline:1），又使用非唯一拼写的 `test-evidence/baseline-failed-implement.txt`；GATE-1 的 `<baseline>` 又声明 owner 为 implement-feature SKILL § Test runs（该 owner 指向 `<spec-dir>/baseline-failed.txt`），导致 GATE-1 的 baseline 路径无法从任务表唯一解析。同时，若按 owner 拼写把 baseline 写到 `<spec-dir>/baseline-failed.txt`，该路径又落在 SC-009 允许差异集枚举之外，形成跨制品冲突。
- **Recommendation**: 在 Phase 1 增加/改造一个「implement 起点 baseline 槽位」任务行（位于首个任务/任何写操作之前，命令 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/137-file-spacetime-coordinate/baseline-failed.txt`，并记录 E2 行）；将 T011 明确为额外的定向名单基线或删除重复职责，并使 GATE-1 的 `<baseline>` 解析到 owner 唯一拼写；在同一修复中把 `<spec-dir>/baseline-failed.txt` 纳入 SC-009 允许差异集（或与 `requirements.md` SC-009 具名类别对齐），消除路径/范围冲突。

---

### a3-F002

- **Severity**: HIGH
- **Location**: `tasks.md:298`（T057）；对照 `scripts/python/closure-acceptance-check.py:236-238`、`:976-996`、`:1047-1052`、`:305`、`.specify/templates/verification-log-template.md:61-65` / `:210`、`tasks.md:298` vs `.specify/specs/136-sdd-loop-efficiency/tasks.md:350`、`.specify/specs/135-path-time-positioning/verification.md:90-93`、`.specify/specs/136-sdd-loop-efficiency/verification.md:146-152`
- **Evidence**:
  - `requirements.md:302-310` 定义 RS-001…RS-003 为 `in-scope` 行；`closure-acceptance-check.py:1047-1052` 对每个 `in-scope` 运行时行检查 `rs_id not in verification["joint_acceptance"]`，缺失即产生 `runtime-dependency-not-owned: RS-NNN` 阻断理由（`R_RUNTIME = "runtime-dependency-not-owned"`，`:210`）。
  - 解析该字典的键格式为 `JOINT_ACCEPTANCE_KEY_RE = ^(RS-\d{3})_joint_acceptance$`（`:305`、`:857`）。
  - T057 全文只要求写 `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=` 与 smoke 三键记录，未提及任何 `RS-NNN_joint_acceptance=` 行；`grep -nE 'RS-|joint_acceptance' tasks.md` 无命中。136 T044（`.specify/specs/136-sdd-loop-efficiency/tasks.md:350`）与 135 证据（135 verification:90-93、136 verification:146-152）均显式落 RS joint acceptance 行。
  - 另：`closure-acceptance-check.py:976-996` 对任一 supporting 路径 `blocked`/`deferred`/`partial` 状态要求五字段 ladder（`LADDER_FIELDS`，模板 `:61-65` / `:186-190`），缺失产生 `blocked-without-measurement-ladder`；T057 同样未写入这五字段，而支持性 SC（至少 SC-010，见 a3-F007）存在非 pass 风险。
- **Description**: T057 的 verification.md 字段清单不完整。按 T057 字面执行后，candidate tree C 的 `closure-acceptance-check.py` 将因 RS-001/RS-002/RS-003 缺少 `RS-NNN_joint_acceptance=` 行至少产生 3 条 `runtime-dependency-not-owned` 阻断理由，T058 不可能得到 `verdict=accept` 与空 `reasons`；若支持性 SC 判非 pass，又会因缺少五字段 ladder 被 `ladder_reasons` 阻断。136/135 先例均已包含这两类字段。
- **Recommendation**: 在 T057 中显式列出：`RS-001…RS-007_joint_acceptance=`（至少覆盖 RS-001…RS-003 的 in-scope 行，按模板写 pass/fail/partial/blocked/deferred/unknown 并附证据指针），以及任一非 pass supporting SC 的五个 ladder 字段（`SC-NNN_blocked_at`、`_reduced_measurement`、`_reduced_measurement_run`、`_why_reduced_insufficient`、`_unblock`）；与 136 T044 对齐。

---

### a3-F003

- **Severity**: HIGH
- **Location**: `tasks.md:299-301`（T058/T059/T060）；对照 `scripts/python/closure-acceptance-check.py:1369-1373`（`no_open_rows`）、`:1466-1467`（`R_CLAIMED`）、`:800-810`（open 行计数）、`.specify/specs/135-path-time-positioning/tasks.md:370`、`.specify/specs/136-sdd-loop-efficiency/tasks.md:345-353`
- **Evidence**:
  - `closure-acceptance-check.py:1372`：`no_open_rows = tasks["open"] == 0 and tasks["in_progress"] == 0`；`:1466-1467`：当 `claimed_status in CLAIMED_IMPLEMENTED` 且 `completion_conditions` 任一为假时追加 `R_CLAIMED` 阻断理由。
  - T058（`tasks.md:299`）要求 candidate tree C 上 `verdict=accept` 且括号列出「no open rows」；T059（`tasks.md:300`）要求翻转两载体 `Planned → Implemented` 后在 close-out tree B 复跑 `closure-acceptance-check.py` 得 `verdict=accept`；T060（`tasks.md:301`）位于 T059 之后，才运行 GATE-1…GATE-6 并写 `verification.md` 的 Completion Gate readings。
  - 在 T059 时 T060 行必然尚未执行（仍为 `[ ]`），若 T059 翻转两载体为 `Implemented` 后复跑 checker，`no_open_rows=false` → `completion_conditions` 不满足 → `R_CLAIMED` → 不可能是 `accept`。在 T058 时 T059、T060 行同样未执行，无法满足 T058 括号中的「no open rows」。T058 还要求把 `<candidate tree C commit>` 写入 `CLOSURE_READING_COMMIT` / `HARD_GATE_END_SHA`，但未写明先提交 candidate tree C（对比 136 T047 明确「commit the candidate close-out tree C … `git status --porcelain` empty while both carriers still read Planned」）。
  - 135/136 先例把最终 Completion Gate 放在 close-out 之前：135 T090（line 370）在 carrier sync T089 之后、driver/integrator close-out 之前；136 T045（line 351）在 T047 close-out 之前。137 的顺序相反，且 T060 在 close-out B 之后修改 `verification.md`，其最终 gate readings 不在 close-out B 内，也没有任务定义 post-B 提交。
- **Description**: close-out 任务顺序与 `closure-acceptance-check.py` 的两个状态条件相互矛盾：candidate tree C 期望无 open rows 但 T059/T060 尚未执行；close-out B 以 `Implemented` 身份复跑时 open rows 会触发 `R_CLAIMED` 阻断；T060 的最终门禁读数落在 close-out 之后，破坏 close-out B 作为最终证据树的完整性与 `HARD_GATE` 边界。T058 还缺少 candidate C 的提交步骤，使 `<candidate tree C commit>` 无法在提交前确定。
- **Recommendation**: 按 135/136 先例把 T060（Completion Gate final re-validation）移到 T058 之前（至少在任何 closure verdict 之前），确保所有 60 行 `[X]` 后提交 candidate tree C（T058 显式写明 commit C 及 `git status --porcelain` empty）；T059 作为唯一 close-out B 提交承载 `Planned → Implemented` 翻转、payload/identity 与 close-out receipt；若 driver U4 需要把 `HARD_GATE_END_SHA` 重写为 B，按 135 先例把该 record-line 提交明确列为 close-out 后动作，不修改已完成树语义。

---

### a3-F004

- **Severity**: MEDIUM
- **Location**: `tasks.md:246`（T036）、`:263`（T042）、`:264`（T043）、`:267`（T046）、`:268`（T047）、`:271`（T050），并传递影响 `:272`（T051）及 `:284-301` 的 T052–T060
- **Evidence**:
  - 本任务图无环、无未知引用（已用脚本验证 60 行 60 唯一 ID、无 cycle、所有 blockedBy 目标存在）；但按「生产者→消费者」核对，以下验证任务消费了不在其 `[blockedBy:]` 传递闭包内的修改任务：
    - T036（`tasks.md:246`，扫描 owner 全文对 `anchor_kinds`/`anchor-unresolvable`/`content-mismatch`/`content_identity` 零命中）缺少 **T021**；旧 owner 第 5 章（lines 99-112）含这些 token，T021（`tasks.md:209`）才重写该章。
    - T042（`tasks.md:263`，断言 owner 11 个固定 H2 章序与单定义点）缺少 **T014、T021、T023**；其中第 5 章标题由 T021 改为 `## File-Level Scope and Removed Dimensions(文件级范围与已移除维度)`（T018 改第 4 章、T028 改第 7 章已在闭包内，但链 T041→T040→…→T028→T026→…→T018 不经过 T014/T021/T023）。
    - T043（`tasks.md:264`，断言 owner/glossary/framework-map 字面术语）缺少 **T015、T016**；T015（`tasks.md:192`）更新 glossary、T016（`tasks.md:193`）更新 framework-map 三行，而 T043 闭包沿 T042→T041→…→T013 不含这两个分支任务。
    - T046（`tasks.md:267`，grep glossary 新词条）缺少 **T015**。
    - T047（`tasks.md:268`，断言 framework-map 三行）缺少 **T016**。
    - T050（`tasks.md:271`，运行全部 6 个守卫模块）缺少 **T014、T015、T016、T021、T023**；6 守卫中的 owner/wiring 模块检查最终 owner 11 章、glossary 与 framework-map。
    - T052–T060 经 T051/T050 链继承上述缺口（例如 T053 `tasks.md:285` 校验 framework-map 镜像需要 T016）。
- **Description**: 依赖图的 `[blockedBy:]` 传递闭包不完整。当前文档以行序串行执行，因此正常顺序执行可掩盖缺口；但任何只按 `[blockedBy:]` 判定就绪的调度器（尤其并行/工作包派发）可以在 T015/T016/T021/T014/T023 之前启动 T036/T042/T043/T046/T047/T050 等验证行，导致它们对尚未完成的产物判红。该问题与 135 线曾修复的 `a3-F001 blockedBy 传递闭包补齐` 同类。
- **Recommendation**: 补齐显式依赖边，至少：T036 加 T021；T042 加 T014/T021/T023；T043 加 T015/T016；T046 加 T015；T047 加 T016；T050 加 T014/T015/T016/T021/T023（或把 owner 文档串行写链 T014→T018→T021→T023→T028 显式化，使下游自动传递闭合），然后重算闭包确认无缺口。现有冗余边（如 T017 的 T014/T015/T016 已由 T013 传递覆盖、T023 的 T021 已由 T019 链覆盖）不影响无环性，可保留。

---

### a3-F005

- **Severity**: MEDIUM
- **Location**: `tasks.md:270`（T049 drill 1）对照 `tasks.md:173`（T005）、`tests/contract/test_path_time_positioning_grammar.py:221-287` / `:445-512`
- **Evidence**:
  - T005（`tasks.md:173`）把重写后的语法节点映射写为：`test_anchor_syntax_invalid_locator_cases` → selector/legacy rejection；并把 legacy `<40hex>:<path>` / selector 形态拒绝列为该节点的语义。
  - T049 drill 1（`tasks.md:270`）写：放松前缀检查以接受旧格式 `<40hex>:<path>`，然后对 `tests/contract/test_path_time_positioning_grammar.py::test_canonical_form_and_segmentation` 跑红并捕获具名失败；drill 2 则正确地对 `test_anchor_syntax_invalid_locator_cases` 注入 selector 接受。
  - 现有旧协议 `test_canonical_form_and_segmentation`（lines 221-287）验证规范形态/切分错误（如 `no-colon-here` / `empty temporal component` / `empty path component`），不包含「旧格式被拒」断言；旧「锚点语法非法」节点在 lines 445-512。若 T005 按该映射重写，drill 1 改接受旧格式后 `test_canonical_form_and_segmentation` 不会转红，C-48/FR-017 要求的具名变异演练将拿不到红读数。
- **Description**: 变异演练 1 的具名目标节点与 T005 分配 legacy rejection 的节点不一致，存在「变异后目标守卫仍绿、无法捕获具名红失败」的确定性风险；T049 要求记录具名红失败，失败将阻塞 C-48 的 `[green:]` 认领与 SC-002/SC-005/SC-006 证据。
- **Recommendation**: 将 T049 drill 1 的目标改为 `test_anchor_syntax_invalid_locator_cases`（与 drill 2 同节点，或明确拆分 legacy/selector 断言到两个具名节点并在 T005/T049 同步）；若坚持用 `test_canonical_form_and_segmentation`，则须在 T005 明确要求该节点断言 legacy `<40hex>:<path>` 的 `missing scheme prefix 'file://'` 拒绝。

---

### a3-F006

- **Severity**: MEDIUM
- **Location**: `tasks.md:299-300`（T058/T059）；对照 `skills/external/sdd-loop-driver/references/stage-prompts.md:105`（阶段增补读数（115）(1)(6)）、`tests/contract/test_closure_hard_gate.py:22-44` / `:861-874` / `:305-312`
- **Evidence**:
  - `stage-prompts.md:105` 要求 `CLOSURE_READING_COMMIT` 等于被校验收尾提交的第一父提交（`git rev-parse <收尾提交>^`），并要求 U4 在收尾提交后把 `HARD_GATE_END_SHA` 重写为该提交本身、再运行 `tests/contract/test_closure_hard_gate.py`；U4 复跑判定的证据通道 MUST NOT 覆盖执行侧 `closure-verdict.json`（用独立路径或 stdout）。
  - `tests/contract/test_closure_hard_gate.py:23` 硬编码 `SPEC = ROOT / ".specify" / "specs" / "115-closure-hard-gate"`；`:31` `CARRIERS`、`:42` `VERIFICATION`、`:43` `MEASUREMENTS`、`:861-874` 的 `end^ == CLOSURE_READING_COMMIT` 与 close-out 提交文件断言全部读取 115 的制品。该测试不会读取 137 的 `verification.md` 的 `HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA`，也不能证明 137 的 `B^ == C`。
  - T059（`tasks.md:300`）写「re-run … on the close-out tree B (verdict `accept`; payload/reading identity updated)」再「rewrite `HARD_GATE_END_SHA` to the close-out commit B … re-run `tests/contract/test_closure_hard_gate.py` on `base..end`, confirm `B^ == C`」。其中「reading identity updated」若更新为 B，将与 U4 要求的 `CLOSURE_READING_COMMIT == B^ == C` 冲突；且未写明重写 END 行后的 record-line 提交如何承载（135 先例为 close-out B 之后的独立提交 `646dc1a8a`）。
- **Description**: close-out 身份语义与所引守卫的适用域不一致：`CLOSURE_READING_COMMIT` 必须保持为 candidate C（`B^`），payload 不应被覆盖（U4 要求独立复跑通道）；TS 引用的 `test_closure_hard_gate.py` 是 115 特性自守卫，误述为可确认 137 的 `B^ == C` 会制造虚假验证覆盖；重写 `HARD_GATE_END_SHA` 的 post-B 提交也未在任务中具名。
- **Recommendation**: 在 T059 中明确：`CLOSURE_READING_COMMIT=C`（= `B^`）保持不变；执行侧 `closure-verdict.json` 不被复跑覆盖，复跑输出到独立路径（如 `test-evidence/closure-verdict-rerun.json`）；用显式 `git rev-parse B^` 与 `closure-acceptance-check.py` 复跑结果确认 `B^ == C`；`test_closure_hard_gate.py` 仅作既有 115 回归守卫运行并如实记读数；补写 END 行重写所需的 post-B record-line 提交动作。

---

### a3-F007

- **Severity**: MEDIUM
- **Location**: `requirements.md:345`（SC-010）；对照 `.specify/features.md:146`（137 行 `Status: Planned`）、`.specify/features/137-file-spacetime-coordinate.md:6`（`**Status**: Planned`）、`tasks.md:6` / `:287` / `:300`、`feature-ref.md:112`、`tasks.md:298`（T057）
- **Evidence**:
  - `requirements.md:345` SC-010 逐字要求：`.specify/features.md` 含 137 行且 `Status: Draft`、详情 `**Status**: Draft`、`**Total Features**` 130、135/136 未变、`requirements.md` 的 `Related Feature` 等，并写「本阶段未创建/修改任何 plan-owned 文件」；`**Path**: supporting`。
  - 当前两载体已由 plan 阶段同趟 `Draft → Planned`（`.specify/features.md:146`、detail `:6`），tasks.md 开头也记 `Status: Planned`；T059 还将 `Planned → Implemented`。因此 SC-010 中 `Status: Draft` 与「本阶段未创建/修改任何 plan-owned 文件」在 tasks/implement 树均不可能字面成立。
  - T057 要求为 SC-001…SC-010 写 `SC-NNN_status=`/`value`/`note` 块，使 SC-010 必须被计量；T057 未说明将其按历史 requirements 阶段读数记 pass，也未提供非 pass 所需 ladder 字段（见 a3-F002）；`feature-ref.md:79` 把 SC-010 证据指向 `test-evidence/plan-gates.txt` + 两载体字段读取 + registry 测试，但 `plan-gates.txt` 是 plan 阶段读数，无 137 的 Draft 状态行。
- **Description**: SC-010 是按 requirements 阶段时点书写的阶段性快照（Draft + 未修改 plan-owned），与 plan/tasks/implement 生命周期演进（Draft→Planned→Implemented）发生语义漂移。若在 implement 按字面判定，SC-010 只能判非 pass（进而需要 ladder 字段）；若标 pass 则与当前载体状态矛盾；证据指针也不提供可复算的当前读数。
- **Recommendation**: 在 requirements 修复中把 SC-010 的 Draft/阶段边界表述改为「requirements 阶段历史读数（Draft）+ 当前生命周期一致性（Planned/Implemented、Total Features 130、135/136 不变）」的可判定表述，或明确 SC-010 只需引用 requirements 阶段已记录证据；同步 T057 的 SC-010 判定口径与证据路径（含非 pass 时 ladder 字段）。

---

### a3-F008

- **Severity**: MEDIUM
- **Location**: `tasks.md:34`（GATE-1）、`:178`（T010）、`:179`（T011）、`:194`（T017）、`:210`（T022）、`:226`（T027）、`:247`（T037）、`:263`（T042）、`:264`（T043）、`:266`（T045）、`:268`（T047）、`:269`（T048）、`:270`（T049）、`:272`（T051）、`:298`（T057）；对照 `skills/external/sdd-loop-driver/references/efficiency-model.md:172-173`、`.specify/skills/internal/implement-feature/SKILL.md:207`、`requirements.md:207`（FR-017）、`contracts/declaration-and-wiring.contract.md:34`（C-49）、`plan.md:27`
- **Evidence**:
  - `efficiency-model.md:172-173`（§2.9 唯一 owner）：「单测/单文件：单个测试节点或单测文件选择 MUST 经唯一入口 … 携带 `--serial`」「一般定向小集：多个文件的定向小集 MUST 携带 `--workers 4`」；`implement-feature/SKILL.md:207`、`requirements.md:207` FR-017、C-49 同文。
  - 任务行中只有 T050 明确携带 `--workers 4`（并注明 single node/file uses `--serial`）；其余 run-tests 行均未携带约定标志：T010（6 文件）、T011（24 文件）、GATE-1（24 文件）缺 `--workers 4`；T017（2 节点）、T022（4 节点跨 4 文件）、T027（grammar 全文件 + 4 个 engine 节点）、T037（单文件）、T042（2 节点）、T043（3 节点跨 3 文件）、T045（3 节点）、T047（1 节点）、T048（4 节点）、T049（2 个单节点 drill）、T051（3 文件）、T057（单文件 smoke）缺 `--serial` 或 `--workers 4`。
  - `run-tests.sh` 缺省为并行 `-n <effective> --dist load`（脚本头注释 lines 10-14、80-140），因此单节点/单文件命令按字面运行会拉起自动并行池，违背 §2.9 的 MUST 调用形态；`SC-006` 与 C-49 也把该调用约定列为可判定要求。
- **Description**: 任务行内给出的测试命令未落实 §2.9/FR-017/C-49 的 `--serial` / `--workers 4` MUST 约定，实现者按字面执行会以默认并行方式运行单节点/小集；这既是契约/需求语义不一致，也会使 SC-006/RS-003 的调用约定证据与任务命令不符。
- **Recommendation**: 为每个 run-tests 行补齐约定标志（单节点/单文件 `--serial`；多文件小集 `--workers 4`；T010/T011/GATE-1/T051/T057 均按此判定），或在每行写明「按 `efficiency-model.md` §2.9 约定携带标志」并给出精确命令；保持 T050 的 `--workers 4` 写法作为样板。

---

### a3-F009

- **Severity**: MEDIUM
- **Location**: `tasks.md:286`（T054）对照 `tasks.md:287`（T055）、`:297`（T056）、`:298`（T057）、`:299`（T058）、`:300`（T059）、`:301`（T060）、`:27`（DoD-9）
- **Evidence**:
  - T054（`tasks.md:286`）在 T053 后立即执行范围闭合：把相对 feature base 的变更集归类到 SC-009 允许差异集并「confirm the outside path count is 0」，结果写入 `test-evidence/scope-closure.txt`。
  - 其后的任务仍会新增/修改路径：T055 更新 `.specify/features/137-file-spacetime-coordinate.md` 与 `.specify/features.md`；T056 写入 `notes/quickstart-run.md` 与临时证据；T057 写入 `verification.md` 与 `test-evidence/smoke-2026-12-23.txt`；T058 写入 `test-evidence/closure-verdict.json`、`test-evidence/stage-evidence-index.md` 并修改 `verification.md`；T059 翻转两载体、写 close-out receipt；T060 再写 `verification.md` Completion Gate readings。
  - 后续没有任何任务重新运行 T054 的变更集归类或更新 `scope-closure.txt`；T060 的 GATE-1…GATE-6 中也不含范围闭合读数；`DoD-9`（`tasks.md:27`）却以「范围闭合…允许集外路径数 0」作为最终状态。
- **Description**: 范围闭合读数取自中间树而非最终交付树，T055–T060 新增的文件未被实际归类与清零校验；若后续任务意外引入允许集外路径，现有任务序列无法发现。虽然这些文件按设计属于规格子树证据/生命周期目标/测试证据允许类，但闭包声明缺少最终树的可复算读数。
- **Recommendation**: 将 T054 的范围闭合归类移到 T059/T060 之后（或在 T060 增加「final scope-closure re-measurement」步骤），以最终树重算 `git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard` 并更新 `test-evidence/scope-closure.txt`；保留原 T054 读数作为 dated 中间记录。

---

### a3-F010

- **Severity**: LOW
- **Location**: `feature-ref.md:107`
- **Evidence**:
  - 同句断言「4 个共享交付根均由本特性…修改；**除 135 外无任何既有 spec 对这些文件主张 same-path 交付**——全部 20 条 `framework-map.md` same-path 历史行级声明（含 135 自身）…均已逐条裁决」。
  - 但同文件 `feature-ref.md:105` 的逐路径表明确列出 `framework-map.md` same-path 20（含 048/073/078/084/089/095/097/100/105/107/109/110/111/112/113/120/121/132/134/135，除 135 外 19 个既有 spec），`test-evidence/overlap-plan.json` 也实测 same-path 20（我们的复算：`same-path 23 = 1+1+1+20`，`nested-path 12`，unique specs 26）。
- **Description**: 「除 135 外无 any spec 对 these files 主张 same-path 交付」的字面范围覆盖了 `framework-map.md`，与紧随其后的 20 条非 135 same-path 声明自相矛盾；表内逐条裁决本身是完整的、无静默，问题仅在结论句未限定为 owner/fact/engine 三路径，易使读者误读 overlap 归属已被清零。
- **Recommendation**: 将结论句限定为「owner/fact/engine 三路径除 135 外无其他 same-path 记录；`framework-map.md` 另 19 个既有 spec 的 same-path 属历史行级声明（已在 §7.1 上一行逐条裁决，不主张新所有权、不构成并行写冲突）」。其余 35 条重叠读数与 JSON/plan-gates 一致，属可接受的已裁决设计选择。

---

## 汇总

- **CRITICAL**: 0
- **HIGH**: 3（a3-F001, a3-F002, a3-F003）
- **MEDIUM**: 6（a3-F004, a3-F005, a3-F006, a3-F007, a3-F008, a3-F009）
- **LOW**: 1（a3-F010）

### 零发现声明（已核验无缺口项）

- **52 条款 `[green:]` 认领**: 52/52 唯一认领、无重复无遗漏；三契约行序均单调（coordinate C-01…C-16、engine C-17…C-37、declaration C-38…C-52），`Plan-Derived Coverage` 与 `coverage-accounting.txt` 的 claimed=52 一致。
- **FR/SC → 条款映射**: `feature-ref.md` §4 22 行 / §5 10 行与 3 份契约条款尾标及可追溯性表逐条比对零差异；22 FR / 10 SC 全部被条款引用。
- **Plan-Derived Coverage**: 33 行 = EAS 27 成员（与 `plan.md` EAS awk 结果及 `eas-snapshot-a7e29a69f.txt` 27 成员、`list_sha256` 复算一致）+ Fact Impact Sweep affected 6 pinned-test 文件；零 missing、零 orphan。
- **Fact Impact Sweep 与重钉/不修改裁决**: F-1…F-9 命中计数复算与 plan 读数一致（F-1 65 行/6 文件、F-2 81 行/5 文件、F-4 18/4、F-6 38/23、F-7 0、F-8 5/2、F-9 7/2）；6 个 affected 守卫的 affected 节点覆盖与 T004–T009 的 execute re-pin 对应；3 个声明消费者守卫（`test_declaration_facts.py`、`test_structure_review_declarations.py`、`test_skill_delegation_surfaces_contract.py`）按 F-5 实测 coincidental 且 T051 保持不修改，与 C-50 一致。
- **overlap 35 处裁决无静默**: `overlap-plan.json` 35 条（same-path 23 / nested-path 12；checked 118；unique specs 26）与 feature-ref §7.1 逐路径计数/名单完全一致；除 a3-F010 的结论句措辞外，全部逐条裁决覆盖。`test-evidence/overlap.txt` 为 requirements 阶段的 dated clear/0 记录，带明确裁决注记，属于可接受的历史记录设计（未被 plan 覆盖非静默）。
- **依赖图无环性**: 60 任务 60 唯一 ID，所有 blockedBy 目标存在，无 cycle、无自依赖（冗余边仅 T013/T017/T023/T056 等，非缺陷）。
- **Tests Mode ON 先红后绿顺序**: T004–T009 先重写 6 个既有守卫，T010 红跑再记录 `verification.md`/`notes/red-first-evidence.md`，T011 冻结基线，T012/T013 起才进行实现编辑；未发现实现编辑先于红跑。
- **范围闭合/不并置第二套/不触碰 135·136**: 任务行无新建第二协议/owner/fact/engine/存储/命令/技能；T044/T054/T055 显式只读 135/136 规格树与载体状态；无任务写入 135/136 规格树。`**Input**` payload 实测 195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`。
- **CRITICAL 类无发现**。
