# Contract — Notice Carrier（提示可判定与 runtime-mode 互斥）

**Spec**: `requirements.md` FR-008 / FR-009 / FR-012 | **Owner**: `shared/definitions/stateful-skill-definitions.md` § State-Sync Notice at Execution End
**Verification surfaces**: `tests/contract/test_stateful_skill_notice.py`（静态面 + 逆样本）；执行演练记录 `test-evidence/stateful-notice-drill.md`（运行面四象限）。

## C-040 — Literal authority and its single rule carrier

[[STR-002]] 的字面量以 `requirements.md` § Shared Strings 的 `STR-002` 行为规格引用锚点解析（契约解析该表，不复制字面量）。**值权威** = owner 页的提示节（`shared/definitions/stateful-skill-definitions.md` § State-Sync Notice at Execution End），该节 MUST 携带该字面量恰两次——一次作为规范性规则行，一次位于 standalone 块模板内（块模板是测试钉住的字面量，C-045）；该节之外 owner 页 MUST NOT 再出现该字面量。守卫以测试钉住（guard copy，SSOT 允许）比对 owner 页与任何下游出现点；两处不一致 = 守卫红，修复方向 = 对齐到 owner 页的值；owner 页之外的其余出现点受 `data-model.md` E-5 INV-N3 约束。

引用组: (FR-008)

## C-041 — Trigger predicate

提示的触发谓词 MUST 为合取：(a) 被执行技能声明 `stateful: true`；且 (b) 本次执行执行了该技能 `## State Declaration` 点名的至少一个写入点标题节。任一不满足 MUST NOT 出现提示。「无写入」不得读成「无状态」；「有写入」不得读成「有状态」（无状态技能即使产生状态样写入也不触发）。

引用组: (FR-008)

## C-042 — Exactly one line per execution

满足 C-041 时 agent 上下文 MUST 出现**恰好一行** C-040 字面量；不满足时 MUST 出现零行。提示 MUST NOT 被改写、拆分或附加第二个变体。

引用组: (FR-008)

## C-043 — Project-mode carrier: compiled face step

载体 MUST 复用既有最终小节链：probe 注册表 `shared/definitions/probe-definitions.md` `## Handler` MUST 增一行 `h-state-sync-notice`（kind=`agent`、action=`State-Sync Notice at Execution End`、mode=`non-blocking`、order=`70`、behavior_owner=`shared/definitions/stateful-skill-definitions.md`）；`## HandlerBinding` MUST 增一行 `h-state-sync-notice` / `@point:wrap-up` / `skills`。随后 MUST 运行 `python3 .specify/scripts/python/probe-utils.py --action compile-embeds` 重编译全部单元，并以 `--check` 零漂移收口。

**接受判据**: 每个**携带 `## Wrap-up` 的**技能面（基线 60 个；全仓 61 个 `SKILL.md` 中的已编译形态）渲染出 `State Sync Notice — `.specify/shared/definitions/stateful-skill-definitions.md` § "State-Sync Notice at Execution End"` 一行（序位在 closeout 之后）；命令面无关该行；未编译技能形态由 C-053 承接；两者皆无的技能形态见 C-047。不得新增 handler 种类、扫描器或 gate 脚本。

引用组: (FR-008)

## C-044 — Compiled face is generated, never hand-edited

`## Wrap-up` 的 banner 指纹 MUST 与重编译结果一致；手写编辑判定为漂移（`compile-embeds --check` exit 1）。本条款不授权新建编译机制：重编译 = 既有 `compile-embeds` 动作的一个扩展性使用。

引用组: (FR-008)

## C-045 — Standalone carrier: inverse-gated in-body block

有状态技能正文 MUST 携带自包含块，模板由 owner 页拥有，含：反向 runtime-mode 门（`${SKILL_WORKDIR:-.}/.specify/` 不存在时适用，与 `shared/workflow/runtime-mode.md` § Detection rule 的规范形式一致）、C-041 触发谓词与 C-040 字面量、C-046 禁令。该块是 FR-008 明示的运行期载体（standalone 无共享文档），并按本规格的复制分类归类为**测试钉住的字面量（合法重复 #2）**：守卫把 [[STR-002]]、触发谓词与禁令钉在每个有状态技能的块上，以 owner 页块模板为比对源做规范化比对（必需行：反向门、字面量、禁令），任一实质差异转红——owner 变更即红，漂移由守卫承接，不靠人眼。

引用组: (FR-008)

## C-053 — Scaffold carrier: template Feedback pointer（未编译技能的项目模式面）

`templates/skills-template.md` 的 `## Feedback` 节（脚手架产物的最终小节，编译后由 `## Wrap-up` 迁移接替）MUST 增一条纯指针行：当技能声明为有状态且本次执行命中 `## State Declaration` 的写入点时，按 [[STR-001]] § State-Sync Notice at Execution End 执行。该行 MUST NOT 含 C-040 字面量、触发谓词细则或禁令清单（只给路径 + 节锚）。同一技能同一时刻只存在一种最终小节形态（`## Feedback` 或编译 `## Wrap-up`），故 C-043 与 C-053 对一次执行互斥。

引用组: (FR-008)

## C-046 — No automatic effects

提示 MUST 是告知性的：MUST NOT 触发自动同步、网络传输、新存储、引擎调用或阻塞等待（五成员禁令与 FR-008 逐字同数）；MUST NOT 改变既有 wrap-up 步骤的顺序或语义。用户要求「自动同步」时 MUST 说明本特性不提供统一方案并给出合规替代。

引用组: (FR-008)

## C-047 — Mutual exclusion via runtime-mode and skill form

载体矩阵四格：项目模式 + 已编译技能 → C-043 的编译行（runtime-mode 正向门放行）；项目模式 + 未编译但带 `## Feedback` 的技能 → C-053 的模板 Feedback 指针（同一正向门）；standalone（任何技能形态）→ C-045 的自包含块（反向门）；**两者皆无的技能形态**（既无编译 `## Wrap-up` 也无 `## Feedback`）→ 该技能若声明 `stateful: true` 即**非合规**（守卫转红并点名文件），若为无状态则无义务（基线存在 1 个此类内部技能，`skills/internal/manage-anchor/SKILL.md`，当前无状态、不受本义务约束）。正向门与反向门由同一检测规则（`shared/workflow/runtime-mode.md:19-31`）判定；技能最终小节形态（Feedback vs Wrap-up）由编译迁移互斥。MUST 保证一次执行至多一条提示——「每个技能」在本契约中一律读作「每个声明 stateful 的技能」。守卫 MUST 断言两门字面量同时在位且方向相反，并断言模板 Feedback 指针为纯指针（不含字面量与禁令清单）。

引用组: (FR-008)

## C-048 — run-skills relays the notice

`skills/internal/run-skills/SKILL.md` MUST 增加义务指针：转述目标技能产出时保留其提示；吞掉或伪造提示均属转述缺陷；解析顺序、信任边界与失败语义不变。

引用组: (FR-008, FR-009)

## C-049 — Owner page section is the handler anchor

owner 页 MUST 携带 `## State-Sync Notice at Execution End` 节，标题逐字等于 C-043 的 action 字面量（`probe-utils.py:773-777` 的 kind=agent 校验规则），节内 MUST 含 C-041…C-046 的完整规则与 standalone 块模板。

引用组: (FR-008)

## C-050 — Runtime drill（运行面证据，非传感器）

实现阶段 MUST 产出一份记录在案的执行演练：有状态夹具技能 ×（命中写入点 / 未命中）+ 无状态夹具技能 ×（有状态样写入 / 无写入）四剧本；命中剧本的 agent 上下文恰含一行 C-040、其余剧本零行；四象限结果由 C-043/C-047 的静态规则与演练记录合并成立；MUST NOT 新增传感器、采集点或遥测（FR-012）。

引用组: (FR-008)

## C-051 — No new handler kind, scanner, or gate script

本契约的接线 delta MUST 恰为：注册表 1 个 agent-handler 行 + 1 个 binding 行 + 一次既有 `compile-embeds` 重编译 + owner 页一节。MUST NOT 新增 handler kind、engine action、扫描器或 gate 脚本；`.specify/` 下唯一允许的新增是由既有镜像机制对 owner 页的投影（`sync-mirrors.py` 生成的 `.specify/shared/definitions/stateful-skill-definitions.md`）与既有编译/再生成机制更新的副本，MUST NOT 新增其他 `.specify/` 文件。

引用组: (FR-012)

## C-052 — Section size and ordering remain within existing guards

新增编译行后，最大技能面（`skills/external/humanize-conclusion/SKILL.md`，基线 2264 B）MUST 仍低于 2500 B 上限（`tests/contract/test_feedback_step_reference_form.py:43`）；order=70 MUST 保持既有 10/15/20/30/40/50/60 的相对顺序不变，且不与他 handler 同序（`probe-utils.py` validate 规则）。

引用组: (FR-008)
