# Feature Reference: 126-analyze-report-persistence

**Feature ID**: 126
**Feature Name**: Analyze Report Persistence（分析报告持久化）
**Spec**: `.specify/specs/126-analyze-report-persistence/requirements.md`（23 FR / 10 SC，clarify Q 8→14 已回写）
**Bundle**: `.specify/specs/126-analyze-report-persistence/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/` + `quickstart.md`
**Date**: 2026-12-16

## 共享交付根（declared delivery roots）

本线在共享根上的交付文件（repo-relative，每路径计 1；`overlap-check.py` 以此声明为比较面）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `shared/definitions/analyze-report-definitions.md` | create | 持久化契约唯一 owner 文档（路径/拼写、ledger 字段与最小 schema、stable ID、disposition 与 residue、跨轮规则与 round.json 字段、digest 契约与核对规则、只读例外） |
| `scripts/python/analyze-report-check.py` | create | 确定性只读检查器（`--spec-dir/--round/--repo/--json`，退出码 0/1/2，digest verdict match/stale/missing-digest/invalid） |
| `skills/internal/analyze-artifacts/SKILL.md` | modify | 指针加法：只读例外指向 owner；findings JSONL 指向真实 ledger；`--spec-dir <spec-dir>` 命令形态；持久化输出指针 |
| `skills/internal/analyze-artifacts/references/validation-and-report.md` | modify | §6 “No file writes.” 最小指针对齐 owner 只读例外；报告持久化指针 |
| `templates/commands/analyze.md` | modify | `--spec-dir <spec-dir>`；Outputs 指向持久化 report/ledger；保留只读于分析对象产物 + 记账例外 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | modify | analyze 阶段产物核验指向最新 `round-NN/` 的持久化 `report.md` 与 `findings.jsonl` |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | modify | analyze 门说明指向最新 `round-NN/` 的持久化 `report.md` 与 `findings.jsonl` |
| `docs/reference/commands/analyze.md` | modify | 只读表述对齐（只读于分析对象产物 + 声明写面指针），保留 Readers/Reading scenario |
| `shared/definitions/framework-map.md` | modify | Feature specs 行指针注记 `analyze-reports/` 目录种类登记（directory-governance §3；不改既有行规则正文） |

非共享根（不参与 overlap 比较）：`.specify/` 镜像与 per-tool 副本（生成器产出）、
`tests/contract/test_analyze_report_persistence.py`（新增守卫）、`tests/contract/test_stage_class_wiring.py`（affected pinned guard：analyze 模板剥离字节钉重测量；Fact Impact Sweep `affected: 1` / F-10 见 `plan.md` § Fact Impact Sweep）、`.specify/specs/126-analyze-report-persistence/`
规格子树、`.specify/features/126-analyze-report-persistence.md` 与 `.specify/features.md` 注册表。

## 镜像映射（two hats）

**Baseline（编辑前，2026-12-16 实测，M-04）**：`python3 scripts/python/sync-mirrors.py --check` → rc 0；
`templates/ == .specify/templates/`（23 files）、`skills/external/ == .specify/skills/`（540 files）、
`skills/internal/ == .specify/skills/internal/`（163 files）、`agents/ == .specify/agents/templates/`（20 files）、
`scripts/ == .specify/scripts/`（140 files）、`shared/ == .specify/shared/`（140 files）均 byte-identical；
六条 projection 检查 ok；`regen-command-copies.py --check` → rc 0。判据为**本 spec 触及镜像对无 NEW drift**。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `shared/definitions/analyze-report-definitions.md` | `.specify/shared/definitions/analyze-report-definitions.md`（pair `shared → .specify/shared`，lenient，无排除） | `sync-mirrors.py --write --only shared`（既有脚本，只消费） | `--check` 与基线比无新增漂移；该对逐字节一致 |
| `scripts/python/analyze-report-check.py` | `.specify/scripts/python/analyze-report-check.py`（pair `scripts → .specify/scripts`，**strict**） | `sync-mirrors.py --write --only scripts` | 同上；strict 不允许镜像侧多余文件 |
| `skills/internal/analyze-artifacts/SKILL.md` | `.specify/skills/internal/analyze-artifacts/SKILL.md`（pair `skills/internal → .specify/skills/internal`，lenient，排除 `site`） | `sync-mirrors.py --write --only skills/internal/analyze-artifacts` | 同上 |
| `skills/internal/analyze-artifacts/references/validation-and-report.md` | `.specify/skills/internal/analyze-artifacts/references/validation-and-report.md`（同上） | 同上 | 同上 |
| `templates/commands/analyze.md` | `.claude/commands/speckit.analyze.md`；`.github/prompts/speckit.analyze.prompt.md`；`.qoder/commands/speckit.analyze.md`；`.opencode/command/speckit.analyze.md`（per-tool 副本，无 `.specify/templates/commands/` 镜像——已 RETIRED） | `regen-command-copies.py` | `--check` 与基线比无新增漂移；四份副本同步包含 `--spec-dir` 形态 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`（pair `skills/external → .specify/skills`，lenient，排除 `site`/`internal`） | `sync-mirrors.py --write --only skills/external/sdd-loop-driver` | 同上 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md`（同上） | 同上 | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md`（pair `shared → .specify/shared`，lenient） | `sync-mirrors.py --write --only shared` | 同上 |
| `docs/reference/commands/analyze.md`、`tests/contract/test_analyze_report_persistence.py`、`.specify/specs/126-analyze-report-persistence/**`、`.specify/features*` | —（无镜像 / 无分发义务；live 与测试面不镜像；docs 页不随框架分发） | — | 登记为 no-mirror surfaces；fresh `specify init` 经既有 templates/skills/shared/scripts 复制路径收到 owner 页/检查器/技能/模板改动 |

## FR → 条款映射（23 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-32 | `contracts/guard-and-boundary.contract.md` |
| FR-002 | C-01, C-02 | `contracts/persistence-carrier.contract.md` |
| FR-003 | C-02, C-03 | `contracts/persistence-carrier.contract.md` |
| FR-004 | C-05, C-06 | `contracts/persistence-carrier.contract.md` |
| FR-005 | C-03, C-04 | `contracts/persistence-carrier.contract.md` |
| FR-006 | C-07 | `contracts/ledger-records.contract.md` |
| FR-007 | C-08, C-09 | `contracts/ledger-records.contract.md` |
| FR-008 | C-10, C-12 | `contracts/ledger-records.contract.md` |
| FR-009 | C-11, C-13 | `contracts/ledger-records.contract.md` |
| FR-010 | C-01, C-14, C-15 | `contracts/persistence-carrier.contract.md` / `contracts/ledger-records.contract.md` |
| FR-011 | C-09 | `contracts/ledger-records.contract.md` |
| FR-012 | C-16, C-17 | `contracts/digest-and-checker.contract.md` |
| FR-013 | C-18 | `contracts/digest-and-checker.contract.md` |
| FR-014 | C-21, C-22 | `contracts/owner-and-wiring.contract.md` |
| FR-015 | C-23 | `contracts/owner-and-wiring.contract.md` |
| FR-016 | C-24 | `contracts/owner-and-wiring.contract.md` |
| FR-017 | C-25 | `contracts/owner-and-wiring.contract.md` |
| FR-018 | C-26 | `contracts/owner-and-wiring.contract.md` |
| FR-019 | C-27 | `contracts/owner-and-wiring.contract.md` |
| FR-020 | C-28, C-31 | `contracts/guard-and-boundary.contract.md` |
| FR-021 | C-19, C-20 | `contracts/digest-and-checker.contract.md` |
| FR-022 | C-29 | `contracts/guard-and-boundary.contract.md` |
| FR-023 | C-30, C-31, C-33 | `contracts/guard-and-boundary.contract.md` |

## SC → 证据映射（10 行）

| SC | 证据载体 |
|----|----------|
| SC-001 | 守卫持久化/字段/零 finding 用例输出 + fixture `report.md`/`findings.jsonl`（C-01…C-04、C-08） |
| SC-002 | 两轮 fixture 测试输出（ID 沿用/新 ID、residue、已关闭行保留与权威轮携带、无权威轮分支与 re-anchor、三桶互斥 delta、前轮保留）（C-07、C-11…C-15） |
| SC-003 | 检查器 fixture 输出（match/stale/missing-digest/invalid 四态 + 退出码/结构化判定）（C-16…C-20） |
| SC-004 | 运行前后分析对象产物字节比对与写入路径清单 + 只读证明时序读数（C-05、C-06） |
| SC-005 | FR-014 机械定义点检索命令输出（命中集合恰为 owner 页）+ 消费面指针解析记录 + 既有守卫输出（C-21…C-23） |
| SC-006 | 引擎参数解析/执行输出 + 7 文件陈旧形态检索计数 0 + `test_clause_coverage.py` 运行输出（C-24） |
| SC-007 | `sync-mirrors.py --check`/`regen-command-copies.py --check` 输出 + fresh init fixture + driver 文案定位（C-25…C-27） |
| SC-008 | 唯一入口 `run-tests.sh` 定向运行输出与失败名基线比较 + 守卫红/绿逐项结果（C-28、C-31） |
| SC-009 | 相对 `3152eaa21` 变更集（`git diff --name-only 3152eaa21..HEAD` ∪ 未忽略工作树变更）逐路径归类（EAS 成员 / 126 spec 路径族 / Wrap-up 记账记录族 / 本线 observer 实例路径 / violation）+ EAS 漂移守卫字面钉 + 补集逐字节与结构不变量读数 + 预算 owner 零改动检查 + 边界声明（C-29、C-33） |
| SC-010 | `test-evidence/verbatim-baseline.json` + `test-evidence/verbatim-check.txt` + 评审抽查 + docs 表述对齐 + E3 行（C-27、C-30、C-32） |

## 跨特性边界（reference-not-copy）

| 特性 | 关系 | 本线约束 |
|------|------|----------|
| 002 Analyze Command | 拥有 analyze 检测/验证/覆盖率核算能力 | 本线在其上增补持久化载体与 digest 契约（加法），不改检测方法（C-23） |
| 063 Review P1 Governance | 拥有覆盖算法、基线冻结与 analyze 覆盖步骤存在性 | 本线只把 `--spec` 命令形态修正为引擎接受的 `--spec-dir`（C-24） |
| 105 Runtime Store Layout | 拥有 `.specify/` 顶层运行期 store 布局 | 持久化落点位于 per-feature spec 目录内，不新增运行期 store（C-05、C-33） |
| 114 Driver Stability Hardening | 拥有驱动稳定性义务与记录面 | 只把 driver analyze 产物核验/门说明改为指针（C-25），不改稳定性判定语义 |
| 119 Driver Gate Batch | 拥有驱动门级义务与加法读数 | 只接线 analyze 门产物定位，不复用其规则正文（C-25） |
| 124 Documentation Pattern Discipline | 拥有 docs R1/R2 内容与索引纪律 | docs 页表述同步遵守指针规则（C-27），与本线正交 |

## 注册与生命周期

- Feature 索引行：`.specify/features.md` 的 `126` 行（本阶段 `Draft → Planned`，Last Updated 同步）；
- 详情文件：`.specify/features/126-analyze-report-persistence.md`（同步 plan 事实、`## Planned Delivery` 指针与状态跟踪行）；
- 登记规则 owner：`.specify/shared/workflow/feature-integration.md` § Feature Binding Rules。
