# Data Model: 126-analyze-report-persistence — 分析报告持久化的逻辑模型

**Feature**: `126-analyze-report-persistence` → Feature 126 Analyze Report Persistence（分析报告持久化）
**Date**: 2026-12-16

本文件是 analyze 持久化载体、finding 生命周期与 digest 核对的**逻辑模型**：实体、字段、关系、不变量与校验规则。
它是设计投影，不是运行时规则正文——**运行时 owner 是 `shared/definitions/analyze-report-definitions.md`**
（FR-014）；检查器行为的事实 owner 是 `scripts/python/analyze-report-check.py`（代码先于文档，宪法 VIII）。
本文件与规格/契约同为设计来源。

## 实体

### E-1 Analyze Report（持久化分析报告）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 常量路径 | `<spec-dir>/analyze-reports/round-<NN>/report.md` |
| `content` | Markdown | 非空；含 findings 主表（每 finding 一行）、覆盖/联动/宪章对齐摘要、systemic observations、metrics、rerun delta（存在前轮时）、零 finding 证据 |
| `id_set` | 集合 | 与 E-2 ledger 的 finding ID 集合相等 |

### E-2 Findings Ledger（findings JSONL 台账）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 常量路径 | `<spec-dir>/analyze-reports/round-<NN>/findings.jsonl` |
| `record` | JSON 对象/行 | 每行恰一条 E-4 finding 记录；零 finding 轮存在且为 0 行 |
| `wording_anchor` | 语义 | 规范面 “findings JSONL” 措辞解析到本文件，不得指向不存在载体 |

### E-3 Stable Finding ID（稳定 finding 标识）

| 字段 | 类型 | 约束 |
|------|------|------|
| `value` | 字符串 | 匹配 `^[A-Z]-\d{2}$`（单个大写类别首字母 + 两位零填充序号） |
| `uniqueness` | 约束 | 同 ledger 唯一；跨轮次全局唯一；跨轮沿用；不复用给不同 finding；不重编号 |
| `allocation` | 规则 | 新 finding 取该前缀下未被占用的新序号；重复 ID 判校验失败（dup-id） |

### E-4 Finding Record（finding 记录）

| 字段 | 类型 | 必填 | 约束 |
|------|------|------|------|
| `id` | string | 是 | E-3 形态 |
| `category` | string | 是 | 类别标签（finding 分类，非 scope 编号） |
| `severity` | 封闭四值 | 是 | `CRITICAL` / `HIGH` / `MEDIUM` / `LOW` |
| `claim` | string | 是 | 非空 finding 主张 |
| `locations` | 非空列表 | 是 | 每项 E-6 locus 文法（至少一处） |
| `evidence` | string 或结构化 | 是 | 证据引用（路径/行/引文） |
| `disposition` | 封闭四值 | 是 | E-5：`open` / `fixed` / `deferred` / `rejected` |
| `status` | 封闭三值 | 是 | `new` / `carried` / `residue`（本轮来源）；上一轮已关闭行（`fixed`/`rejected`）在第 N+1 轮取 `carried`、disposition 不变 |
| `round` | 整数 | 是 | 当前轮次号（与目录 `<NN>` 一致） |
| `reason` | string | 条件 | `deferred` / `rejected` 与全部 residue row 必填非空 |
| C/H 验证字段 | 结构化 | 条件 | 经独立验证的 CRITICAL/HIGH 保留结论（`confirm` / `downgrade` / `reject`）、依据、`evidence_supported` 与 `evidence_not_supported` |
| `propagation_surface` | string | 报告侧 | 报告主表列（继承既有 analyze 报告版式；owner：`validation-and-report.md` §6） |

### E-5 Disposition（处置）

| 值 | 语义 | 附加要求 |
|----|------|----------|
| `open` | 仍开放 | — |
| `fixed` | 声明已修复 | MUST 有经 C-18 核对通过的 E-7 digest 条目（`match`）；缺条目判 `missing-digest`、不通过；跨轮保留（`status: "carried"`）时按 C-11 携带权威轮条目（无权威轮时携带最近 `fixed` 声明条目并标 `unverified`、本轮可补交 valid+`match` 条目成为首个权威轮；锚定行被后续无关编辑改变时按 C-18 re-anchor 新 valid+`match` 条目取代旧权威轮），Resolved 跨后续轮持久 |
| `deferred` | 延后 | MUST 带非空 `reason` |
| `rejected` | 误报/拒绝 | MUST 带非空 `reason`（保留历史，不静默删 ID）；跨轮保留（`status: "carried"`）且不入 delta 三桶 |

### E-6 Locus（位置）

| 字段 | 类型 | 约束 |
|------|------|------|
| `value` | 字符串 | `<repo-relative-path>:<1-based-line>`；路径不含换行；按最后一个冒号切分路径与行号 |
| `resolution` | 规则 | 相对仓库根解析；每处 locus 可被确定性工具解析并与当前文件内容对照 |

### E-7 After-text Digest（修复后核对摘要）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 常量路径 | `<spec-dir>/analyze-reports/round-<NN>/digest.json` |
| `schema_version` | 整数 | 1 |
| `round` | 整数 | `<NN>` |
| `entries` | 映射 | 键 = E-3 finding ID（与 ledger 同 ID 空间）；值如下；保留的上一轮 `fixed` 行条目按 C-11 从权威轮原样携带（`locus`/`after_text`/`sha256` 逐字相同；无权威轮时携带最近 `fixed` 声明条目并标 `unverified`，本轮可补交 valid+`match` 条目成为首个权威轮；re-anchor 轮以新 valid+`match` 条目取代旧权威轮） |
| `entries[].locus` | string | E-6 文法 |
| `entries[].after_text` | string | locus 处修复后该行去除行终止符后的原文（保留首尾空白） |
| `entries[].sha256` | string | `after_text` UTF-8 字节的小写 hex SHA-256 |

### E-8 Round Record（轮次记录）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 常量路径 | `<spec-dir>/analyze-reports/round-<NN>/round.json` |
| `schema_version` | 整数 | 1 |
| `round` | 整数 | 与目录 `<NN>` 一致 |
| `recorded_at` | string | ISO-8601 UTC 时间戳 |
| `mode` | 封闭二值 | `full` / `c-h-only` |
| `verdict` | 封闭二值 | `findings` / `zero-findings` |
| `scope` | string | 轮次输入范围标识 |
| `passes_run` | 列表 | 检测 pass 清单（零 finding 时仍须携带） |
| `sampling` | 对象/字符串 | 零 finding 抽样/证据范围 |
| `touched_loci` | 列表 | `path:line` 集合（round 1 调查 locus 集；增量轮复检范围 locus 集） |
| `reused_domains` | 列表 | 条目 `{"path": "<repo-relative>", "sha256": "<lowercase hex of file bytes>"}` |
| `carried` | 列表 | 条目 `{"id", "disposition", "reason"}`（逐 carried finding） |

### E-9 Round Directory（轮次目录）

| 字段 | 类型 | 约束 |
|------|------|------|
| `name` | 字符串 | `round-<NN>`，两位零填充，首轮 `01`；新轮号 = 现存最大编号 + 1 |
| `retention` | 规则 | 既有轮目录不覆盖、不修改、不删除；无自动清理上限；永久按路径/轮次可检索 |
| `corruption` | 规则 | 目标路径已存在或格式损坏时显式报错并保留原文件 |

### E-10 Owner Document（唯一 owner 文档）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 路径 | `shared/definitions/analyze-report-definitions.md` |
| `mirror` | 路径 | `.specify/shared/definitions/analyze-report-definitions.md`（`sync-mirrors.py` 生成，byte-identical） |
| `scope` | 定义点 | 路径/文件拼写、ledger 字段与最小 schema、stable ID 规则、disposition 封闭词表与 residue 规则、跨轮规则与 round record 字段、digest 契约与核对规则、只读例外；全仓定义点计数 = 1（按 `requirements.md` FR-014 机械谓词：计 `.md` 文件、五组契约签名字面全命中、排除清单排除机械副本/dated 设计来源/guard copy） |
| `boundary` | 约束 | 不引入既有 `shared/definitions/*.md` 跨文件扫描禁用标记；零新增 blocking 确认门措辞 |
| `area_map` | 路径 | `shared/definitions/framework-map.md` 独立注册指针行（+ `.specify/shared/definitions/framework-map.md` 镜像）：`analyze-reports/` 目录种类登记（directory-governance §3，创建即登记；既有 Feature specs 行不改） |

### E-11 Deterministic Checker（确定性检查器）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 路径 | `scripts/python/analyze-report-check.py`（镜像 `.specify/scripts/python/analyze-report-check.py`） |
| `runtime` | 约束 | stdlib Python >=3.8、只读、无网络、无常驻服务；满足 Script Interface Contract |
| `cli` | 选项集 | `--spec-dir <spec-dir>`（必填）`[--round <NN>] [--repo <repo-root>] [--json]` + `-h/--help/--version` |
| `defaults` | 规则 | `--round` 默认最大 `round-NN`；`--repo` 默认 `<spec-dir>` 最近含 `.specify/` 祖先 |
| `exit_codes` | 封闭三值 | 0 全通过 / 1 校验失败 / 2 输入或参数错误 |
| `verdicts` | 封闭四值 | `match` / `stale` / `missing-digest` / `invalid`（`invalid` = 条目存在但结构无效：缺必填键、locus 不合 C-09 或 sha256 非 64 位小写 hex） |

### E-12 Coverage Command Invocation（覆盖核算调用形态）

| 字段 | 类型 | 约束 |
|------|------|------|
| `command` | 字面量 | `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>`（只读、不传 `--freeze`） |
| `oracle` | 路径 | `scripts/python/account-clause-coverage.py` argparse 声明与 `--help` |
| `stale_form` | 禁用 | `--spec <spec-dir>`（引擎 exit 2）在 7 个 analyze 面计数 = 0 |

### E-13 Driver Analyze Artifact Pointer（driver 产物指针）

| 字段 | 类型 | 约束 |
|------|------|------|
| `surface` | 路径 | `skills/external/sdd-loop-driver/references/stage-prompts.md` 与 `references/dispatch-recipes.md` |
| `target` | 定位规则 | `<spec-dir>/analyze-reports/round-<NN>/` 最新轮次（最大编号）的 `report.md` 与 `findings.jsonl`（按 owner 路径指针与轮次定位规则） |
| `boundary` | 约束 | 阶段日志为补充、非唯一产物；不复述 ledger schema/字段枚举；保持 analyze 对分析对象产物只读说明与获准写面 |

### E-14 Sanctioned Write Surface and Read-only Boundary（获准写面与只读边界）

| 字段 | 类型 | 约束 |
|------|------|------|
| `read_only` | 对象集 | 分析对象产物：requirements / plan / tasks / checklists / feature registry / constitution（不改写、不删除） |
| `write_surface` | 路径集 | `<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}` + 既有 Wrap-up 记账（Run Determination / Exec Quant / Feedback Record） |
| `proof_timing` | 规则 | validation wave 只读证明（`git status --porcelain`）先通过，持久化落盘在其后；证明不排除声明路径 |
| `no_new_store` | 约束 | 不新增守护进程/服务或 `.specify/` 顶层运行期 store（`runtime-store-layout` 不变） |

## 关系

- **Round-Directory 1 — 4 Carrier（E-9 → E-1/E-2/E-7/E-8）**：每轮目录恰含四件固定文件；四件同轮绑定（`round` 一致）。
- **Ledger — Finding（E-2 → N × E-4）**：ledger 每行一条 finding 记录；`id` 由 E-3 约束。
- **Ledger — Digest（E-4.disposition=fixed → E-7.entries[id]）**：`fixed` 声明必须由同 ID digest 条目与当前文件复算构成关闭证据。
- **Delta view（E-2(round N-1) × E-2(round N) → New/Carried over/Resolved）**：由前后持久化记录确定性派生，不依赖会话记忆；上一轮已关闭行（`fixed`/`rejected`）以 `status: "carried"`、disposition 不变保留（`fixed` 携带权威轮 digest 条目；无权威轮时携带最近 `fixed` 声明条目 `unverified`，本轮可补交 valid+`match` 成为首个权威轮；锚定行变化时 re-anchor 新 valid+`match` 取代旧权威轮），Resolved 跨后续轮持久，三桶互斥（新 `fixed`+`match` 归 New 不重计 Resolved），保留 `rejected` 行排除出三桶（C-11、C-13、C-18）。
- **Owner — Consumers（E-10 → E-11/E-12/E-13/风险面）**：规则正文只在 E-10；其余面按路径/锚点指针引用。
- **Checker — Digest/Leder/Repository（E-11 → E-2/E-7/E-6）**：检查器读 ledger/digest 与当前文件，输出 verdict 与退出码。

## 不变量（I）

- **I-01**：每轮目录 `round-<NN>/` 恰含 `report.md`、`findings.jsonl`、`digest.json`、`round.json` 四件文件；轮次号两位零填充，新轮 = 最大编号 + 1。
- **I-02**：报告主表 findings ID 集合 == ledger 的 ID 集合。
- **I-03**：ledger 每行 JSON 对象可解析且含 C-08 最小必填字段。
- **I-04**：finding ID 匹配 `^[A-Z]-\d{2}$`，ledger 内唯一，跨轮全局唯一、不复用、不重编号。
- **I-05**：`disposition` ∈ {`open`,`fixed`,`deferred`,`rejected`}；`deferred`/`rejected` 与 residue row 的 `reason` 非空。
- **I-06**：C/H-only 轮的 residue row 集合 == 上一轮 open MEDIUM/LOW 集合；缺一不关闭门禁。
- **I-07**：第 N+1 轮 ledger 包含上一轮 ledger 的全部 ID（无静默丢失）；上一轮已关闭行（`fixed`/`rejected`）以 `status: "carried"`、disposition 不变保留，保留 `fixed` 行在 N+1 `digest.json` 携带权威轮条目（无权威轮时携带最近 `fixed` 声明条目 `unverified` 或补交 valid+`match` 条目成为首个权威轮；re-anchor 以新 valid+`match` 条目取代旧权威轮）。
- **I-08**：New / Carried over / Resolved 由两轮记录确定性派生且三桶互斥（New 仅前轮不存在；Resolved 仅上一轮已存在 ID 且 `fixed` + digest `match`，含权威轮携带仍 `match` 与 re-anchor `match`，跨后续轮持久；新 `fixed`+`match` 归 New 不计 Resolved；无权威轮的上一轮 `fixed` 行补交 valid+`match` 前归 Carried over）；保留 `rejected` 行排除出三桶（Carried over 要求 disposition 非 `rejected`）。
- **I-09**：`round.json` 含 C-14 全部必填字段；增量轮的 `touched_loci`/`reused_domains`/`carried` 已落盘。
- **I-10**：`digest.json` `entries` 按 ID 键入 `{locus, after_text, sha256}`；`sha256 == sha256(utf8(after_text))`（小写 hex）。
- **I-11**：`fixed` 缺 digest 条目 → `missing-digest`；条目结构无效或保留 `fixed` 行携带条目与权威轮不一致（非 re-anchor）→ `invalid`；文件缺失/行漂移/越界/文本不同/sha256 矛盾 → `stale`（携带条目为旧权威条目且锚定行已变时为 `stale`，可经 re-anchor 新 valid+`match` 条目恢复）；四条件全真 → `match`；`match` 是唯一 fixed 关闭证据；无权威轮分支的 `unverified` 携带条目不计 `match`。
- **I-12**：零 finding 轮四件文件俱在（ledger 0 行、digest `entries: {}`、`round.json verdict: "zero-findings"` + `passes_run` + `sampling`）；缺文件不等于零 finding。
- **I-13**：既有 `round-NN/` 目录不被覆盖、修改或删除；上一轮记录可按路径/轮次检索且字节不变。
- **I-14**：持久化契约定义点计数 = 1（E-10；按 FR-014 机械谓词与排除清单，命中集合恰为 owner 页）；消费面只含指针、不复述规则表。
- **I-15**：analyze 对分析对象产物严格只读；只写 E-14 声明写面与 Wrap-up 记账；只读证明先于持久化落盘且不排除路径。
- **I-16**：7 个 analyze 面陈旧 `--spec <spec-dir>` 形态计数 = 0；记录的命令形态被引擎接受（非 exit 2 参数错误）。
- **I-17**：driver 的 analyze 产物核验/门说明指向最新 `round-NN/` 的 `report.md` 与 `findings.jsonl`，无 log-only 唯一产品措辞。
- **I-18**：不新增守护进程/服务或 `.specify/` 顶层 store；既有测试预算 owner 规则与既有 spec 目录零改动。

## 校验规则（V）

- **V-01**：`tests/contract/test_analyze_report_persistence.py` 断言载体路径/four files、JSONL 可解析与最小字段（C-01…C-04、C-08）。
- **V-02**：两轮 fixture 断言 ID 沿用/新分配、无静默删除、C/H-only residue 集合相等、已关闭行（`fixed`/`rejected`）跨轮保留与权威轮条目携带、无权威轮分支（计 Carried over / 补交 valid+`match` 成为首个权威轮）、re-anchor 取代旧权威轮、Resolved 跨轮持久与保留 `rejected` 排除、三桶互斥 delta 派生（C-07、C-11…C-13）。
- **V-03**：digest fixture 断言 `match` / `stale`（文件缺失、行漂移、文本变化、sha256 矛盾）/ `missing-digest` / `invalid` 四态（C-16…C-18）。
- **V-04**：检查器 CLI fixture 断言 `--spec-dir/--round/--repo/--json`、默认 round/repo、退出码 0/1/2、`--help/--version`/未知选项（C-19、C-20）。
- **V-05**：只读边界断言：运行前后分析对象产物字节不变、新增路径仅限声明载体与 Wrap-up 记账（C-05、C-06）。
- **V-06**：coverage 参数形态经引擎解析通过（非 exit 2）+ 7 文件陈旧形态计数 0 + 既有 `test_clause_coverage.py` 不改写且为绿（C-24）。
- **V-07**：owner 定义点机械检索计数 = 1（FR-014 谓词：命中集合恰为 owner 页）；消费面指针可解析、无规则表复述（C-21、C-22）。
- **V-08**：镜像/命令副本 parity：`sync-mirrors.py --check` 与 `regen-command-copies.py --check` 相对编辑前基线无新增漂移；触碰对 byte-identical（C-26、C-27）。
- **V-09**：fresh `specify init` fixture 收到更新后的 analyze 技能/模板/owner 页/检查器（C-26）。
- **V-10**：driver 文案定位最新 `round-NN` 持久化 report/ledger，无唯一 log-only 措辞（C-25）。
- **V-11**：既有相关守卫断言不回退（`test_clause_coverage.py`、`test_sdd_loop_driver_wrapup_accounting.py`、`test_validation_carrier_contract.py`、`test_objective_analysis_gate.py`、`test_confirmation_gates_sweep.py`、`test_decision_governance_contracts.py`、`test_mirror_parity_suite.py` 等）。
- **V-12**：`round.json` schema 字段逐项校验（C-14、C-15）。
- **V-13**：零 finding fixture 断言四件文件、0 行 ledger、空 entries、verdict/passes_run/sampling（C-04）。
- **V-14**：变更集相对 feature base `3152eaa21` 闭合至允许差异集（C-33）。
- **V-15**：compliance 声明：Closed-Set Claims 五要件、双语核心概念、Bilingual/User-Facing Comprehension（C-30）。
- **V-16**：verbatim requirements 逐字块保持不变（C-32）。
