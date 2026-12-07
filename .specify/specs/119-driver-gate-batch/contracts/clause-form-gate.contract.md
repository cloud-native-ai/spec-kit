# Contract: clause-form-gate（plan/tasks 条款形态 advisory）

**Feature**: 119 | **Spec**: `../requirements.md`
**性质**: 行为契约（引擎输出面）。加法发现；不改变阶段 decision、退出码与既有检查严重度。

**C-101** 当 `--stage` 解析为 `plan` 或 `tasks` 时，引擎 MUST 遍历 spec 目录下 `contracts/` 中的每个常规文件，对其调用 `clause_extract.form_of()` 与条款抽取；`.md` 与 YAML/OpenAPI 契约同等待遇。`contracts/` 缺失或为空时不产生 `clause-form` 发现；`--stage requirements` MUST NOT 扫描 contracts。 (FR-001)

**C-102** 对形态为 `md-none` 或可抽取条款数为 0 的文件，引擎 MUST 产生恰好一条发现，携带检查名 [[STR-001]]、spec 相对路径、形态字面量、条款数与确定性的豁免行号（存在条款定义时取第一条定义行，否则取第 1 行）。 (FR-001)

**C-103** 不可读的契约文件 MUST 沿用门禁既有输入错误语义（退出码 2），MUST NOT 降级为 advisory。 (FR-001)

**C-104** [[STR-001]] 发现 MUST 携带 roster 策略中声明的 `advisory` 严重度；它 MUST NOT 改变阶段 decision（无 blocking 发现时保持 `pass`）、MUST NOT 改变退出码、MUST NOT 在 `--strict` 下阻挡——blocking 谓词 MUST 读取 roster 的 strict 豁免声明，且既有 advisory 的 strict 行为逐字不变。 (FR-002)

**C-105** 该发现 MUST 只能经既有 `--waive CHECK:REL_PATH:LINE` 逐行豁免；waived 计入既有 `waived` 摘要；MUST NOT 新增豁免通道。 (FR-002)

**C-106** 发现记录 MUST 保持既有五键（`check`、`severity`、`path`、`line`、`message`），MUST NOT 新增键；namespace 读取缺口的分辨信息由 message 承载。 (FR-001/FR-003)

**C-107** 形态为 `md-none` 但文件含有非 `C-` 命名空间条款定义记号（遗留 `[A-Z]{2,4}-\d{2}` 形态）时，发现 MUST 命名为 namespace 读取缺口、点名观察到的命名空间前缀，并指向命名空间迁移的 owner（`.specify/register.md` 的 `REC-080-03` 行）；MUST NOT 报成「无条款形态」。 (FR-003)

**C-108** 形态可识别且可抽取条款数 ≥1 的契约 MUST NOT 产生 [[STR-001]] 发现。 (FR-001)

**C-109** 检查名与其严重度/strict 策略 MUST 在 `shared/declarations/facts/driver-gate-roster.yaml#/statement` 中声明一次；引擎与测试 MUST 读取该声明，MUST NOT 在第二处硬编码该名称或严重度。既有检查的名称与严重度保持原样。`efficiency-model.md` § 6.4 的既有 strict 语句 MUST 以指针方式容纳该豁免（例如「roster 声明 strict 豁免的检查除外」），MUST NOT 复述豁免名单。 (FR-004)

**C-110** advisory 消息 MUST 指向升级条件 owner 段落（`skills/external/sdd-loop-driver/references/efficiency-model.md` § 6.6），E1 `recurrence-two-lines` 与 E2 `downstream-anomaly-attribution` 在该段定义一次，MUST NOT 在第二个 owner 重复枚举。 (FR-005)

**C-111** 本特性 MUST NOT 自动升级该 advisory；升级只能由一次具名后续变更在 E1 或 E2 成立后执行。 (FR-005)

**C-112** 阶段扫描 MUST NOT 改变任何既有检查的行为、严重度、输出键或裁决；既有单元 fixture 的基准读数保持有效，唯一允许的差异是 `md-none`/零条款 fixture 上新增的 advisory 计数。 (FR-021)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-101/C-102/C-103/C-108 | FR-001 | 新单元测试 `test_pre_analyze_clause_form.py`：md-none、遗留命名空间、干净契约、requirements 不扫描、不可读文件 exit 2 |
| C-104/C-105 | FR-002 | strict 不阻挡、waive 生效、summary 计数 |
| C-106/C-107 | FR-003 | namespace 缺口点名与 owner 指针 |
| C-109 | FR-004 | roster 声明结构契约测试 |
| C-110/C-111 | FR-005 | §6.6 段落在场断言 + 消息指针断言 |
| C-112 | FR-021 | 既有 `tests/unit/test_pre_analyze_check.py` 在调整 fixture 后全绿 |