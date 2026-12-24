# 引擎层派发与回执契约（Dispatch & Receipt）

> 前门（L1）分派引擎层执行单元（阶段 2 · 风格、比较模式的单引擎单元、格式转换目标侧）或与宿主技能接力时使用。本文件只定 **brief 最小字段、回执字段与前门消费 rubric**；验收判据与 manifest schema 的 owner 仍是 [quality-gate.md](./quality-gate.md)，交付形态 owner 仍是 [delivery-contract.md](./delivery-contract.md)，本文件不复写判据。文中 `scripts/…` 相对本技能根（`${SKILL_HOME}/scripts/…`）。

## 派发 brief（最小字段）

分派前由前门组装；指针不灌正文，用户显式约束原文写入【约束】：

| 字段 | 内容 |
|---|---|
| 【语义卡】 | 目标 / 对象与范围 / 禁止项 / 可验收条件（每条含 id、可观察结果与证据来源；退出码 0 本身不是验收）；见 [intent-guide.md](./intent-guide.md) |
| 【任务】 | 本单元负责的范围（阶段 2 · 风格 / 比较模式单引擎 / 格式转换目标侧…） |
| 【命中】 | [hit-index.md](./hit-index.md) 选中的正向策略指针 + 反向约束指针 + 一行命中依据 |
| 【输入】 | 冻结 LDM/SDS 路径（`semantic-freeze.json` / `shared-semantics.json`）、`layout_policy`、`layout_source`、`weight_plan`、`encoding_plan`/`legend_plan`、`layout_blueprint`、`layout_guidance`；比较模式用 `scripts/handoff.py` 的无几何 SDS；已知真实路径/ID，禁止编造 |
| 【契约指针】 | `references/types/<engine>/<engine>.md` 入口、[delivery-contract.md](./delivery-contract.md)、[quality-gate.md](./quality-gate.md)；需要后端渲染产物时加 [self-deploy-render-service.md](./self-deploy-render-service.md)（纯 HTML 交互交付不经该 preflight，D7.2） |
| 【约束】 | 用户显式要求原文（横版、品牌色、保留某条回线等）、输出落点、禁止项（禁公网渲染；不得用图片顶替宿主可编辑卡片；不得事后改 PNG） |
| 【写态与幂等】 | 输出目录与既有产物是否允许覆盖（产物/报告/收据默认拒绝覆盖）；同一逻辑任务稳定键 `idem_key` |
| 【回执】 | 按下节字段返回；不得只回「完成 / exit 0」 |

## 回执字段（执行单元 → 前门）

| 字段 | 要求 |
|---|---|
| `status` | 五值之一：`complete` / `partial` / `blocked` / `pending-confirmation` / `failed`；`complete` 仅当全部可验收条件 `pass` |
| `acceptance` | 逐条验收条件 id → `pass` / `fail` / `unverified` + 真实证据（脚本退出码、报告路径、manifest 字段、实测数值）；未实操写 `unverified`，不得写 `pass` |
| `artifacts` | 产物路径清单：原生源 + 导出图 + manifest + 交付 HTML；按 [delivery-contract.md](./delivery-contract.md) D2/D8 分包；相对路径，无绝对路径与 `..` |
| `write_state` | 改了哪些文件、新建还是覆盖、写后回读结果；`unknown` 既不算成功也不可重放（先回读） |
| `deviations` / `unresolved` | Deviation Declaration（自动布局引擎无法兑现项的量化声明）与未解决项；同步进入 manifest `unresolved` |
| `anomalies` | 行首 `ANOMALY:` 逐条列出异常；无异常时明写「未发现异常」——缺该行即回执不完整 |
| `harness` | 实际解析路径（`harness=<path>`） |
| `concurrency` | `requested/effective/effective_reason`（单单元 `1/1/single-unit`；多单元记实际并行/串行原因码） |

## 前门消费规则（验收 rubric，按序判定）

1. **完整性** — 必备字段、`harness`、显式异常行齐全且状态/枚举合法；缺项**不消费、不代填**；写态不明先回读。
2. **验收映射** — 每个验收条件逐条对照证据；`complete` 当且仅当全部 `pass`。退出码 0、导出成功、`healthz` 正常都不是验收；四轴（语义 / 视觉 / 交互·编辑 / 工程复现）互不替代（quality-gate § 轴①–④）。
3. **意图保持** — 对象、范围、禁止项与当前语义卡一致；无越域或额外写入；`layout_policy` / `fidelity_intent` 未被偷换。
4. **写安全与幂等** — 写入项有写前/写后状态与回读；`unknown` 不算成功也不重放；覆盖默认拒绝。
5. **异常与有界修正** — 异常如实上送；仅**同一意图、同一 `idem_key`** 允许最多 1 次修正重派（总派发 ≤2），新 `attempt_id`，旧产物保留，新 brief 带旧回执与未满足项。目标/范围变化、新增写入授权、写态无法确认、同类异常复现或第一次修正仍未过验收 → **交用户裁定**，不得无限重试。
6. **宿主接力** — 宿主技能（`dingtalk-workspace` / `yuque-workspace`）负责写入原生可编辑卡片与宿主侧验收（含“双击仍可编辑”）；本技能只交交付包内容（D8 §6），宿主回执同样按本 rubric 消费。

## 与其它 owner 的边界

| 问题 | Owner |
|---|---|
| 四轴验收、硬失败、manifest schema、运行记录五轴 | [quality-gate.md](./quality-gate.md) + `scripts/check-manifest.py` / `scripts/check-run-record.py` |
| 交付形态、文字规则、D8 分包 | [delivery-contract.md](./delivery-contract.md) |
| 路由与比较模式的单元划分 | [routing-matrix.md](./routing-matrix.md) §5 |
| 并发义务与执行载体 | `.specify/shared/definitions/subagent-definitions.md`（指针见 SKILL.md 顶部） |
| 后端可用性 preflight 与自部署 | [self-deploy-render-service.md](./self-deploy-render-service.md) §2 |
