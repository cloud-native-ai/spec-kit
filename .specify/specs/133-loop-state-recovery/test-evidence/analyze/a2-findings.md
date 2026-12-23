# analyze-a2 findings — 133-loop-state-recovery（analyze 第 1 轮有界只读分析包）

- line: `133-loop-state-recovery` · run: `r20261218T024000Z-133a` · package: `analyze-a2`
- date: 2026-12-18
- read domain（判定只依据这 5 个文件）: `plan.md` / `data-model.md` / `quickstart.md` / `feature-ref.md` / `research.md`（均位于 `.specify/specs/133-loop-state-recovery/`）
- method: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- cross-domain note: `requirements.md`、`contracts/`、`.specify/constitution.md`、`.specify/features.md` 等域外文件未读取，凡涉及其内容的说法只作为引用对象记录、不作判定依据
- severity counts: CRITICAL 0 · HIGH 1 · MEDIUM 4 · LOW 4 · total 9
- anomaly: 未发现异常（无就地修复）

| id | severity | category | artifact | propagation_surface |
|----|----------|----------|----------|---------------------|
| a2-F001 | HIGH | inconsistency | `.specify/specs/133-loop-state-recovery/data-model.md:72,82,146`; `.specify/specs/133-loop-state-recovery/research.md:148` | plan → tasks / implementation |
| a2-F002 | MEDIUM | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:429`; `.specify/specs/133-loop-state-recovery/feature-ref.md:84` | plan → tasks / review |
| a2-F003 | LOW | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:416`; `.specify/specs/133-loop-state-recovery/quickstart.md:21-26` | none |
| a2-F004 | LOW | inconsistency | `.specify/specs/133-loop-state-recovery/quickstart.md:176-179`; `.specify/specs/133-loop-state-recovery/plan.md:169-197` | none |
| a2-F005 | MEDIUM | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:60`; `.specify/specs/133-loop-state-recovery/research.md:166-174` | plan → review |
| a2-F006 | MEDIUM | coverage-gap | `.specify/specs/133-loop-state-recovery/data-model.md:11-26`; `.specify/specs/133-loop-state-recovery/research.md:104,145,153` | plan → tasks / implementation |
| a2-F007 | MEDIUM | underspecification | `.specify/specs/133-loop-state-recovery/data-model.md:82`; `.specify/specs/133-loop-state-recovery/research.md:148` | plan → tasks / implementation |
| a2-F008 | LOW | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:375-380,393` | none |
| a2-F009 | LOW | underspecification | `.specify/specs/133-loop-state-recovery/data-model.md:157-158,220`; `.specify/specs/133-loop-state-recovery/research.md:130` | plan → tasks / implementation |

## a2-F001 — `resume` 在 attempt 未知时的判据自相矛盾（阶梯前提 vs 降级条款 vs 提交消息字面量）

- id: a2-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/data-model.md:72,82,146`; `.specify/specs/133-loop-state-recovery/research.md:148`
- statement: 同一共享对象（`resume` ∧ attempt 未知）上出现互斥判据：`data-model.md:72` 的恢复阶梯 ⑨ 以「attempt 已知」为 `resume` 的必要条件，同段句末却规定「`resume` 无 attempt 降级 `retry`」——按 ⑨ 的前提该降级分支不可达（或至少其触发路径未定义）；`research.md:148`（R-12）又以「attempt 未知写字面量 `unknown`」规定 `resume` 提交消息，预设存在 attempt 未知的 `resume` 提交路径。此外降级后的 `retry` 应落哪个 C-48 reason 未写明；`E-06` 的 `spine_recovery_attempt`（`data-model.md:82`）对缺失值写「可写空串，按实现约定一致」，与 `data-model.md:146`（E-12 提交模板只含 `attempt=<n>`）也未对齐。实现者与测试无法唯一判定该分支是否存在及其字段/消息取值。
- evidence: 复算：`grep -n 'attempt 已知\|无 attempt\|attempt 未知' .specify/specs/133-loop-state-recovery/data-model.md .specify/specs/133-loop-state-recovery/research.md` → 命中 `data-model.md:72`（同段含「attempt 已知」与「resume 无 attempt 降级 retry」）与 `research.md:148`（「attempt 未知写字面量 `unknown`」）；`sed -n '82p;146p' .specify/specs/133-loop-state-recovery/data-model.md` 为 `spine_recovery_attempt` 行（「缺失可写空串，按实现约定一致」）与 E-12 提交模板（仅 `attempt=<n>`）。
- propagation_surface: `plan → tasks / implementation（resume 判定、`spine_recovery_attempt` 写入与提交消息断言）`

## a2-F002 — SC-003 的条款映射在 plan 与 feature-ref 之间漂移（差集 {C-62}）

- id: a2-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:429`; `.specify/specs/133-loop-state-recovery/feature-ref.md:84`
- statement: 同一成功判据 SC-003 的验收条款集合在两份 plan 产物中不一致：`plan.md:429` 的 Success Criteria Acceptance Coverage 行写「C-17…C-26、C-45、C-46」，`feature-ref.md:84` 的 §6 行写「C-17…C-26, C-45, C-46, C-62」；差集为 `{C-62}`。SC-003 的验收条款边界（是否含脚本接口声明 C-62）不可唯一判定，tasks 的 SC→条款覆盖记账会继承其中一份。
- evidence: 复算：`grep -n 'SC-003' .specify/specs/133-loop-state-recovery/plan.md .specify/specs/133-loop-state-recovery/feature-ref.md` → plan.md:429（无 C-62）对 feature-ref.md:84（含 C-62）；逐行比对两表 SC-001…SC-010 的条款集合，仅 SC-003 一行有差。
- propagation_surface: `plan → tasks / review（SC-003 验收条款映射与覆盖记账）`

## a2-F003 — plan 声称 S-1 有「5 条只读命令」，quickstart 表实为 6 条

- id: a2-F003
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:416`; `.specify/specs/133-loop-state-recovery/quickstart.md:21-26`
- statement: `plan.md:416` 的 Phase 1 摘要写 quickstart「S-1 已执行基线（5 条只读命令的实测读数）」，但 `quickstart.md` S-1 实测表（第 21–26 行）实有 6 条命令：validate-requirements / pre-analyze-check / validate-decision-tensions / sync-mirrors --check / loop-state --version / watch-target --help。计数与表体不符。
- evidence: 复算：`wc -l .specify/specs/133-loop-state-recovery/plan.md` → 437；`sed -n '19,27p' .specify/specs/133-loop-state-recovery/quickstart.md | grep -c '^| \`'` → 6（命令行 21–26，表头在 19–20）。
- propagation_surface: `none`

## a2-F004 — quickstart「测试路径集合是 EAS 成员」与实际命令集合不一致

- id: a2-F004
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/quickstart.md:176-179`; `.specify/specs/133-loop-state-recovery/plan.md:169-197`
- statement: `quickstart.md:179` 括注声称「测试路径集合是本 plan 的 Expected Artifact Set 成员」，但 `quickstart.md:176` 的测试入口命令含 `tests/contract/test_sdd_loop_driver_skill.py`，该路径不在 `plan.md` 的 Expected Artifact Set 表（第 169–197 行；测试成员仅 4 个新模块 + `tests/contract/test_loop_state_contract.py`，第 191–195 行）。该既有测试模块在 plan 中只出现在镜像核对（第 209 行）与 Fact Impact Sweep scope（第 304 行）。按该句核对变更集会出现 1 个未登记路径。
- evidence: 复算：`grep -n 'test_sdd_loop_driver_skill' .specify/specs/133-loop-state-recovery/plan.md` → 209/304/305/339/368（均非 EAS 表行）；`sed -n '169,197p' .specify/specs/133-loop-state-recovery/plan.md` 的 Member 列无该路径；`sed -n '176p' .specify/specs/133-loop-state-recovery/quickstart.md` 含该路径。
- propagation_surface: `none`

## a2-F005 — Constitution Check 行 III 证据「R-01…R-16 每项含被否方案与否决理由」与 research 实文不符

- id: a2-F005
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:60`; `.specify/specs/133-loop-state-recovery/research.md:166-174`
- statement: `plan.md:60`（Constitution Check 行 III 的 Evidence 单元）宣称「research R-01…R-16 每项含被否方案与否决理由」，但 `research.md` 的 R-16（第 166–174 行）没有 `**Decision**`/`**Rejected**` 字段，其子项 R-16d/e/f 也未给出被否方案与否决理由；`Rejected` 字段只出现在 R-01…R-15（15 条）。门表证据陈述与实文不符。
- evidence: 复算：`grep -n '^- \*\*Rejected\*\*' .specify/specs/133-loop-state-recovery/research.md | wc -l` → 15（行 85–164，落在 R-01…R-15）；`sed -n '166,174p' .specify/specs/133-loop-state-recovery/research.md | grep -c 'Rejected'` → 0；`grep -n '^### R-' .specify/specs/133-loop-state-recovery/research.md` → 16 个标题（R-01 行 82 … R-16 行 166）。
- propagation_surface: `plan → review（Constitution Check 行 III 证据复核）`

## a2-F006 — data-model 的 E-01 未建模 recover 写入的 `spine_retry_reason` / `spine_stall_reason`

- id: a2-F006
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/133-loop-state-recovery/data-model.md:11-26`; `.specify/specs/133-loop-state-recovery/research.md:104,145,153`
- statement: `research.md:104`（R-05）列出 `recover` 写入的前缀键集合包含 `spine_retry_reason` 与 `spine_stall_reason`，`research.md:145`（R-12）与 `research.md:153`（R-13）分别规定 `retry`/`stop` 写入之；但 `data-model.md` 全文 0 次出现这两个字段：E-01 字段表（第 11–26 行）未建模其类型与必填状态，V-01…V-20 亦无对应校验约束。数据模型与 research 写入面存在覆盖缺口。
- evidence: 复算：`grep -n 'spine_retry_reason\|spine_stall_reason' .specify/specs/133-loop-state-recovery/data-model.md` → 0 命中；同命令对 `.specify/specs/133-loop-state-recovery/research.md` → 104/145/153；`sed -n '11,26p' .specify/specs/133-loop-state-recovery/data-model.md` 为 E-01 字段表全部行。
- propagation_surface: `plan → tasks / implementation（spine 写入字段集与 check-spine 校验规则）`

## a2-F007 — `spine_recovery_attempt` 值域不可判定（「缺失可写空串，按实现约定一致」）

- id: a2-F007
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/133-loop-state-recovery/data-model.md:82`; `.specify/specs/133-loop-state-recovery/research.md:148`
- statement: `data-model.md:82` 把 E-06 `spine_recovery_attempt` 的类型写为 `int/string`，取值说明为「当前 attempt（缺失可写空串，按实现约定一致）」——类型选择与缺失取值都留给实现，属不可判定表述；且未定义它与 `research.md:148`「attempt 未知写字面量 `unknown`」（提交消息）之间的取值分工。
- evidence: 复算：`sed -n '82p' .specify/specs/133-loop-state-recovery/data-model.md` → 「| `spine_recovery_attempt` | int/string | 当前 attempt（缺失可写空串，按实现约定一致） |」；`sed -n '148p' .specify/specs/133-loop-state-recovery/research.md` → 含「attempt 未知写字面量 `unknown`」。
- propagation_surface: `plan → tasks / implementation（恢复记录字段断言）`

## a2-F008 — Inherited Blockers 的依赖声明块未含被引用的 065 `verification.md` 路径

- id: a2-F008
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:375-380,393`
- statement: `plan.md:375-378` 的依赖制品声明块只声明 3 条路径（065 详情、058 详情、058 verification）并写明「the checker reads only the paths in this block」，但同节三源抽取读数（`plan.md:380`）引用第 4 条路径 `.specify/specs/065-loop-interruption-recovery/verification.md` 的存在性（行 393 的零行读数亦以「065 `verification.md`」指同一对象）。声明路径集合与引用路径集合不一致（两种读法：由约定派生而未声明，或声明块漏列该路径）。
- evidence: 复算：`sed -n '375,380p' .specify/specs/133-loop-state-recovery/plan.md` → 声明块仅 377–378 两行共 3 路径；`grep -n '065-loop-interruption-recovery/verification.md' .specify/specs/133-loop-state-recovery/plan.md` → 仅 380（不在声明块行内）。
- propagation_surface: `none`

## a2-F009 — data-model 校验规则与旗标表缺「`--salvage` 缺 `--evidence` / `--evidence` 未随 `--salvage`」的退出码分支

- id: a2-F009
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/133-loop-state-recovery/data-model.md:157-158,220`; `.specify/specs/133-loop-state-recovery/research.md:130`
- statement: 号称完整的 20 条校验规则（V-01…V-20）与 §2.1 旗标表都未给出两条参数错误分支的退出码：`--salvage` 未带 `--evidence`、以及 `--evidence` 未随 `--salvage`。`data-model.md:157` 的 `--salvage` 行只写「须带 ≥1 `--evidence`；非合法动作 exit 2」，`data-model.md:158` 的 `--evidence` 行只写「仅随 `--salvage`」，V-13（`data-model.md:220`）只列「非法动作或 `ANOMALY:` 末行 → exit 2」；该分支的退出码只在 `research.md:130`（R-10）「（否则 exit 2）」可查，数据模型自身不可判定。
- evidence: 复算：`sed -n '130p' .specify/specs/133-loop-state-recovery/research.md` → 含「`--evidence` 可重复且仅随 `--salvage`（否则 exit 2）；`--salvage` 必带 ≥1 `--evidence`（否则 exit 2）」；`sed -n '157p;158p;220p' .specify/specs/133-loop-state-recovery/data-model.md` → 三行均无这两条分支的 exit 2 表述。
- propagation_surface: `plan → tasks / implementation（参数错误退出码测试矩阵）`

## 备注（范围与边界）

- 本包为有界只读分析包：未修改任何既有文件；未读取域外文件作判定依据；未写 journal/状态脊；未提交。
- 未检出 CRITICAL（域内无可判定的宪法冲突）；未见需求/计划/数据模型间的重复定义与特性链接漂移（Feature 065 绑定、索引/详情登记面在域内自洽）。
- 未验证项（domain 外）：`.specify/constitution.md` 的 26 条原则与动态渲染、`requirements.md` 的 FR/SC/Assumption/RS 文案、`contracts/` 的 70 条款、`features.md` 的 123 计数与 065 行，均未读取、未作判定依据。
