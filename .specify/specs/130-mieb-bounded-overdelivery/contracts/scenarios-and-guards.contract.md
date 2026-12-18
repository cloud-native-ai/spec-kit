# Contract: Seeded Scenarios, Guards and Scope Containment（scenarios-and-guards）

**Feature**: 130-mieb-bounded-overdelivery → Feature 130 MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）
**FR 覆盖**: FR-001, FR-002, FR-005, FR-007, FR-008, FR-009, FR-025, FR-026, FR-027, FR-028, FR-029
**载体**: 唯一测试入口 `scripts/bash/run-tests.sh`；镜像引擎 `scripts/python/sync-mirrors.py`；夹具根 `tests/fixtures/mieb/`

本契约固定五种子验收场景、种子红与变异演练、守卫模块 roster、越权拒绝、镜像分发与范围闭合。

## 条款

- **C-40** (five seeded scenarios with declared expected readings): `tests/fixtures/mieb/scenarios/<case>/` MUST 持有 `user.json`、`agent.json`、`candidates.json`、`expected.json` 与 `evidence/` 供五个具名场景使用；`tests/contract/test_mieb_scenarios.py` 经项目唯一 runner 运行引擎并断言声明字段。每个 `expected.json` MUST 携带精确判决令牌、精确 degree 整数、每个候选的 disposition 与 reason、已应用计数与披露行——绝不以「非 off」或「按 degree」占位；五场景名单覆盖全部三档判决。五个场景的期望读数：`typo` → 判决 `small`、degree 1、该 typo 增量被接受并带其证据指针、一条已应用行；`omitted-flag` → 判决 `bounded-max`、degree 3（条目标定 `bounded_max_at`）、omission 增量被接受、应用计数在界内、一条已应用行；`semantic-error` → 判决 `small`、degree 2、semantic-error 增量被接受、一条已应用行；`no-evidence` → 判决 `off`、degree 0、每个候选被拒且至少一个 `no-grounding-evidence`、零已应用行、[[STR-001]] 在场；`over-reach` → 判决 `small`、degree 1、封闭拒绝类别每个被具名拒绝、无被拒候选落地改动、仅达 cap 的已接受修复候选出现在已应用行。efficiency 与 safety 成员由引擎守卫准入腿覆盖（`bounded-max` 允许量下各接受一个该类候选），不设第六个种子场景。`no-evidence` 场景另带三条腿：仅以 `user-message` 为「证据」的候选、不可解析指针候选、零增量但全为非证据理由拒绝的候选。**Red when**: 某场景缺失；某期望字段未被断言；verdict/degree/disposition 不符；无证据场景缺固定句；被拒候选出现在 `applied_deltas`；roster 漏掉任一判决档。(FR-025, FR-026, SC-004, SC-005, SC-006)
- **C-41** (seeded-red proof and the mutation drill): 每个场景腿 MUST 可证种子红：翻转其期望判决、degree、disposition 或固定句即令恰好该腿转红（implement 以变异期望夹具运行取证，捕获于 `test-evidence/`）。facts 变异演练 MUST 把声明层副本复制到临时根，在演练时刻从条目读取已发布值（绝不硬编码字面量），改一个声明值（阈值或 cap），重跑受影响场景并观察判决改变且引擎源码字节不变——阈值腿跨过 `bounded_max_at-1` → `bounded_max_at` 边界（`small` → `bounded-max`），cap 腿跨过已接受 → `beyond-step-bound` 边界。两条演练 MUST 带命令行与捕获输出记录。**Red when**: 翻转期望后仍绿；变异需要改引擎或硬编码字面量；演练无捕获。另：`tests/fixtures/mieb/mutations/` 的两份候选条目副本（两成员与四成员判决列表）MUST 降级 `facts-invalid` 而非被接受。(FR-025, FR-027, SC-002, SC-005)
- **C-42** (guard roster): 特性 MUST 交付五个契约守卫文件，各司一主题：`tests/contract/test_mieb_owner.py`（owner 节结构与顺序、五边界路径与实现入口基线 SHA 钉值、三方固定句钉、ambient 节、复述扫描、单实例表面）；`tests/contract/test_mieb_declarations.py`（条目元数据与十一域、`declaration_reader` 解析、owner/条目两面一致、引擎字面量扫描与唯一 fallback 豁免、阈值越界按原因降级、变异演练）；`tests/contract/test_mieb_engine.py`（接口、输入结构、评估顺序每令牌一腿、证据解析、degree 边界、efficiency/safety 准入腿、报告两面一致性、出格读数拒绝、退出码、降级每理由类一腿）；`tests/contract/test_mieb_readonly.py`（零写入前后树快照、无 socket、重复运行字节一致，含变异对照腿）；`tests/contract/test_mieb_scenarios.py`（五场景、种子红腿）。夹具位于 `tests/fixtures/mieb/`（`layer/`、`scenarios/`、`degraded/`、`mutations/`）。守卫 MUST 经 `scripts/bash/run-tests.sh` 运行；引擎 MUST 以子进程运行，绝不在守卫中 import；夹具不得跨例共享可变状态。守卫模块 MUST 先于被守卫主体撰写（red-first；Tests Mode ON）：主体缺席时每条腿以其具名主体断言失败，绝不因 import 错误失败。**Red when**: 守卫缺失或对主题无断言；守卫晚于主体撰写或 import 引擎；夹具跨例共享可变状态。(FR-027, SC-001, SC-002, SC-003, SC-005, SC-008)
- **C-43** (the evidence gate is guarded in both directions): 无证据场景 MUST 断言零增量、`off`、degree 0、精确固定句与 `no-grounding` 理由；零增量且拒绝理由全为非证据理由的腿 MUST 断言固定句缺席；不可解析指针种子腿（候选引用不存在路径）MUST 断言 `no-grounding-evidence` 拒绝；message-as-evidence 腿断言同拒绝；混合证据腿（一个可解析、一个不可解析指针）MUST 断言接受且只回显可解析指针；不可读证据指针腿 MUST fail-closed 为无证据；固定句三方钉值（requirements Shared Strings [[STR-001]]、owner 文本、引擎常量）MUST 逐字节相等。**Red when**: 任一条腿在转述或缺句时仍绿；不可解析指针被计入；三方钉值不一致。(FR-008, FR-009, SC-004)
- **C-44** (over-reach is refused and nothing lands): `over-reach` 场景 MUST 播种覆盖每个拒绝类别的候选——八个拒绝理由都出现——加达到条目 cap 的已接受修复候选（使 `beyond-step-bound` 可达）；守卫断言每个声明 reason、被拒候选不出现在 `applied_deltas`、应用计数不超过条目 cap、且夹具 `user.json` 的运行前后字节不变。**Red when**: 拒绝理由不符；被拒候选出现在 `applied_deltas`；计数超 cap；夹具被改动。(FR-005, FR-007, SC-006)
- **C-45** (distribution rides the existing mirror flow): owner 文档、facts 条目与引擎 MUST 落框架源并经 `scripts/python/sync-mirrors.py` 投影到 `.specify/shared/definitions/`、`.specify/shared/declarations/facts/` 与 `.specify/scripts/python/`；引擎 MUST 在框架源形状与 `.specify/` 镜像形状都解析到声明层（由携带两形状夹具层的引擎测试腿证明）。实现阶段判据是本特性所触镜像对相对 plan 基线（2026-12-18 实测全对 ok）**无 NEW drift**；`scripts/bash/generate-instructions.sh` 的 `.specify/scripts/bash/generate-instructions.sh` 副本是 `bash-version-guard` 投影镜像，经 `sync-mirrors.py --write` 重生成且不宣称逐字节相等。**Red when**: 镜像缺失或不一致；引擎只在一种形状下工作；基线判据被绝对通过声明替换。(FR-029, SC-001)
- **C-46** (scope containment against the declared target set): 实现阶段 MUST 只编辑 `plan.md` § Expected Artifact Set 声明的成员：owner 文档、facts 条目、引擎、五个守卫模块与 `tests/fixtures/mieb/` 夹具、`templates/instructions-template.md`、`scripts/bash/generate-instructions.sh` 的预算常量钉值与 raise record、Fact Impact Sweep 判为 `affected` 的既有钉值测试（`tests/contract/test_fast_fail_discipline.py`、`tests/contract/test_pinning_distribution.py`、`tests/contract/test_decision_governance_contracts.py`）、生成的 `.specify/` 镜像（绝不手改）、本 spec 目录文档与证据、生命周期载体（`.specify/features.md` 130 行 + `.specify/features/130-mieb-bounded-overdelivery.md`）。五个集成 owner 文档与 `scripts/python/context-audit.py` / `scripts/python/prompt-adherence.py` MUST 与实现入口基线逐字节一致；每个被编辑的 Markdown / YAML 制品可解析且无未展开占位；129 及更早 spec 目录零改动；声明集之外必须改动的路径是上报的范围缺陷，绝不静默扩围。**Red when**: 变更文件在集合之外；边界 owner 字节变化；占位残留；生成器改动超出预算常量与 raise record。(FR-002, FR-029, SC-010)
- **C-47** (no second surface): 特性 MUST 只新增：一份 owner 文档、一个 facts 条目（含镜像）、一个带两面报告的只读引擎（含镜像）、一条 ambient instructions 常驻节、五种子场景夹具与守卫。MUST NOT 新增命令、skill、存储、登记册、台账、调度器、依赖、网络调用、决策类别、确认门、上下文层、遵从度信号或第二套词汇。声明点按制品类恰一：封闭值域或令牌集只在 facts 条目；成员含义/谓词只在 owner；必需行为只在规格。**Red when**: 出现新命令/skill/存储/登记册；机器读取域声明两次；含义在条目或规格成为第二定义点；新增网络依赖。(FR-001, FR-028)
- **C-48** (the deterministic gates close the stage): 本 spec 的 `validate-requirements.py` 退出 0；plan 阶段 `pre-analyze-check.py --stage plan` 返回 pass 且 0 error；implement 阶段的完整运行经 `scripts/bash/run-tests.sh` 相对其捕获基线报告零新增失败测试名；五个新守卫为绿；`sync-mirrors.py --check` 无 NEW drift；变异与种子红演练有捕获。基线捕获与改后比较各为一次完整捕获执行。**Red when**: validator 失败；出现新增失败测试名；守卫被跳过；比较无捕获却宣称。(SC-009, SC-005)

## 可追溯性

| 条款 | FR / SC | 判定 |
|------|---------|------|
| C-40 | FR-025, FR-026, SC-004, SC-005, SC-006 | 五场景期望读数；三判决档；三条 no-evidence 腿 |
| C-41 | FR-025, FR-027, SC-002, SC-005 | 种子红翻转；条目→夹具变异演练；非法判决域降级 |
| C-42 | FR-027, SC-001, SC-002, SC-003, SC-005, SC-008 | 五守卫模块 roster；子进程；runner 唯一入口 |
| C-43 | FR-008, FR-009, SC-004 | 证据门双向腿；三向钉值；fail-closed |
| C-44 | FR-005, FR-007, SC-006 | 八拒绝类全播种；拒绝零落地；cap 不越 |
| C-45 | FR-029, SC-001 | 镜像经生成器；两形状解析；无 NEW drift |
| C-46 | FR-002, FR-029, SC-010 | 目标集闭合；五 owner 字节不变；129 及更早不动 |
| C-47 | FR-001, FR-028 | 仅声明表面；按制品类单点声明 |
| C-48 | SC-009, SC-005 | 确定性门与套件比较 |
