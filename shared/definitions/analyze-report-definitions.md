# Analyze Report Persistence Definitions(分析报告持久化定义·真源)

> **Single source of truth(单一真源)**: 本文件是 analyze 报告/ledger/digest 持久化契约的唯一 owner(所有者)，框架源在 `shared/definitions/analyze-report-definitions.md`，安装为 `.specify/shared/definitions/analyze-report-definitions.md`（镜像投影，永不手改，经 `scripts/python/sync-mirrors.py` 生成）。任何其他表面 MUST 以「路径（+ 节锚）」引用本文件，MUST NOT 复述其规则表、封闭词表或字段枚举。

## Owner Declaration(所有者声明)

本文件自声明拥有以下持久化契约面，每个面的可判定规则只在本文件出现一次；任何面的增删 MUST 是一次本文件修订加同批守卫更新：

1. 载体根与轮次目录（carrier root and round directories） — 本页 § 1；
2. 持久化报告（persisted report `report.md`） — 本页 § 2；
3. 发现台账（findings ledger `findings.jsonl`） — 本页 § 3；
4. 零发现裁定（zero-finding verdict） — 本页 § 4；
5. 只读边界与获准写面（read-only boundary and sanctioned write surface） — 本页 § 5；
6. 只读证明时序（read-only proof timing） — 本页 § 6；
7. 发现记录最小 schema 与 locus 文法（finding record schema and locus grammar） — 本页 § 7；
8. stable finding ID 规则（stable finding ID rules） — 本页 § 8；
9. disposition 封闭词表与残留行（disposition closed set and residue rows） — 本页 § 9；
10. 跨轮次连续性与 rerun delta（cross-round continuity and rerun delta） — 本页 § 10；
11. 轮次记录 `round.json`（round record） — 本页 § 11。

**双语句子（bilingual core concepts）**:

- **Analyze report(分析报告)**：`<spec-dir>/analyze-reports/round-<NN>/report.md` — 供人与工具按确定性路径定位的一等 Markdown 报告；analyze 阶段的产物判定以该持久化报告/ledger 为对象（阶段日志副本可保留为补充）。
- **Findings ledger(发现台账)**：`<spec-dir>/analyze-reports/round-<NN>/findings.jsonl` — 机器可读 JSON Lines 文件，每行一条 finding 记录；规范面保留的 “findings JSONL” 措辞 MUST 解析到该真实落盘文件 `round-<NN>/findings.jsonl`，MUST NOT 指向不存在的载体。
- **Stable finding ID(稳定发现标识)**：匹配 `^[A-Z]-\d{2}$` 的 finding 标识；跨轮沿用、全局唯一、不复用、不重编号。
- **Disposition(处置)**：finding 生命周期状态的封闭词表 `open` / `fixed` / `deferred` / `rejected`。
- **Round record(轮次记录)**：`<spec-dir>/analyze-reports/round-<NN>/round.json` — 每轮标识、范围、mode、verdict、passes_run、sampling 与增量复检账目的结构化记录。
- **After-text digest(修复后核对摘要)**：`<spec-dir>/analyze-reports/round-<NN>/digest.json` 中按 stable finding ID 键入的 `{locus, after_text, sha256}` 条目。
- **Authoritative round(权威轮)**：该 finding 首次（或经 re-anchor 取代后当前）以 `disposition: "fixed"` 且该轮 digest 条目核对为 `match` 的轮次。

**邻近 owner 指针（adjacent owners，只按路径抵达，不复述其规则）**:

| 主题 | 所有者（owner） |
|------|-----------------|
| analyze 检测 passes / severity 推导 / 验证波 / 报告版式 | `skills/internal/analyze-artifacts/SKILL.md` 与 `skills/internal/analyze-artifacts/references/validation-and-report.md` |
| driver 并发波 / 确定性归并 / 测试预算 | `skills/external/sdd-loop-driver/references/dispatch-recipes.md` 与 `skills/external/sdd-loop-driver/references/efficiency-model.md` |
| 脚本接口契约（CLI 接口面） | `shared/definitions/script-interface-definitions.md` |
| 新目录种类登记（directory governance） | `shared/guidelines/directory-governance.md` |
| 验证词汇 / 门条件 / 闭环判据 | `shared/workflow/acceptance-hardening.md` |

---

## 1. Carrier Roots and Round Directories(载体根与轮次目录)

- **载体根（carrier root）**: `<spec-dir>/analyze-reports/`。载体位于 per-feature spec 目录内，不进入 `.specify/` 顶层运行期 store。
- **轮次目录（round directory）**: 每轮 MUST 使用独立目录 `round-<NN>/`；`<NN>` 为两位零填充轮次号，首轮 `round-01`，新轮号 MUST 等于现存最大 `round-NN` 编号 + 1（`maximum existing round-NN + 1`），以 `round-{n:02d}` 拼写（超过两位时自然增长，不再截断）。
- **四件固定拼写文件**: 每轮目录 MUST 恰含四件固定拼写文件：`report.md`、`findings.jsonl`、`digest.json`、`round.json`。
- **保留（retention）**: 既有 `round-NN/` 目录 MUST NOT 被覆盖、修改或删除；无自动清理上限；每轮记录永久（permanent）按路径/轮次可检索。
- **错误与损坏**: 目标路径已存在但格式损坏、或写入与既有轮冲突时，MUST 显式报错并保留原文件，MUST NOT 静默覆盖。
- **轮次发现**: 目标轮次默认取 `<spec-dir>/analyze-reports/` 下现存最大 `round-NN` 编号；`analyze-reports/` 或目标 `round-<NN>/` 缺失 MUST NOT 被读作零 finding。

## 2. Persisted Report(持久化报告 `report.md`)

- analyze MUST 把人类可读 Markdown 报告持久化为 `<spec-dir>/analyze-reports/round-<NN>/report.md`（非空一等文件，MUST NOT 只停留在阶段日志或对话正文）。
- `report.md` MUST 含：findings 主表（每条 finding 一行；主表第一列承载 finding ID）、覆盖 / 特性联动 / 宪章对齐摘要、systemic observations、metrics、存在前轮时的 rerun delta，以及零 finding 时的检测/抽样证据。
- **报告与 ledger 一致性**: 报告主表 findings ID 集合 MUST 与 `findings.jsonl` 的 finding ID 集合相等（ID-set equality）。
- analyze 阶段的产物判定以本持久化报告/ledger 为对象；阶段日志副本可保留为补充，不再作为唯一产物。

## 3. Findings Ledger(发现台账 `findings.jsonl`)

- analyze MUST 把结构化 finding 记录持久化为 `<spec-dir>/analyze-reports/round-<NN>/findings.jsonl`：真实 JSON Lines 文件，每行恰一条 JSON 对象 finding 记录。
- **零 finding 轮（zero-finding round）**: `findings.jsonl` MUST 存在且为 0 行。
- 规范面保留的 “findings JSONL” 措辞 MUST 解析到该真实落盘文件 `round-<NN>/findings.jsonl`，MUST NOT 指向不存在的载体。
- ledger 是 finding ID、severity、locus、disposition 与轮次来源的机器可读来源；ledger 记录集合 MUST 与报告主表一致。

## 4. Zero-Finding Verdict(零发现裁定)

- 检测通过零条 finding 时，`report.md`、`findings.jsonl`（存在且 0 行）、`digest.json`（`"entries": {}`）与 `round.json` MUST 全部存在。
- 显式零结论 MUST 由 `round.json` 的 `verdict: "zero-findings"`、`passes_run`（运行的检测 pass 清单）与 `sampling`（抽样/证据范围）承载，并在 `report.md` 中呈现显式零 finding 陈述。
- 缺文件（根本没有 `analyze-reports/` 或 `round-<NN>/`，或四件文件任一缺失）MUST NOT 被读作零 finding；零 finding 与非零 finding 的 `verdict` 取值 MUST 与 ledger 条目数一致（0 条 finding ↔ `zero-findings`；非空 ledger ↔ `findings`）。

## 5. Read-Only Boundary and Sanctioned Write Surface(只读边界与获准写面)

- analyze 对分析对象产物 MUST 保持严格只读（strictly read-only on analysis artifacts）：`requirements.md`、`plan.md`、`tasks.md`、`checklists/`、feature registry（`.specify/features.md`、`.specify/features/<ID>.md`）、`.specify/constitution.md` — 不改写、不删除。
- **获准写面（sanctioned write surface）**仅限：`<spec-dir>/analyze-reports/round-<NN>/` 下的 `report.md`、`findings.jsonl`、`digest.json`、`round.json` 四件文件，以及既有 Wrap-up 记账（Run Determination / Exec Quant / Feedback Record）。其余任何路径写入即违规。
- 本特性 MUST NOT 新增守护进程、常驻服务或 `.specify/` 顶层运行期 store（`runtime-store-layout` 不变）。

## 6. Read-Only Proof Timing(只读证明时序)

- validation wave 的只读证明（分析仓库 `git status --porcelain` 未变化）MUST 先于持久化写盘（before persistence writes）执行；持久化落盘（report/ledger/digest/round record）MUST 发生在只读证明通过之后。
- 证明 MUST NOT exclude declared paths（MUST NOT 以排除声明路径的方式保留“工作树干净”），MUST NOT weaken（不得削弱）只读保证。
- 既有 validation wave 方法正文归 `skills/internal/analyze-artifacts/references/validation-and-report.md`，本页不复述。
