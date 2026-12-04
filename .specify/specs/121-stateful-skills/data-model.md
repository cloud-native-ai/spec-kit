# Data Model — Stateful Skills（有状态的技能）

**Spec**: `requirements.md`（FR-001…FR-013）| **Plan**: `plan.md` | **Date**: 2026-12-04
实体是**框架规则的数据形状**（文档、frontmatter、注册表行、守卫断言），不是运行时记录；本特性不新增 store（FR-012）。

## E-1 Statefulness Attribute（状态性属性）

| Field | Type | Rule |
|-------|------|------|
| `key` | literal | 逐字 `stateful`（[[STR-003]]） |
| `value` | closed | 原始文本 `true` / `false`；键缺席 = 无状态 |
| `invalid` | closed | 空值、重复键、带引号字符串、数字、其他布尔拼写 → 守卫转红（A-04） |
| `carrier` | path | 技能 `SKILL.md` frontmatter（首个 `---` 块） |

**INV-A1**: 一个 `SKILL.md` 至多一个 `stateful` 键；重复即非法。
**INV-A2**: 取值判定基于原始文本行（非 YAML 宽松解析）；`True`/`1`/`"true"` 均非法。
**INV-A3**: `classification` 与本键正交，取值与 checker 不变（FR-007）。

## E-2 State Kind（状态种类，闭集）

| Field | Type | Rule |
|-------|------|------|
| `kind_id` | closed | `feedback-entry` · `learned-knowledge` · `memory-record`（下限三成员） |
| `meaning` | sentence | 一句可判定含义（owner 页拥有） |
| `example_landing` | pointer | 按路径引用既有 store/owner（`.specify/feedback/` 或外部运行库或 `.specify/session|knowledge/`），不复述 schema |

**INV-K1**: 成员集合封闭；增删 = 一次 owner 修订 + 同批守卫更新（FR-003）。
**INV-K2**: 种类是语义分类，不是路径清单；同一实例只归一个种类。
**INV-K3**: `.specify/history/` 不是任何种类成员的示例落点（A-10）。

## E-3 State Declaration（状态声明）

| Field | Type | Rule |
|-------|------|------|
| `heading` | literal | 逐字 `## State Declaration`，每技能至多一节 |
| `row.kind_id` | closed | E-2 成员 id；无重复 |
| `row.write_point` | heading ref | `§ <标题文本>`，该文本 MUST 等于同文件内某个 `##`/`###` 标题（去除井号与首尾空白后） |
| `row.count` | integer | ≥1 |

**行文法**（owner 页拥有，守卫机械解析）：`- \`<kind-id>\` — written at: § <标题文本>`
**INV-D1**: `stateful: true` ⇔ 恰有一节 E-3（FR-007 的成对成立）。
**INV-D2**: `false`/缺席 ⇔ 无 E-3 节、无 standalone 自包含块。
**INV-D3**: 声明不引入新 store 路径；写入点只点名该技能自身的既有工作流标题（FR-004）。

## E-4 State Instance（状态实例）

| Field | Type | Rule |
|-------|------|------|
| `skill` | reference | 产生该状态的技能 |
| `store` | runtime policy | 运行期策略决定（owner: `shared/definitions/mechanism-policy-definitions.md` § Consumption Contract）；技能 MUST NOT 硬编码 |
| `kind` | E-2 member | — |
| `persistence` | property | 跨执行存在，落在技能包之外 |

**INV-S1**: 状态实例不是技能包内容；镜像/安装/init 不分发状态（FR-004）。
**INV-S2**: 框架级簿记（wrap-up 反馈条目、运行判定记录、exec-quant 记录）不是状态实例（A-10）。
**INV-S3**: 策略缺失时停下询问，不以默认路径填充（mechanism-policy § Consumption Contract）。

## E-5 State-Sync Notice（状态同步提示）

| Field | Type | Rule |
|-------|------|------|
| `literal` | literal | 逐字 `STATE-SYNC: 当前技能有状态修改，需要进行同步`（[[STR-002]]） |
| `trigger` | predicate | (a) 被执行技能声明 `stateful: true` ∧ (b) 本次执行执行了 E-3 中至少一个写入点标题节 |
| `emission` | cardinality | 恰好一行；任一条件不满足 → 零行 |
| `carrier.project` | compiled row | probe registry handler `h-state-sync-notice` 经 `compile-embeds` 渲染进每个技能 `## Wrap-up`；命令面不订阅 |
| `carrier.project.precompile` | template pointer | `templates/skills-template.md` 的 `## Feedback` 节一条纯指针（未编译技能的项目模式最终小节；编译迁移后由 Wrap-up 接替） |
| `carrier.standalone` | in-body block | 有状态技能正文自包含块，含反向 runtime-mode 门 |
| `effects` | closed | 告知性：无自动同步/网络传输/新存储/引擎调用/阻塞等待（五成员，与 FR-008 同数同词） |

**INV-N1**: 载体矩阵互斥——项目模式 + 已编译技能走编译行、项目模式 + 未编译但带 `## Feedback` 的技能走模板 Feedback 指针、standalone 走反向门自包含块；两者皆无的技能形态：声明 stateful 即非合规（守卫红），无状态则无义务；同一次执行至多一条（A-05；`contracts/notice-carrier.contract.md` C-047）。
**INV-N2**: 提示不改变既有 wrap-up 步骤的顺序、语义或引擎调用（A-09）。
**INV-N3**: 字面量出现点允许清单（治理对象 = **交付面**：`shared/`、`skills/`、`templates/` 及其镜像；plan 阶段 spec 制品 `.specify/specs/<key>/` 是规划记录，可引用该字面量，不属本清单治理对象）：owner 页提示节（**值权威**与规范性规则载体，C-040）、requirements § Shared Strings 行（**规格引用锚点**，citation only）、测试钉住（guard copy）、有状态技能 standalone 块（**测试钉住的字面量（合法重复 #2）**：owner 模板为比对源、owner 变更即守卫红）、演练记录（dated record）。owner 页与任何下游出现点不一致时，修复方向 = 对齐到 owner 页的值（`contracts/notice-carrier.contract.md` C-040）。

## E-6 Consumer Surface（感知面，封闭名册）

| id | 面 | 义务 |
|----|----|------|
| CS-1 | `create-skills` | 创建时判定（三问）、登记属性/声明与 standalone 提示块、报告写明判定、质量清单增检查项 |
| CS-2 | `improve-skills` | 每次优化重判、同批更新属性/声明/standalone 块；被触达 `SKILL.md` 形状门 exit 0 |
| CS-3 | `merge-skills` | 合并后重判目标并登记；不迁移状态数据；报告不宣称继承/丢弃状态能力 |
| CS-4 | `run-skills` | 转述目标产出时保留提示；不吞掉、不伪造；解析与失败语义不变 |
| CS-5 | `templates/skills-template.md`（+ `scripts/bash/create-new-skill.sh` 渲染链） | 登记可选属性与缺省；脚手架产物默认无状态 |
| CS-6 | `skills/external/improve-skills/scripts/skill-shape.py` | 兼容性：合规声明不改变判定；MUST NOT 新增 frontmatter 规则 |
| CS-7 | `templates/commands/skills.md` | 一条指向 owner 页的入口指针；per-tool 副本经既有再生成 |
| CS-8 | 执行末尾链 | FR-008 的三个载体形态（E-5：`carrier.project` 编译行 / `carrier.project.precompile` 模板 Feedback 指针 / `carrier.standalone` 自包含块） |

**INV-R1**: 名册封闭；`coaching-skills`（不编辑技能定义）与命令面（不承载技能执行提示）不入册，理由记录在 owner 页名册节。
**INV-R2**: 增删成员 = 一次 owner 修订 + 同批守卫更新。

## E-7 Skill Package（技能包，边界对象）

| Field | Type | Rule |
|-------|------|------|
| `contents` | boundary | 技能目录整体：`SKILL.md` 与该目录下的全部分发内容（顶层内容种类 `references/` / `scripts/` / `assets/` / `templates/` / `themes/` / `docs/` / `tests/` / `schema/` 及顶层文件为事实读数，不作封闭成员集） |
| `distribution` | property | 可分发工件；编辑 = 定义变更（非状态） |
| `state` | exclusion | 状态数据 MUST NOT 位于包内 |

## E-8 Functional Definition Occurrence（第二份功能定义发生，测量单位）

| Field | Type | Rule |
|-------|------|------|
| `location` | path | 扫描域 `shared/`、`skills/`、`templates/` 内、owner 页之外 |
| `content` | closed | 复述 (i) 三问判定、(ii) 种类闭集/成员语义、(iii) 属性取值域/缺省、(iv) 声明文法、(v) 规范性触发语句中的提示字面量、(vi) 名册 |
| `excluded` | closed | Shared Strings 行、测试钉住、standalone 自包含块（FR-008 载体）、带节锚的路径指针、日期化记录 |
| `count` | integer | MUST = 0（SC-006） |

**INV-F1**: 计量单位的判定规则与排除清单由 owner 页 § Anchored Definition Counting Unit 落定；本表 E-8 是该节的设计投影，守卫实现引用 owner 页该节，不另行定义（`contracts/owner-page.contract.md` C-012）。

## State Transitions（迁移，无运行时状态机）

| From → To | Owner | Rule |
|-----------|-------|------|
| 无状态 → 有状态 | `improve-skills` | 同一变更：`stateful: true` + E-3（≥1 成员）+ standalone 块；不得只改属性（Edge Cases） |
| 有状态 → 无状态 | `improve-skills` | 同一变更：删属性、声明与 standalone 块；既有 store 中历史状态不迁移、不静默删除 |
| 合并 | `merge-skills` | 目标重判并登记；源状态数据不迁移；遗留状态责任不因合并消失 |

## Validation Rules（守卫断言索引）

| Rule | Gate | Guard |
|------|------|-------|
| 属性取值合法/缺省 | FR-007 | `test_stateful_skill_attribute.py` |
| 声明成对成立 | FR-007 | 同上 |
| owner 页面齐备 | FR-001 | `test_stateful_skill_definition.py` |
| 提示三载体形态与互斥 | FR-008 | `test_stateful_skill_notice.py` |
| 名册义务与指针 | FR-009 | `test_stateful_skill_surfaces.py` |
| 第二份定义 = 0 | FR-010 / SC-006 | 同上 |
| 分发落地 | FR-011 | mirror suite + `test_stateful_skill_fresh_init.py` |
| 零新增机制 | FR-012 / SC-005 | `test_stateful_skill_surfaces.py`（容器审计） |