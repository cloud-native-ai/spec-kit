# Pinning Guidelines(钉住行为指导)

> **Owner**: 本页是钉住方法论的行为指导;语义与阈值归定义层 owner `.specify/shared/definitions/pinning-definitions.md`(单一定义源),本页只把定义层判据转化为决策分支,以「路径(+ 节锚)」指向 owner,MUST NOT 复述其闭集或数值字面量。

## Decision Branches(决策分支)

六个分支,每个终结于一个可执行动作;分支按序适用。

### (a) When to pin(何时该钉)

- 证据先于缺陷:先有观测症状(既有读数或门的失败)才钉;无观测症状 → 不钉(缺席按 109 owner 的读取状态推导记录,不作缺陷)。
- 位置免疫的琐碎规则不以散文钉——「散文钉」(prose pin)的定义见 FR-007(5):以散文为唯一钉,既无具体契约句、也无 owner 指针;契约行与指针是 FR-004 的合法钉形态,不属于散文钉。
- 可完全机械判定者改走分支 (f) 的 L3 可执行钉;散文至多留契约行 + 指针。
- **动作**:写下症状证据指针(既有读数或门的失败路径);无可指者停手(不钉)。

### (b) Which layer(在哪一层钉)

- 按规则类型与消费时刻选层;层令牌经 owner 指针抵达——`.specify/shared/definitions/pinning-definitions.md` § Layer Model(层模型)。本页不复述令牌集合。
- **动作**:在 owner 的层令牌集合中选定一个令牌并写入放置记录。

### (c) How many times(钉几次)

- 单一 owner 语句 + 决策点重述的形态;不以数量代替形态;内容复制是被禁止的反模式(owner 的反模式清单)。
- **动作**:产出 1 个 owner 语句位 + 每个决策点 1 处问题时刻重述(指针 / 契约行形态)。

### (d) Verify no longer ignored(如何验证不再被忽略)

- 按 owner 页的可观测判据取既有读数与既有门的读数——`.specify/shared/definitions/pinning-definitions.md` § Observability(可观测判据)。缺席不读为成功。
- **动作**:记录一次读数(命令 + 结果指针),或在缺席时按 109 的读取状态如实记录。

### (e) Co-exist with the L1 budget(与 L1 预算共存)

- 先把细节下推到 L2 / L3 并在 L1 保留契约行与指针。
- 以形状门 owner 裁决收口:`.specify/skills/improve-skills/scripts/skill-shape.py`;不得静默超出。
- **动作**:执行形状门读一次并以退出码收口(或按 improve-skills Hard Constraints 记录例外)。

### (f) Switch to an L3 executable pin(何时改判为 L3 可执行钉)

- 可完全机械判定的规则(枚举 / 格式 / 计数)走 L3 可执行钉(Program-First);散文只留契约行与指针。
- **动作**:在既有门禁 / 测试机制内落一个确定性检查,并由测试字面量钉住 owner 判据。

## Boundary(边界)

- 决策分支只引用定义层事实,不复制任何闭集表、阈值或枚举;机械扫描(复用定义层 owner 声明的计量单位)是验收证据,人工抽查仅作辅助。
- 机制与预算归各机制 owner(`.specify/skills/improve-skills/references/skill-slimming-principles.md`、`.specify/skills/improve-skills/scripts/skill-shape.py`),本页不复述。