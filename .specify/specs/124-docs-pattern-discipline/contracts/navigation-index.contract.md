# Contract: R2 导航与索引纪律（navigation-index）

**Feature**: 124-docs-pattern-discipline → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**FR 覆盖**: FR-012, FR-013, FR-014, FR-015, FR-016
**载体**: `docs/concepts/documentation-model.md` § R2（运行时唯一 owner；本契约是设计来源）

本契约规定 R2 的声明规则、索引可达规则、链接规则、单一索引裁决与 reconcile 维护义务。R2 主体集的边界（notes / archive / 生成物）按 requirements A-03 读取，本契约不复述其成员表。

## 条款

- **C-12** (declaration form): docs 空间正式文档 MUST 在开头（复用既有 reader 面的非空行窗口——窗口常量归既有引擎 `scripts/python/doc-consistency-check.py` 的 reader 面，按指针；owner 页 R2 节 MUST NOT 重列窗口数值，analyze 修复）声明两条非空行——`**Readers**:` 与 `**Reading scenario**:`（Purpose 由 Reading scenario 行承载其目的与触发场景）；MUST NOT 引入第三套并行声明形式，也不存在「等价扩展」通道。可复算判据（复用既有引擎的 reader 面）：受检文档零 finding；无声明文档判 `reader-declaration-missing`。(FR-012)
- **C-13** (index reachability = transitive closure; orphan predicate): 每个 docs 空间正式文档 MUST 可被索引到达；**到达性判定 = 索引链传递闭包**（唯一判法，analyze 修复，2026-12-11）：**源集** = 根入口 `README.md` ∪ 全部 `index.md`；**可达集 R** = 源集沿「索引节点文件级链接」的传递闭包（目录链接 / 纯锚点 / 外部 URL 不产生边）；**孤儿谓词** orphan(D) ⟺ D ∈ 正式文档集（A-03）∧ D ∉ R。根入口与索引节点是源集成员（恒在 R 内、免到达性义务）；「根入口索引全部 `docs/`」是经区域索引链的**覆盖义务**，不是逐文件直链义务。新增文档 MUST 在同一次变更中挂到索引上；本仓不新建 `docs/index.md`。可复算判据：按上述谓词逐文档判定；孤儿夹具（含 A↔B 无起点循环）判红；变更集文档相对冻结基线零新增（方向 = `current − baseline`）。(FR-013)
- **C-14** (resolvable links): 跨文档引用 MUST 路径可解析（相对链接）且锚点 **MUST** 指向稳定标题——义务强度为 MUST（与 owner 页文本、任务行同强度，analyze 修复：消除 MUST / SHOULD 漂移）；验证方式为评审维度（锚点完整性不纳入机械检查——plan 已裁定，A-07）。引用断裂 MUST 在 `/speckit.docs` 的 reconcile 中被检出——机械最低面是既有 broken-link 检查（`docs-utils.py --action validate`，相对链接目标缺失即检出，锚点在检查中剥离）。断链修复沿用既有 `fix-links` / collateral repair 动作，不引入第二套修复机制。(FR-014)
- **C-15** (single machine-readable index — ownership layering): 单一机器可读索引 MUST 有且只有一个 owner。**所有权分层（唯一读法；analyze 修复，2026-12-11）**：**索引面 owner（唯一）= docs 根索引层**——根入口 `README.md` 的分层导航（经索引链覆盖全部 `docs/`，C-13）加各区域 `index.md`；**R2 规则的规范正文 owner = `docs/concepts/documentation-model.md` 的 R2 节（唯一，C-17）**；create-docs 的 Desired-State Baseline 是「根入口 = `README.md`、覆盖全部 `docs/`」**事实**的 owner（按指针）——它不是 R2 规则的所有权声明，也不构成第二 owner；**维护者** = `/speckit.docs` 的 reconcile（维护者不是 owner）。`.specify/instructions.md` 的 **Documentation Map** MUST NOT 被维护为第二份全量索引——它的角色保留为环境级「关键文档指针表」，其生成/刷新归其既有生成流程；即 `/speckit.instructions` 生成、`/speckit.docs` 只按既有句 dispatch、不直接编辑兼容指令别名。Agent 导航 MUST 经由该单一索引，而非整树扫描。owner 正文的 R2 节 MUST 以逐字标题行 `## R2 Navigation and Index Discipline` 开头，并以一条裁决句点名该唯一索引、显式写明 Documentation Map 的非第二索引角色；裁决句 MUST 逐字含 `The docs root index layer is the single machine-readable index.`，角色句 MUST 逐字含 `The Documentation Map is not a second full index`——这些字面量是守卫面 5 的解析地标（测试钉值）。**可复算判据**：按 requirements § 度量口径的 **SC-006 计数对象**（一句正面指派命名面为「全量机器可读索引」/其唯一 owner 的句子；规范句与描述式裁决句均计入，规范语气不是门槛；句子级计数；反面角色句与「根入口定义」事实句不计）计数 = 1。(FR-015)
- **C-16** (reconcile maintains the index): 索引 MUST 由 `/speckit.docs` 的 reconcile 维护（而非人工记忆）：reconcile 的 desired state MUST 包含「新增/移动文档挂到根入口或其区域 `index.md`」与「缺失区域 `index.md` 的收敛动作」；索引一致性 MUST 有机械检查（孤儿检查 + 索引链接可解析 + 声明存在）。可复算判据：命令/技能文本含该义务的指针接线（C-18）；机械检查存在且夹具判红。(FR-016)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-12 | FR-012 | `test_docs_pattern_discipline.py` 的声明面（夹具红 + 变更集文档绿）；引擎 reader 面输出 |
| C-13 | FR-013 | 索引面（孤儿夹具红——传递闭包谓词 + 变更集相对基线零新增）；`test-evidence/` 冻结基线；SC-005 证据 |
| C-14 | FR-014 | 链接面（断链夹具经 `--action validate` 判 `broken-link` 红 + 变更集链接全解析） |
| C-15 | FR-015 | owner 节裁决句定位 + SC-006 计数检索记录（计数对象按 requirements § 度量口径）；Map 角色句 |
| C-16 | FR-016 | `templates/commands/docs.md`、`skills/external/create-docs/SKILL.md` 的义务接线定位记录（`test-evidence/sc-005-wiring.txt`，SC-005 证据）；索引机械检查 = `test_docs_pattern_discipline.py`（face 2） |

## 守卫义务

- 声明面 MUST 复用既有引擎语义（引擎的非空行窗口常量、两行标记、值非空），MUST NOT 在守卫内重建第三套标记语法或重列窗口数值。
- 索引面 MUST 以 **C-13 的传递闭包判据**（源集 = 根入口与全部 `index.md`；文件级链接；孤儿谓词）判定可达性；循环互链但无索引起点仍判孤儿（requirements Edge Cases）。
- 链接面的断链反例 MUST 在夹具树上构造并经由既有 `docs-utils.py` 的 `broken-link` 语义判定，MUST NOT 在守卫内复制链接解析实现。
- 单一索引裁决句与 Map 角色句的机械地标归守卫第五面（owner-landmark）；语义叙述一致性归评审维度。
