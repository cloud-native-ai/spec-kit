# Analyze Report Persistence Definitions(分析报告持久化定义·真源)

> **Single source of truth(单一真源)**: 本文件是 analyze 报告/ledger/digest 持久化契约的唯一 owner(所有者)，框架源在 `.specify/shared/definitions/analyze-report-definitions.md`，安装为 `.specify/shared/definitions/analyze-report-definitions.md`（镜像投影，永不手改，经 `.specify/scripts/python/sync-mirrors.py` 生成）。任何其他表面 MUST 以「路径（+ 节锚）」引用本文件，MUST NOT 复述其规则表、封闭词表或字段枚举。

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
11. 轮次记录 `round.json`（round record） — 本页 § 11；
12. after-text digest 与核对判决（after-text digest and verification verdicts） — 本页 § 12。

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
| analyze 检测 passes / severity 推导 / 验证波 / 报告版式 | `.specify/skills/internal/analyze-artifacts/SKILL.md` 与 `.specify/skills/internal/analyze-artifacts/references/validation-and-report.md` |
| driver 并发波 / 确定性归并 / 测试预算 | `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` 与 `.specify/skills/sdd-loop-driver/references/efficiency-model.md` |
| 脚本接口契约（CLI 接口面） | `.specify/shared/definitions/script-interface-definitions.md` |
| 新目录种类登记（directory governance） | `.specify/shared/guidelines/directory-governance.md` |
| 验证词汇 / 门条件 / 闭环判据 | `.specify/shared/workflow/acceptance-hardening.md` |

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
- 既有 validation wave 方法正文归 `.specify/skills/internal/analyze-artifacts/references/validation-and-report.md`，本页不复述。

---

## 7. Finding Record Schema and Locus Grammar(发现记录最小 schema 与 locus 文法)

- 每条 `findings.jsonl` 行的 JSON 对象 MUST 至少携带以下最小必填字段：`id`、`category`、`severity`（封闭集 `CRITICAL` / `HIGH` / `MEDIUM` / `LOW`）、`claim`（非空）、`locations`（至少一处 locus 的非空列表）、`evidence`（非空）、`disposition`（§ 9 封闭词表）、`status`（封闭集 `new` / `carried` / `residue`，表示本轮来源）与 `round`（整数，等于目标轮次号）。
- `category` MUST 为非空字符串且以 ASCII 字母开头；ID 的类别前缀 MUST 等于 `category` 首字母的大写（例如 `inconsistency` ↔ `I-01`）；不一致判 `id-category-mismatch`。
- **条件字段 `reason`**: `disposition` 为 `deferred` 或 `rejected` 时必须非空；全部 residue row（`status: "residue"`）必须非空；其余 disposition 的 `reason` 可省略或空串。
- **C/H 验证字段**: 严重级别为 `CRITICAL` 或 `HIGH` 的 finding MUST 携带 `validation` 对象（任何 finding 若携带则同样校验形状），键集恰为 `verdict`（封闭集 `confirm` / `downgrade` / `reject`）、`basis`、`evidence_supported`、`evidence_not_supported`（后三者非空字符串）；缺失或畸形判 `invalid-validation`。
- **locus 文法**: 每个 locus MUST 为 `<repo-relative-path>:<1-based-line>`（仓库根相对路径 + 冒号 + 1 起始行号）：路径不含换行、非空、非绝对路径；按最后一个冒号（last colon）切分路径与行号；行号为十进制数字且大于 0；解析时相对 `--repo` 仓库根解析。畸形 locus 判 `invalid-location`。
- **status × disposition 组合**: `new` 与 `carried` 允许四种 disposition；`residue` 行仅允许出现在 `mode: "c-h-only"` 轮次且必须带非空 `reason`；上一轮已关闭行（`fixed` / `rejected`）在后续轮 MUST 保持 disposition 不变且 `status: "carried"`。
- **same-finding 判定（跨轮身份谓词）**: 跨轮沿用同一 ID 时，`category` 与 `claim` MUST 与上一轮同 ID 行逐字相同；变化即判 `id-reassigned`（同一 ID 不得分配给不同 finding）。ID 唯一性范围 = 该 `<spec-dir>/analyze-reports/` 下全部轮次历史。

## 8. Stable Finding IDs(稳定 finding ID)

- `id` MUST 匹配 `^[A-Z]-\d{2}$`：单个大写类别首字母 + 两位零填充序号（如 `C-01`、`H-02`、`I-01`），不带 scope 字母前缀或 scope 编号。
- 同一 ledger 内 ID MUST 唯一；跨轮次全局唯一；一旦分配给某 finding MUST NOT 复用给另一 finding、MUST NOT 重编号；新 finding MUST 取该前缀下未被占用的最小新序号（01…99）。
- 重复 ID 判校验失败 `dup-id`，绝不覆盖旧行；每个前缀的两位序号上限为 99，耗尽时 MUST 以校验失败（不分配超出两位的数字、不复用旧 ID）结束，MUST NOT 放宽 ID 形态。
- 第 N+1 轮 MUST 读取已持久化上一轮 ledger（MUST NOT 依赖会话记忆）；同一 finding 沿用上一轮 ID 且不得以 `status: "new"` 重列（`prior-id-relisted`）；上一轮 ledger 的每个 ID MUST 在本轮 ledger 出现（`prior-id-lost`）。

## 9. Dispositions and Residue Rows(处置封闭词表与残留行)

- 每条 finding 行 MUST 携带 `disposition`，取值 MUST 来自封闭词表 `open` / `fixed` / `deferred` / `rejected`；词表增删 MUST 修订本 owner 页。
- `deferred` 与 `rejected` MUST 携带非空 `reason`；`fixed` 声明 MUST 具备经 digest 核对为 `match` 的同轮条目（§ 10）。**声明 `fixed` ≠ 计入 fixed/Resolved**: 缺条目（missing-digest）、`stale`、`invalid` 或 `unverified` 标记均 MUST NOT 计为 fixed、MUST NOT 计入 Resolved、MUST NOT 关闭门禁。
- **C/H-only residue rows**: `mode: "c-h-only"` 的轮次 MUST 把上一轮所有 `open` 且严重级别为 `MEDIUM` / `LOW` 的 finding 作为 residue row 列入 ledger（同 ID、`status: "residue"`、封闭词表内 disposition、非空 `reason`）；residue row 集合 MUST 与上一轮 open `MEDIUM` / `LOW` 集合相等（缺一判 `residue-missing`、多一判 `residue-extra`），否则该轮 MUST NOT 被读作关闭门禁；notes 文件的散文残留不构成门禁输入。`c-h-only` 需要存在上一轮（round 1 使用 `c-h-only` 判 `mode-invalid`）。

## 10. Cross-Round Continuity and Rerun Delta(跨轮连续性与 rerun delta)

- **沿用与保留**: 同一 finding 跨轮沿用上一轮 ID（`status` 为 `carried` 或 `residue`），不得铸造新 ID、重编号或作为 New 列出；上一轮每个 ID 必须在本轮出现（误报以 `rejected` + 理由保留历史，不得静默删除）。上一轮已关闭的 finding（`disposition: "fixed"` 或 `"rejected"`）在本轮 MUST 以 `status: "carried"`、`round: N+1` 保留，disposition 保持不变（`rejected` 保留非空 `reason`）；保留的 `rejected` 行不要求 digest 条目。
- **权威轮（authoritative round）**: 权威轮 = 该 ID 首次以 `disposition: "fixed"` 且该轮 digest 条目核对为 `match` 的轮次（经 re-anchor 后当前权威轮被新权威轮取代）；权威轮条目 = 该轮 `digest.json` `entries[ID]`（三键 `{locus, after_text, sha256}`，其中 `after_text` 为 locus 处修复后该行去行终止符原文、`sha256` 为其 UTF-8 字节的小写 hex SHA-256）。`round.json` 的 `digest_authority[ID]` 记录当前权威轮号（整数）或 `null`（无权威轮）。
- **digest_provenance 标记（R-02 marker 落点）**: 每个 `disposition: "fixed"` 的 ledger ID MUST 在 `round.json` 的 `digest_provenance` 中携带标记，取值封闭为 `supplied` / `carried-authoritative` / `carried-unverified`；标记 MUST NOT 写入 `digest.json` 条目（条目键集恒为 `locus`、`after_text`、`sha256` 三键，多出任何键判 `invalid`）。`unverified` 是条目标记而非 digest verdict；digest verdict 封闭集保持四值（`match` / `stale` / `missing-digest` / `invalid`）。
- **有权威轮时**: 保留 `fixed` 行的携带条目 MUST 与权威轮条目逐字相同（`carried-authoritative`，byte-identical，逐字节相同）或其为本轮提交的新结构有效且核对为 `match` 的条目（`supplied`，differing 且 `match` → re-anchor 取代旧权威轮、本轮成为新权威轮、Resolved 恢复）。携带条目与权威轮不一致且不构成 re-anchor 判 `invalid`（`carried-entry-mismatch` / 校验失败，不计 fixed）；携带条目对当前文件核对仍为 `match` → Resolved 跨后续轮持久，`stale` → Carried over。
- **无权威轮分支**: 上一轮 `fixed` 声明从未搭配过 `match` 时，保留行仍计 Carried over（不计 Resolved）；其 `digest_provenance` 标记为 `carried-unverified`，若有最近一次 `fixed` 声明轮次的条目则 MUST 原样携带该条目并标 `unverified`（不构成 `match` 关闭证据、不关闭门禁）；若该轮无条目（missing-digest）则无条目可携带。本轮 MAY 为该 ID 补交一条新的结构有效条目（标记 `supplied`），核对为 `match` 时本轮成为首个权威轮（Resolved 在本轮成立），否则仍计 Carried over。
- **R-01 补交判别**: 当“原样携带的 unverified 条目”与“本轮新补交的有效条目”字节相同时，唯一判别位是 `round.json` `digest_provenance[ID]`：`carried-unverified` 表示原样携带（不构成关闭证据），`supplied` 表示本轮新补交（有效且 `match` 则成为首个权威轮或 re-anchor）。同字节条目按不同标记产生确定且不同的判定。
- **rerun delta 三桶互斥**: **New** = 本轮首次出现（前轮不存在）的 ID（新 ID 即使本轮声明 `fixed` + digest `match` 也只归 New，不计入 Resolved）；**Resolved** = 上一轮已存在 ID 中，(i) 本轮 `disposition: "fixed"` 且本轮 digest 核对为 `match` 的 ID，或 (ii) 存在权威轮并按 `status: "carried"` 保留且携带条目核对仍为 `match` / re-anchor `match` 的 ID（Resolved 跨后续轮持久）；**Carried over** = 前后两轮均出现、本轮未获有效 `fixed` 证据且 disposition 非 `rejected` 的 ID；保留的 `rejected` 行排除出 New / Carried over / Resolved 三桶（`excluded_rejected`）。只有带 `fixed` disposition 且带通过核对 digest 证据的 finding 才可计入 Resolved；缺 digest / `stale` / `invalid` / `unverified` 的 `fixed` 声明归 Carried over。

## 11. Round Record(轮次记录 `round.json`)

- `<spec-dir>/analyze-reports/round-<NN>/round.json` MUST 为 JSON 对象，必填字段：
  - `schema_version`：整数 `1`；
  - `round`：整数，与目录 `<NN>` 一致；
  - `recorded_at`：ISO-8601 UTC 时间戳；
  - `mode`：`full` | `c-h-only`；
  - `verdict`：`findings` | `zero-findings`（与 ledger 条目数一致：0 条 ↔ `zero-findings`，非空 ↔ `findings`）；
  - `scope`：轮次输入范围标识（非空字符串）；
  - `passes_run`：检测 pass 清单（非空字符串列表，零 finding 仍须携带）；
  - `sampling`：零 finding 抽样/证据范围（非空字符串或非空对象/列表，每轮必填）；
  - `touched_loci`：`path:line` locus 字符串列表；
  - `reused_domains`：条目形如 `{"path": "<仓库相对路径>", "sha256": "<文件字节 SHA-256 小写 hex>"}` 的列表；
  - `carried`：逐 `status: "carried"` finding 的 `{"id", "disposition", "reason"}` 列表（与 ledger 的 carried 行一一对应，`reason` 与 ledger 行一致）。
- **条件字段**: 当存在 `disposition: "fixed"` 的 ledger 行时，`round.json` MUST 同时携带 `digest_provenance`（每个 fixed ID 的标记，封闭集 `supplied` / `carried-authoritative` / `carried-unverified`）与 `digest_authority`（每个 fixed ID 映射权威轮整数或 `null`）；缺失或与预期不符判 `digest-provenance-missing` / `digest-authority-missing` / `digest-authority-mismatch`。
- **增量复检与永久保留**: 增量复检轮 MUST 把 `touched_loci`、`reused_domains` 与逐 carried finding 的 `disposition` / `reason` 持久化到该轮 `round.json`（MUST NOT 只写在对话里）；每轮记录永久（permanent）按路径/轮次可检索；新一轮 MUST NOT 销毁、覆盖或修改上一轮目录，无自动清理（无自动清理上限）。增量复检方法归 `.specify/skills/internal/analyze-artifacts/SKILL.md` § Incremental re-check protocol；规则正文归本页。
- **检查器指针**: 确定性判定由 `.specify/scripts/python/analyze-report-check.py`（镜像 `.specify/scripts/python/analyze-report-check.py`）按 `--spec-dir <spec-dir> [--round <NN>] [--repo <repo-root>] [--json]` 只读给出；本页拥有规则语义，脚本行为事实 owner 为代码。

## 12. After-Text Digest and Verification Verdicts(修复后核对摘要与核对判决)

- **digest 文件（schema）**: 每轮 MUST 持久化 `<spec-dir>/analyze-reports/round-<NN>/digest.json`（JSON 对象），结构 MUST 为 `{"schema_version": 1, "round": <NN>, "entries": {"<ID>": {"locus": "<repo-relative-path>:<line>", "after_text": "<line text>", "sha256": "<hex>"}}}`；`entries` MUST 按 stable finding ID 键入，与 ledger 使用同一 ID 空间（不另立第二套 ID）；`round` 为整数且与目录 `<NN>` 一致；digest 证据 MUST 随同轮 ledger 一同可查，MUST NOT 只存在于报告叙述或对话中。
- **locus**: MUST 遵守 § 7 的 locus 文法（`<repo-relative-path>:<1-based-line>`，按最后一个冒号切分，无区间）。
- **after_text**: locus 处修复后当前行的原文，**去除行终止符**（line terminator stripped），**保留首尾空白逐字比较**（whitespace preserved verbatim）。
- **sha256**: `after_text` 的 UTF-8 字节的小写 hex SHA-256；若与 `after_text` 复算不符（`sha256` 自相矛盾）判 `stale`。
- **核对判决（verdict）封闭集**: `match` / `stale` / `missing-digest` / `invalid`。对每个 `disposition: "fixed"` 的 ledger ID（含以 `status: "carried"` 保留的上一轮 `fixed` 行），检查器 MUST 要求本轮 `digest.json` `entries` 中存在同 ID 条目并给出确定性判决：
  - **条目缺失** → `missing-digest`（不通过、非 fixed、不构成关闭证据）；
  - **条目结构无效** → `invalid`：缺少 `locus` / `after_text` / `sha256` 任一键、带有额外键、`locus` 不符合 § 7 文法（含按最后一个冒号切分畸形、路径为空、行号非数字或非正行号 [≤0]）、或 `sha256` 非 64 位小写 hex；
  - **条目结构有效但不满足 match 条件** → `stale`：文件缺失、行号越界、当前行文本（去行终止符）与 `after_text` 逐字不同、或 `sha256` 与 `after_text` 复算矛盾；
  - **全部条件成立** → `match`：文件存在、行号在范围内、当前行文本（去行终止符）与 `after_text` 逐字相等且 `sha256` 等于 `sha256(after_text)`。
- **关闭证据**: 只有 `match` 构成关闭证据（closure evidence）；`stale` / `missing-digest` / `invalid` 均 MUST NOT 计为 fixed、MUST NOT 计入 Resolved、MUST NOT 关闭门禁；判决 MUST 由程序退出码 / 结构化输出给出（MUST NOT 由模型主观判定）。
- **权威轮与携带条目核对**: 存在权威轮时，携带条目 MUST 与权威轮条目逐字一致（`carried-authoritative`）并对其核对；不一致且不构成 § 10 re-anchor 判 `invalid`；re-anchor 转换（本轮新提交的结构有效条目核对为 `match`）取代旧权威轮并恢复 Resolved；无权威轮时携带条目按 § 10 标记 `unverified`（条目标记不是 verdict），本轮补交新的结构有效且 `match` 的条目成为首个权威轮。
- **检查器指针**: 确定性核对由 `.specify/scripts/python/analyze-report-check.py`（镜像 `.specify/scripts/python/analyze-report-check.py`）只读执行；规则语义归本页拥有，脚本行为事实 owner 为代码。
