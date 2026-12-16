# Contract: 一等持久化载体（persistence-carrier）

**Feature**: 126-analyze-report-persistence → Feature 126 Analyze Report Persistence（分析报告持久化）
**FR 覆盖**: FR-002, FR-003, FR-004, FR-005, FR-010
**载体**: `<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`（路径契约由 owner 文档 `shared/definitions/analyze-report-definitions.md` 承载，本契约是设计来源）

本契约固定 analyze 持久化载体的路径/文件拼写、零 finding 落盘、报告与 ledger 一致性与只读边界。

## 条款

- **C-01** (carrier root and round directory): 持久化载体根 MUST 为 `<spec-dir>/analyze-reports/`；每轮 MUST 使用独立目录 `round-<NN>/`，`<NN>` 为两位零填充轮次号（首轮 `01`；新轮号 = 现存最大 `round-NN` 编号 + 1）；每轮目录 MUST 恰含四件固定拼写文件：`report.md`、`findings.jsonl`、`digest.json`、`round.json`；既有 `round-NN/` 目录 MUST NOT 被覆盖、修改或删除，无自动清理上限（永久可检索）；目标路径已存在/格式损坏时 MUST 显式报错并保留原文件。载体位于 per-feature spec 目录内，不进入 `.specify/` 顶层运行期 store（A-03、A-14）。(FR-002, FR-010)
- **C-02** (human-readable report): analyze MUST 把人类可读 Markdown 报告持久化为 `<spec-dir>/analyze-reports/round-<NN>/report.md`（非空一等文件，MUST NOT 只停留在阶段日志或对话正文）；报告 MUST 含 findings 主表（每条 finding 一行）、覆盖/特性联动/宪章对齐摘要、systemic observations、metrics、存在前轮时的 rerun delta 与零 finding 时的检测/抽样证据；报告主表与 ledger 的 finding ID 集合 MUST 一致；analyze 阶段的产物判定以本持久化报告/ledger 为对象（阶段日志副本可保留为补充）。(FR-002, FR-003)
- **C-03** (machine-readable JSONL ledger): analyze MUST 把结构化 finding 记录持久化为 `<spec-dir>/analyze-reports/round-<NN>/findings.jsonl`（真实 JSON Lines 文件：每行恰一条 JSON 对象 finding 记录；零 finding 轮该文件存在且为 0 行）；规范面保留的 “findings JSONL” 措辞 MUST 解析到该真实落盘文件（`round-<NN>/findings.jsonl`），MUST NOT 指向不存在的载体；ledger 是 finding ID、severity、locus、disposition 与轮次来源的机器可读来源；ledger 记录集合 MUST 与报告主表一致。(FR-003, FR-005)
- **C-04** (zero-finding verdict persisted): 检测通过零条 finding 时，`report.md`、`findings.jsonl`（存在且 0 行）、`digest.json`（`"entries": {}`）与 `round.json`（`"verdict": "zero-findings"`）MUST 全部存在；显式零结论 MUST 由 `round.json` 的 `verdict: "zero-findings"`、`passes_run`（运行的检测 pass 清单）与 `sampling`（抽样/证据范围）承载并在 `report.md` 呈现；缺文件（根本没有 `analyze-reports/` 或 `round-<NN>/`）MUST NOT 被读作零 finding。(FR-005)
- **C-05** (read-only boundary and sanctioned write surface): analyze 对分析对象产物（`requirements.md`、`plan.md`、`tasks.md`、`checklists/`、feature registry、`.specify/constitution.md`）MUST 保持严格只读（不改写、不删除）；获准写面仅限 `<spec-dir>/analyze-reports/round-<NN>/` 下声明的 report/ledger/digest/round record 文件与既有 Wrap-up 记账（Run Determination / Exec Quant / Feedback Record）；本特性 MUST NOT 新增守护进程、常驻服务或 `.specify/` 顶层运行期 store（`runtime-store-layout` 不变）；其余任何路径写入即违规。(FR-004)
- **C-06** (read-only proof timing): validation wave 的只读证明（分析仓库 `git status --porcelain` 未变化）MUST 先于持久化写盘执行；持久化落盘（report/ledger/digest/round record）MUST 发生在只读证明通过**之后**；证明 MUST NOT 以排除声明路径的方式保留“工作树干净”，MUST NOT 削弱只读保证（A-07）。(FR-004)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-01 | FR-002, FR-010 | 路径定位 + 轮次编号/保留 fixture |
| C-02 | FR-002, FR-003 | 报告存在非空 + 主表与 ledger ID 集合一致断言 |
| C-03 | FR-003, FR-005 | JSONL 逐行解析 + 零 finding 0 行 + “findings JSONL” 指向真实文件 |
| C-04 | FR-005 | 零 finding 四件文件与 verdict/passes_run/sampling 断言 |
| C-05 | FR-004 | 运行前后分析对象字节比对 + 写入路径清单 |
| C-06 | FR-004 | 只读证明先于落盘 + 证明不含路径排除 |
