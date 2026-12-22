# Analyze package a3 — findings (contracts × tasks × constitution)

- Line: `135-path-time-positioning` · Run: `r20261222T101738Z-135a` · Package: `analyze-a3` · Round: 1
- Read domain: 4 contracts (`positioning-semantics`, `grammar-and-anchors`, `engine-interface`, `declaration-and-wiring`),
  `tasks.md`, `coverage-baseline.txt`, `.specify/constitution.md`
- Mode: bounded read-only analysis; only this file written.

## Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 4 |
| MEDIUM | 6 |
| LOW | 1 |
| **Total** | **11** |

Domain mechanical checks that PASS (no finding):
- 62 clauses C-01…C-62 exist exactly once across the 4 contracts (14+19+15+14); every clause trailing `(FR…; SC…)`
  marker equals its traceability-table row; contract header FR 覆盖 equals traceability union; union = FR-001…FR-023 (23)
  and SC-001…SC-010 (10).
- `tasks.md`: 90 tasks T001…T090 in sequence; 62 `[green:]` tags, each clause exactly once, per-contract ascending;
  28 `[P]` rows have disjoint write targets; all `[blockedBy:]` resolve to earlier task IDs, no cycles;
  Plan-Derived Coverage = 80 rows (74 expected-artifact + 6 affected-pinned-test); GATE-1…GATE-6 = 6; DoD-1…DoD-10 = 10;
  6 user stories; all 23 FR / 10 SC are referenced by task 承载 lines; all 24 GATE-1 test modules match T011.
- `coverage-baseline.txt`: 787 lines, `base-sha: fac9960e4413`, header excludes 135, `LC_ALL=C sort -c` clean;
  consistent with T002's `account-clause-coverage.py` claim (62/23/0/ok declaration contains no contradiction).
- Constitution v1.23.0 (26 principles): no direct CRITICAL conflict found. IV (Tests Mode ON, T004–T010 red-first,
  T082 drills), IX (no new runtime/daemon/dependency), XIV (single owner/fact/engine, mirrors generated), XVI (fast-fail
  clause present in dispatch), XXI (C-44 + T035 script interface), XXVI (tasks Format § Gitignore two checkpoints)
  are honored; the GATE-6 evidence-ownership gap is recorded as a3-F004 (HIGH coverage gap, not a principle conflict).
- Feature linkage: in-domain statements agree (135 / `path-time-positioning` / `135-path-time-positioning`, Status
  Planned, Total Features 128); registry files are out of domain (cross-domain, not judged).

---

## Findings

### a3-F001
- **id**: a3-F001
- **severity**: HIGH
- **category**: inconsistency
- **propagation_surface**: 实现执行序（tasks 依赖图）→ 实现阶段守卫/基线/收口门
- **artifact**: `.specify/specs/135-path-time-positioning/tasks.md` L354 (T082), L355 (T083), L356 (T084), L364–L369 (T085–T090), L378–L385 (§ Dependencies & Execution Order), L401
- **statement**: 显式 `[blockedBy:]` 图未编码真实的阶段前置：Phase 2/3 及 Phase 8/9 的验证/收口任务可在引擎、事实、Setup 与故事验证行之前开始，与叙述性依赖矛盾。
- **evidence**: 重算传递闭包：T084（`[blockedBy: T083]`）的前置集仅 48 项，缺失 `T001,T002,T003,T016,T017,T021–T045,T049–T053`（含 `T012` 事实与 `T040`/`T041`/`T045` 引擎链）；T082（`[blockedBy: T075,T077,T081]`）同样不依赖 `T012` 与引擎 `T021–T044`，但其文本要求运行全部 6 个守卫模块并执行事实篡改后的引擎 `--action parse`；T085（`[blockedBy: T084,T045]`）闭包缺失 `T001–T003,T016,T017,T023,T024,T049–T053`；全文件无任何任务 `blockedBy` 引用 Setup 行 `T001–T003`（`grep -oE '\[blockedBy: [^]]*\]' tasks.md | grep -c 'T001\|T002\|T003'` = 0，仅格式示例行 135 出现占位 `T001,T002`）；而 L385 声明 "Phase 9 Polish: depends on all prior story phases"，L401 声明 "Story complete before moving to next priority"。
- **recommendation**: 补齐显式依赖：T004–T012 增加 T001–T003；T013 起增加 T011；T082/T083/T084 增加 `T040,T041,T045`（或显式 US1–US5 检查点 `T017,T024,T041,T045,T053`）；T085–T090 增加 `T017,T024,T041,T049,T053`（至少 T001–T003），使可执行图与 § Phase Dependencies 一致。

### a3-F002
- **id**: a3-F002
- **severity**: HIGH
- **category**: inconsistency
- **propagation_surface**: T088 范围闭合分类 → SC-010 判定
- **artifact**: `.specify/specs/135-path-time-positioning/tasks.md` L25 (DoD-7), L366 (T087), L367 (T088), L45–L126 (Plan-Derived Coverage); contracts: `positioning-semantics.contract.md` L15 (C-04), `declaration-and-wiring.contract.md` L33 (C-61)
- **statement**: C-04/C-61/DoD-7/T087 要求在 implement 收尾修改 `.specify/glossary.md` 登记术语，但该必改文件不在 Expected Artifact Set / Plan-Derived Coverage，也不在 T088 的 allowed-delta 类别中，SC-010 范围闭合会把强制改动判为越界。
- **evidence**: C-04 L15 与 C-61 L33 规定 glossary 在 implement 收尾以 `origin=auto`/`status=proposed` 落盘；T087 L366 写 `.specify/glossary.md`；在 Plan-Derived Coverage 80 行中 `grep -c glossary` = 0；T088 L367 的 allowed-delta 仅列 "EAS snapshot members, spec-subtree evidence class, stage wrap-up records, declared existing-guard updates"，`.specify/glossary.md` 不属任一类别（EAS 74 成员为 rows 1–74，无 glossary）。若 docs-sync 依 C-14 需落 `docs/` 记录，同样无 allowed-delta 类别。
- **recommendation**: 将 `.specify/glossary.md`（及按需 docs-sync 落点）纳入 SC-010 allowed-delta/Expected Artifact 清单，或在 T088 中显式把 T087 的 glossary 写入列为允许差异并加断言；保持 C-04/C-61 与 SC-010 同源。

### a3-F003
- **id**: a3-F003
- **severity**: HIGH
- **category**: inconsistency
- **propagation_surface**: resolve/check 引擎判定顺序与 T006/T036/T037/T041 守卫断言
- **artifact**: `contracts/grammar-and-anchors.contract.md` L35 (C-28), L41 (C-31); `contracts/engine-interface.contract.md` L33 (C-45), L35 (C-46)
- **statement**: C-28 把「语法/路径安全」置于单条判定顺序首位，而 C-45/C-46 把仓库上下文校验（`not-a-git-repo`/`unreadable`，exit 2）置于逐条定位符判定之前，C-31 又规定优先级 `2 > 1 > 0`；当同一输入既语法非法又仓库非法时，两套顺序给出不同退出码与结果类别。
- **evidence**: C-28 L35："单条判定顺序固定为语法/路径安全 → 仓时解析 → …，失败取首个类别；…定位符级失败退出 1，环境/输入错误退出 2"（语法失败先得 `invalid-locator` exit 1）；C-45 L33："解析顺序 MUST 为：usage/选项矩阵 → 事实加载 → 结构化输入形状校验 → 仓库上下文校验（`not-a-git-repo`/`unreadable` exit 2 优先）→ … → 逐条定位符判定"；C-46 L35："环境错误 MUST 在逐条定位符判定之前发生"；C-31 L41：多值冲突优先级 `2 > 1 > 0`。例：`--action resolve --locator "no-colon" --repo /non-git` 按 C-28 得 `invalid-locator`(1)，按 C-45/C-46/C-31 得 `not-a-git-repo`(2)。
- **recommendation**: 统一 C-28 的判定顺序措辞：在单条定位符顺序之前声明环境/仓库上下文校验优先（与 C-45/C-46/C-31 的 `2>1>0` 一致），或在 C-28 明确该顺序仅适用于仓库上下文通过之后；同步 T025/T037 及守卫用例。

### a3-F004
- **id**: a3-F004
- **severity**: HIGH
- **category**: coverage gap
- **propagation_surface**: GATE-6 证据要求 → 实现阶段验收记录
- **artifact**: `.specify/specs/135-path-time-positioning/tasks.md` L39 (GATE-6), L141 (Gitignore Discipline), L205 (T001), L354 (T082), L364 (T085), L367 (T088); constitution L679–L705 (XXVI)
- **statement**: GATE-6 要求 T001 预写读数与 T088 范围闭合记录对「每个首次写入的 scratch/运行期路径」含 `gitignore-gate.py check-ignore` 判定，但没有任何任务负责记录 `.specify/.tmp/` 首次写入路径的 check-ignore 判定（T082 备份、T085 临时夹具会首次写入该路径）。
- **evidence**: GATE-6 L39 原文要求 "the T001 pre-write reading and the T088 scope-closure record contain a `python3 .specify/scripts/python/gitignore-gate.py check-ignore` verdict for each first-written scratch/runtime path"；T001 L205 仅记录 "`check-ignore` reading for the notes path"（及 baseline 路径指针）；T082 L354 明确备份 owner 文档/事实到 `.specify/.tmp/`；T085 L364 指定真实临时夹具落 `.specify/.tmp/`；T088 L367 仅执行 `classify` reading for staging/commit candidate sets，无 scratch check-ignore 记录。全局 Format L141 虽要求执行 check-ignore，但 GATE-6 规定的记录载体（T001/T088）无任务产出该记录。
- **recommendation**: 在 T001 预写读数中显式覆盖 `.specify/.tmp/` 等首次写入 scratch 路径的 `check-ignore` 判定，或在 T082/T085 记录该判定并在 T088 的 scope-closure 记录汇总；确保 GATE-6 两个载体可按字面复算通过。

### a3-F005
- **id**: a3-F005
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 实现阶段 T013–T017 执行顺序 → T011 失败名基线
- **artifact**: `.specify/specs/135-path-time-positioning/tasks.md` L215 (Phase 2 CRITICAL note), L224 (T011), L225 (T012), L233 (T013), L234–L237 (T014–T017), L380 (Phase 4 note)
- **statement**: T013–T017 仅 `[blockedBy: T010]`，可先于 T011（基线冻结）与 T012（事实）执行，却位于「T012 起 MUST NOT 先于 T010 红跑与 T011 基线冻结」的 CRITICAL 声明覆盖范围内。
- **evidence**: L215："任何 owner 文档 / 引擎 / 接线 / 测试重钉内容编辑（T012 起）MUST NOT 先于 T010 的红跑与 T011 的基线冻结"；T011 L224 `[blockedBy: T010]`，T012 L225 `[blockedBy: T011]`；T013 L233 `[blockedBy: T010]`，T014–T016 仅依赖 T013–T015，T017 依赖 T013–T016；T013 写 `shared/definitions/path-time-positioning-definitions.md`（owner 文档内容编辑），其闭包不含 T011/T012。若按依赖图调度，T011 的「implement-entry」失败名基线可能在 owner 文档已落盘之后采集，污染 GATE-1 基线。
- **recommendation**: 将 T013 的 `[blockedBy:]` 改为 `T010,T011`（或统一让所有 post-red 编辑经 T011/T012 门），使 CRITICAL 顺序被可执行依赖强制；同步修正 T014–T017 链与 Phase 4 说明。

### a3-F006
- **id**: a3-F006
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 任务覆盖审计 → EAS / green 点归属判定
- **artifact**: `.specify/specs/135-path-time-positioning/tasks.md` L50 (Plan-Derived Coverage row 4), L64–L65 (rows 18–19), L130, L207 (T003), L281 (T040)
- **statement**: Plan-Derived Coverage 的 owning-task 列表与任务行实际动作不一致：row 4 漏列 C-01 的 green 归属任务 T003；rows 18–19 把只编辑 owner 文档的 T040 列为引擎脚本及其镜像的生产/更新任务。
- **evidence**: 重算：`grep -n '\[green: contracts/positioning-semantics.contract.md#' tasks.md` 中 C-01 仅在 T003 L207 出现，而 row 4 L50 的 owning 集合 `T013,T014,T015,T046,T047,T049,T050,T051,T052,T087` 无 T003；rows 18/19 L64–L65 的 owning 含 `T040`，但 T040 L281 只写 `shared/definitions/path-time-positioning-definitions.md` 并只同步该 owner 镜像，不触碰 `scripts/python/path-time-positioning.py`；L130 声明 "every member is claimed by at least one row whose owning task performs that action"，T040 对引擎行不执行该动作。
- **recommendation**: row 4 补入 T003；rows 18–19 移除 T040（若设计意图是 T040 含引擎改动，则须改 T040 文本并重划 green 点，属 plan/tasks 一致性修正）；保持 owning task 与实际写目标一一对应。

### a3-F007
- **id**: a3-F007
- **severity**: MEDIUM
- **category**: ambiguity
- **propagation_surface**: 3 个共享 workflow 指针文本 → T008/T075 接线守卫与 T009/T076 fresh-init 交付
- **artifact**: `contracts/declaration-and-wiring.contract.md` L13 (C-51), L17 (C-53); `.specify/specs/135-path-time-positioning/tasks.md` L325–L327 (T055–T057), L329–L343 (T059–T072), L221 (T008), L222 (T009)
- **statement**: C-51 对共享 workflow 指针句允许两种字面路径（带 `.specify/` 与不带 `.specify/`），任务 T055–T057 取不带前缀的 `shared/...`，而 C-53 及其余全部接线任务（T059–T072）取 `.specify/shared/...`；守卫与 fresh-init 任务未钉死单一可解析字面。
- **evidence**: C-51 L13："只指 `.specify/shared/definitions/path-time-positioning-definitions.md` / `shared/definitions/path-time-positioning-definitions.md` 路径与一行边界"（二义斜杠写法）；C-53 L17："只指 `.specify/shared/definitions/path-time-positioning-definitions.md` 路径"；T055–T057 L325–L327 均写 "指向 `shared/definitions/path-time-positioning-definitions.md`"；T059–T061 L329–L331 与 T063–T072 L334–L343 均写 "指向 `.specify/shared/definitions/path-time-positioning-definitions.md`"；T008 L221/T075 仅断言 "pointer-only sentences"，T009 L222/T076 仅断言 "delivered byte-identical"，未断言指针路径在 fresh-init 项目可解析。
- **recommendation**: 在 C-51 固定唯一客户端可解析字面（建议 `.specify/shared/definitions/path-time-positioning-definitions.md`，与 C-53/C-56 镜像分发一致），同步修改 T055–T057，并在 T008/T075 守卫与 T009/T076 集成测试中断言该字面及其可解析性。

### a3-F008
- **id**: a3-F008
- **severity**: MEDIUM
- **category**: underspecification
- **propagation_surface**: 引擎输出/诊断实现 T027/T028 与 T006 守卫 schema 断言
- **artifact**: `contracts/engine-interface.contract.md` L15 (C-36), L17 (C-37), L13 (C-35); `contracts/grammar-and-anchors.contract.md` L35 (C-28); `.specify/specs/135-path-time-positioning/tasks.md` L267 (T027), L268 (T028)
- **statement**: 契约宣称固定 Q-01 的精确输出 schema 与错误文案，但 C-36 的文本成功输出与 `parse` 失败 JSON 键集未完全固定，C-37 的退出 2 诊断模板未覆盖非法动作值/非法 `--format`/冲突选项等 C-35 要求的用法错误。
- **evidence**: C-36 L15 文本输出仅以省略号给出 "`parse: …`、`format: <canonical>`、`resolve: resolved …` / `<action>: <result>: <message>`、`check[<index>]: …`"，未给出字段顺序与分隔文法；parse 失败仅写 "失败附加 `result` 与 `message`"（相对何种基础键集、是否含 `locator/temporal_input/...` 未定）；resolve/check 成功 `anchor` 固定为 `{kind, value, line}`，而 C-28 L35 写 "`kind`/`value`/`line`，如适用"（heading/symbol 的 `line` 语义未定）。C-37 L17 退出 2 模板仅列 `unrecognized option: <token>` / `missing required option: <name>` / `check requires at least one --locator` / `malformed structured input: <field>` / `invalid content identity format` / `declaration fact ... unusable: <detail>`，未覆盖 C-35 L13 要求的非法参数值/非法组合（如 `--action bogus`、`--format xml`、`--locator` 与 `--structured` 并用、单值选项重复）。T027/T028 L267–L268 与 T006 只能按猜测实现/断言。
- **recommendation**: 在 C-36 明确 `parse` 失败的完整键集、所有 `--format text` 成功/失败行的固定文法，以及三类锚点解析结果的 `line` 字段规则；在 C-37 补齐非法参数值/非法组合/重复选项的固定诊断模板（或声明其与 `missing required option` 等模板的映射），与 T027/T028/T006 对齐。

### a3-F009
- **id**: a3-F009
- **severity**: MEDIUM
- **category**: coverage gap
- **propagation_surface**: 实现阶段范围审计 T088 → SC-010 / PLAN CONSTRAINT 合规
- **artifact**: `.specify/specs/135-path-time-positioning/tasks.md` L137 (PLAN CONSTRAINT), L47–L55 (Plan-Derived Coverage rows 1–9), L367 (T088), L369 (T090)
- **statement**: tasks.md 声明 PLAN CONSTRAINT（plan-owned 工件只允许 minor 改动并声明 `PLAN-EDIT:`），但没有任何任务行或 Completion Gate 审计 plan-owned 工件是否被实质改写；T088 的 allowed-delta 把 EAS snapshot 成员整体纳入允许集，而 6 份 plan-owned 工件正是 EAS 成员。
- **evidence**: L137 引 PLAN CONSTRAINT："任何 plan-owned 改动只允许 minor 并以 `PLAN-EDIT:` 声明"；rows 1–9 L47–L55 把 `plan.md`、`research.md`、`data-model.md`、4 份 `contracts/*`（row 4–7 单计）、`quickstart.md`、`feature-ref.md` 列为 expected-artifact；T088 L367 allowed-delta 第一类即 "EAS snapshot `.specify/.../eas-snapshot-366986a26.txt` members"，未区分 plan-owned 成员；`grep -n 'PLAN-EDIT\|plan-owned\|plan_constraint' tasks.md` 仅 L137 命中，T090 L369 只重跑 GATE-1…GATE-6，六门中无 plan-owned 差异/声明检查。
- **recommendation**: 在 tasks 中增加 plan-constraint 审计行（或纳入 T088/T090/GATE）：对 plan commit `366986a261864da63f57a8758c5c3c41d7107957` 比较 plan-owned 工件，实质差异必须缺失/经 `PLAN-EDIT:` 声明且仅 minor；同时从 T088 allowed-delta 中隔离 EAS 内 plan-owned 成员。

### a3-F010
- **id**: a3-F010
- **severity**: MEDIUM
- **category**: coverage gap
- **propagation_surface**: 接线/集成守卫模块 T008/T009 与 T082/DoD-8 记录
- **artifact**: `contracts/declaration-and-wiring.contract.md` L27 (C-58); `.specify/specs/135-path-time-positioning/tasks.md` L26 (DoD-8), L221 (T008), L222 (T009), L354 (T082), L365 (T086)
- **statement**: C-58 要求每类守卫检查均带红 fixture 与绿 fixture，但 T008（wiring）与 T009（init）的具名测试函数列表都没有红 fixture 函数；另 DoD-8 要求 `verification.md` 含 mutation drill 记录，而 T082 只写 `test-evidence/mutation-drill-*.txt`，T086 的 verification.md 收口文本未纳入该记录。
- **evidence**: C-58 L27 末尾："每类检查 MUST 带红 fixture 与绿 fixture"；T004–T007 均列有明确红 fixture/反例函数（L217 `test_owner_guard_red_fixture_on_mutated_copy`、L218 `test_grammar_guard_red_fixture_on_illegal_inputs`、L219 `test_engine_guard_red_fixture_on_failure_categories`、L220 `test_fact_tamper_and_drift_counterexamples`），T008 L221 的 9 个函数与 T009 L222 的 3 个函数均无红 fixture 命名或描述；T082 L354 却要求 "confirm the 6 new guard modules carry red-green fixtures"，缺可执行规格。DoD-8 L26 写 "verification.md … 并含三键 smoke 记录、GATE-5 红跑记录块与 mutation drill 记录"；T082 L354 的记录落点为 `test-evidence/mutation-drill-owner.txt` 与 `mutation-drill-fact.txt`；T086 L365 的 verification.md 收口只列 SC 块与 smoke 记录。
- **recommendation**: 在 T008/T009 增补具名红 fixture/反例测试（或明确 C-58 的「每类」范围与豁免）；在 T082 或 T086 中指定 mutation drill 记录写入 `verification.md`（或明确 DoD-8 的「含」指指针引用并同步 DoD 文本）。

### a3-F011
- **id**: a3-F011
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: US6 并行调度 T059–T061
- **artifact**: `.specify/specs/135-path-time-positioning/tasks.md` L329 (T059), L330 (T060), L331 (T061), L384, L407
- **statement**: T059 未标 `[P]`，但 Dependencies/Parallel Opportunities 文本声明 T059、T060、T061 三个命令模板任务可并行（并自注仅 T060/T061 标了 `[P]`）；三者写目标是互不相交的 `templates/commands/{implement,review,seal}.md`，同 `[blockedBy: T048]`。
- **evidence**: L329 `- [ ] T059 [US6] [blockedBy: T048]`（无 `[P]`）；L330 T060 `[P]`、L331 T061 `[P]`；L384 "command templates (parallel) + regen"；L407 "command templates: T059, T060, T061 in parallel (T060/T061 marked [P])"；写目标无交集（`grep -n 'templates/commands/' tasks.md` 确认 T059–T061 各写一个文件）。
- **recommendation**: 给 T059 补 `[P]`，或把 L407 文本改为仅 T060/T061 并行，使 `[P]` 标记与并行机会声明一致。

---

## Overflow summary（findings > 10）

- 仅 `a3-F011`（LOW）超过前 10 条；高严重级（a3-F001…a3-F004）已全部列于主表，无省略的高严重级发现。
- 其余未列为独立 finding 的低信号观察：C-11 与 C-57 的既有 owner 不可变清单存在近重复（分属两份契约且为设计期记录，按 stale-copy 测试不升级为 finding）；C-37/C-45 个别子条件到错误文案的映射未逐项列名（已并入 a3-F008 的可用模板缺口）。

## Domain coverage note

- 覆盖文件：4 份契约（62 条款全量）、`tasks.md`（90 任务 / 80 覆盖行 / 6 GATE / 10 DoD / 依赖图 / `[P]` 写域 / `[green:]` / FR-SC 映射）、`coverage-baseline.txt`（787 行 / base-sha）、`constitution.md`（26 原则）。所有判定仅基于读域内文件；未读取或引用其他 analyze 包 findings 或域外文件作判定。
