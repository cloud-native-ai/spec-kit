# analyze-r2-a2 findings — 133-loop-state-recovery（analyze 第 2 轮有界只读分析包）

- line: `133-loop-state-recovery` · run: `r20261218T024000Z-133a` · package: `analyze-r2-a2`
- round: 2（repair-r1 `1bfd5b04a` 之后全量重跑）
- date: 2026-12-18
- read domain（判定只依据这 5 个文件）: `.specify/specs/133-loop-state-recovery/` 下 `plan.md` / `data-model.md` / `quickstart.md` / `feature-ref.md` / `research.md`
- comparison object（仅作闭合核对比对）: `test-evidence/analyze/a2-findings.md`（R1）
- method: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- concurrency: requested=24 · effective=1 · effective_reason=single-unit
- severity counts: CRITICAL 0 · HIGH 0 · MEDIUM 4 · LOW 6 · total 10
- anomaly: 未发现异常（无就地修复；未修改任何既有文件）

| id | severity | category | artifact | propagation_surface |
|----|----------|----------|----------|---------------------|
| r2-a2-F001 | MEDIUM | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:429`; `.specify/specs/133-loop-state-recovery/feature-ref.md:84` | plan → tasks / review |
| r2-a2-F002 | MEDIUM | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:60`; `.specify/specs/133-loop-state-recovery/research.md:166-173` | plan → review |
| r2-a2-F003 | MEDIUM | coverage-gap | `.specify/specs/133-loop-state-recovery/data-model.md:9-29`; `.specify/specs/133-loop-state-recovery/research.md:104,145,153` | plan → tasks / implementation |
| r2-a2-F004 | MEDIUM | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:406`; `.specify/specs/133-loop-state-recovery/research.md:169`; `.specify/specs/133-loop-state-recovery/data-model.md:169,174,225` | plan → tasks / implementation |
| r2-a2-F005 | LOW | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:416`; `.specify/specs/133-loop-state-recovery/quickstart.md:19-26` | none |
| r2-a2-F006 | LOW | inconsistency | `.specify/specs/133-loop-state-recovery/quickstart.md:176-179`; `.specify/specs/133-loop-state-recovery/plan.md:169-197` | none |
| r2-a2-F007 | LOW | inconsistency | `.specify/specs/133-loop-state-recovery/plan.md:375-380,393` | none |
| r2-a2-F008 | LOW | underspecification | `.specify/specs/133-loop-state-recovery/data-model.md:157-158,220`; `.specify/specs/133-loop-state-recovery/research.md:130` | plan → tasks / implementation |
| r2-a2-F009 | LOW | underspecification | `.specify/specs/133-loop-state-recovery/data-model.md:145,170,174,221` | plan → tasks / implementation |
| r2-a2-F010 | LOW | underspecification | `.specify/specs/133-loop-state-recovery/data-model.md:72,82,145-146,220`; `.specify/specs/133-loop-state-recovery/research.md:131,146,148` | plan → tasks / implementation |

## r2-a2-F001 — SC-003 的条款映射在 plan 与 feature-ref 之间漂移（差集 {C-62}；carried over from a2-F002）

- id: r2-a2-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:429`; `.specify/specs/133-loop-state-recovery/feature-ref.md:84`
- statement: 同一成功判据 SC-003 的验收条款集合在两份 plan 产物中不一致：`plan.md:429` 的 Success Criteria Acceptance Coverage 行写「C-17…C-26、C-45、C-46」，`feature-ref.md:84` 的 §6 行写「C-17…C-26, C-45, C-46, C-62」；差集为 `{C-62}`。SC-003 的验收条款边界（是否含脚本接口声明 C-62）不可唯一判定，tasks 的 SC→条款覆盖记账会继承其中一份。
- evidence: 复算：`grep -n 'SC-003' plan.md feature-ref.md` → plan.md:429 无 C-62、feature-ref.md:84 含 C-62；逐行脚本比对 SC-001…SC-010 的条款集合，仅 SC-003 一行有差（only-fr: [62]，only-plan: []）。
- propagation_surface: `plan → tasks / review（SC-003 验收条款映射与覆盖记账）`

## r2-a2-F002 — Constitution Check 行 III 证据「R-01…R-16 每项含被否方案与否决理由」与 research 实文不符（carried over from a2-F005）

- id: r2-a2-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:60`; `.specify/specs/133-loop-state-recovery/research.md:166-173`
- statement: `plan.md:60`（Constitution Check 行 III 的 Evidence 单元）宣称「research R-01…R-16 每项含被否方案与否决理由」，但 `research.md` 的 R-16（第 166–173 行）没有 `**Decision**`/`**Rejected**` 字段，其子项 R-16a…R-16f 也未给出被否方案与否决理由；`Rejected` 字段只出现在 R-01…R-15（15 条）。门表证据陈述与实文不符。
- evidence: 复算：`grep -c '^- \*\*Rejected\*\*' research.md` → 15；`sed -n '166,173p' research.md | grep -c 'Rejected'` → 0；`grep -c '^### R-' research.md` → 16。
- propagation_surface: `plan → review（Constitution Check 行 III 证据复核）`

## r2-a2-F003 — data-model 的 E-01 未建模 recover 写入的 `spine_retry_reason` / `spine_stall_reason`（carried over from a2-F006）

- id: r2-a2-F003
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/133-loop-state-recovery/data-model.md:9-29`（E-01 字段表 11-26）; `.specify/specs/133-loop-state-recovery/research.md:104,145,153`
- statement: `research.md:104`（R-05）列出 `recover` 写入的前缀键集合包含 `spine_retry_reason` 与 `spine_stall_reason`，`research.md:145`（R-12）与 `research.md:153`（R-13）分别规定 `retry`/`stop` 写入之；但 `data-model.md` 全文 0 次出现这两个字段：E-01 字段表（第 11–26 行；E-01 节 9–29）未建模其类型与必填状态，V-01…V-20 亦无对应校验约束。数据模型与 research 写入面存在覆盖缺口。
- evidence: 复算：`grep -c 'spine_retry_reason\|spine_stall_reason' data-model.md` → 0；同 pattern 对 `research.md` → 行 104/145/153；`sed -n '11,26p' data-model.md` 为 E-01 全部字段行，无这两个键。
- propagation_surface: `plan → tasks / implementation（spine 写入字段集与 check-spine 校验规则）`

## r2-a2-F004 — plan 的措辞裁决 (b) 与 research/data-model 在「dry-run 且窗口未知」上的行为冲突（new，repair-r1 引入）

- id: r2-a2-F004
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:406`; `.specify/specs/133-loop-state-recovery/research.md:169`; `.specify/specs/133-loop-state-recovery/data-model.md:169,174,225`
- statement: repair-r1 把 research R-16b、data-model §2.2 与 V-18 统一为「窗口未知（`--window` 与快照 `thresholds.window` 皆缺）时 dry-run 与 `watch --apply` 均 `refused(window-unknown)` exit 1 零写」，但 `plan.md:406` 的 Requirement wording adjudications (b) 未同步，仍写「dry-run 只报告计划、不写入」并把 `refused(window-unknown)` 仅挂于 `watch --apply`。同一对象（`watch` 动作的 dry-run ∧ 窗口未知）在两处给出互斥结果：plan 读法为报告计划（exit 0），research/data-model 读法为拒绝 exit 1 零写。
- evidence: 复算：`sed -n '406p' plan.md | grep -o 'dry-run 只报告计划、不写入'` 命中；`sed -n '169p' research.md` 含「两者皆缺时 dry-run 与 `watch --apply` 均 `refused(window-unknown)`（exit 1，零写）」；`grep -n 'window-unknown' data-model.md` → 159/169/174/225，其中 169 行 dry-run 列含「窗口未知→`refused(window-unknown)` exit 1 零写」，225 行 V-18 含「dry-run 与 `--apply` 均 `refused(window-unknown)` 零写」。
- propagation_surface: `plan → tasks / implementation（dry-run 窗口未知的 result / 退出码断言）`

## r2-a2-F005 — plan 声称 S-1 有「5 条只读命令」，quickstart 表实为 6 条（carried over from a2-F003）

- id: r2-a2-F005
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:416`; `.specify/specs/133-loop-state-recovery/quickstart.md:19-26`
- statement: `plan.md:416` 的 Phase 1 摘要写 quickstart「S-1 已执行基线（5 条只读命令的实测读数）」，但 `quickstart.md` S-1 实测表（第 19–26 行，命令行 21–26）实有 6 条命令：validate-requirements / pre-analyze-check / validate-decision-tensions / sync-mirrors --check / loop-state --version / watch-target --help。计数与表体不符。
- evidence: 复算：`sed -n '19,26p' quickstart.md | grep -c '^| \`'` → 6；`sed -n '416p' plan.md | grep -o '5 条只读命令'` 命中。
- propagation_surface: `none`

## r2-a2-F006 — quickstart「测试路径集合是 EAS 成员」与实际命令集合不一致（carried over from a2-F004）

- id: r2-a2-F006
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/quickstart.md:176-179`; `.specify/specs/133-loop-state-recovery/plan.md:169-197`
- statement: `quickstart.md:179` 括注声称「测试路径集合是本 plan 的 Expected Artifact Set 成员」，但 `quickstart.md:176` 的测试入口命令含 `tests/contract/test_sdd_loop_driver_skill.py`，该路径不在 `plan.md` 的 Expected Artifact Set 表（第 169–197 行；测试成员仅 4 个新模块 + `tests/contract/test_loop_state_contract.py`，第 191–195 行）。该既有测试模块在 plan 中只出现在镜像核对（第 209 行）与 Fact Impact Sweep scope（第 304–305 行）等处。按该句核对变更集会出现 1 个未登记路径。
- evidence: 复算：`grep -n 'test_sdd_loop_driver_skill' plan.md` → 209/304/305/339/368（均非 EAS 表行）；`sed -n '169,197p' plan.md | grep -c 'test_sdd_loop_driver_skill.py'` → 0；`sed -n '176p' quickstart.md` 含该路径；`sed -n '179p' quickstart.md` 含 EAS 成员措辞。
- propagation_surface: `none`

## r2-a2-F007 — Inherited Blockers 的依赖声明块未含被引用的 065 `verification.md` 路径（carried over from a2-F008）

- id: r2-a2-F007
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/plan.md:375-380,393`
- statement: `plan.md:375-378` 的依赖制品声明块只声明 3 条路径（065 详情、058 详情、058 verification）并写明「the checker reads only the paths in this block」，但同节三源抽取读数（`plan.md:380`）引用第 4 条路径 `.specify/specs/065-loop-interruption-recovery/verification.md` 的存在性（第 393 行零行读数亦以「065 `verification.md`」指同一对象）。声明路径集合与引用路径集合不一致（两种读法：由约定派生而未声明，或声明块漏列该路径）。
- evidence: 复算：`sed -n '375,378p' plan.md | grep -c 'verification.md'` → 1（仅 058 的 verification，共 3 路径）；`grep -n '065-loop-interruption-recovery/verification.md' plan.md` → 仅 380（不在声明块行内）。
- propagation_surface: `none`

## r2-a2-F008 — data-model 校验规则与旗标表缺「`--salvage` 缺 `--evidence` / `--evidence` 未随 `--salvage`」的退出码分支（carried over from a2-F009）

- id: r2-a2-F008
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/133-loop-state-recovery/data-model.md:157-158,220`; `.specify/specs/133-loop-state-recovery/research.md:130`
- statement: 号称完整的 20 条校验规则（V-01…V-20）与 §2.1 旗标表都未给出两条参数错误分支的退出码：`--salvage` 未带 `--evidence`、以及 `--evidence` 未随 `--salvage`。`data-model.md:157` 的 `--salvage` 行只写「须带 ≥1 `--evidence`；非合法动作 exit 2」，`data-model.md:158` 的 `--evidence` 行只写「仅随 `--salvage`」，V-13（`data-model.md:220`）只列「非法动作或 `ANOMALY:` 末行 → exit 2」；该分支的退出码只在 `research.md:130`（R-10）「（否则 exit 2）」可查，数据模型自身不可判定。
- evidence: 复算：`sed -n '157p;158p;220p' data-model.md | grep -c 'exit 2'` → 3（三条命中均为其它分支的 exit 2，均不含这两条参数错误分支）；`sed -n '130p' research.md | grep -o '否则 exit 2' | wc -l` → 3（含 `--evidence` 与 `--salvage` 两条）；`sed -n '130p' research.md` 含「`--evidence` 可重复且仅随 `--salvage`（否则 exit 2）；`--salvage` 必带 ≥1 `--evidence`（否则 exit 2）」。
- propagation_surface: `plan → tasks / implementation（参数错误退出码测试矩阵）`

## r2-a2-F009 — `refused(missing-context)` 的适用范围（dry-run vs `--apply`）在 data-model 内两读并存（new）

- id: r2-a2-F009
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/133-loop-state-recovery/data-model.md:145,170,174,221`
- statement: E-12 拒绝面（`data-model.md:145`）与 V-14（`data-model.md:221`）把「repo/spec_dir 未解析 → `refused(missing-context)`」写成 `resume` 的无条件拒绝面；§2.2 公共拒绝（`data-model.md:174`）引导句写「（dry-run 与 `--apply` 同）」，同句条目却限定为「`--apply` 阶段 `state_dir`/`stage`/`repo`/`spec_dir` 未解析（变更动作需要）」，而 §2.2 的 `resume` dry-run 行（`data-model.md:170`）只写「dry-run, applied=false, exit 0」。于是「`resume` dry-run ∧ repo/spec_dir 未解析」的 result / 退出码（`refused(missing-context)` exit 1 还是 `dry-run` exit 0）不可唯一判定。
- evidence: 复算：`grep -n 'missing-context' data-model.md` → 145、174、221（+ research.md:146）；`sed -n '170p' data-model.md` 为 resume dry-run 行（无拒绝注记）；`sed -n '174p' data-model.md` 同行并存「（dry-run 与 `--apply` 同）」与「`--apply` 阶段 …（变更动作需要）」两个限度语。
- propagation_surface: `plan → tasks / implementation（missing-context 拒绝的 dry-run/apply 分支断言）`

## r2-a2-F010 — `--salvage` 重分类为 resume 与 attempt-unknown 降级的先后/取值未定义（new）

- id: r2-a2-F010
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/133-loop-state-recovery/data-model.md:72,82,145-146,220`; `.specify/specs/133-loop-state-recovery/research.md:131,146,148`
- statement: repair-r1 确立「attempt 未知时 `resume` 不成立并降级 `retry(attempt-unknown)`、不产生提交」（`data-model.md:72,82,145-146,221`；`research.md:146,148`），而 R-10a/V-13 仍写「决议动作为 `retry(salvage-not-recorded)` 且末行非 `ANOMALY:` 时 `--salvage` 合法并重分类为 `resume(salvage-accepted)`（先写 `spine_salvage*` 再提交）」（`research.md:131`；`data-model.md:220`）。两者相交的场景（`retry(salvage-not-recorded)` ∧ attempt 未知 ∧ 带 `--salvage --evidence`）未定：重分类先于 attempt 检查则与「attempt 未知不产生 resume 提交」冲突；attempt 检查先于重分类则 `--salvage` 落在 `retry(attempt-unknown)` 上（应 exit 2）抑或仍写 `spine_salvage*` 并使 `--salvage` 合法，两读并存。实现与测试无法唯一判定。
- evidence: 复算：`grep -n '重分类' research.md data-model.md` → research.md:60,131,168 与 data-model.md:157,220；`grep -n 'attempt-unknown' data-model.md research.md` → 72/145/146/221（data-model）、146/148（research），无一处把两者连起来；`sed -n '220p' data-model.md` 与 `sed -n '131p' research.md` 的合法重分类条文均无 attempt 条件。
- propagation_surface: `plan → tasks / implementation（salvage 重分类 × attempt 缺失组合的断言）`

## R1 经确认 C/H 闭合核对表（对照 `test-evidence/analyze/a2-findings.md`）

| finding id | 状态 | 当前制品位置证据 |
|------------|------|------------------|
| a2-F001（HIGH，inconsistency：`resume` 在 attempt 未知时判据自相矛盾） | **已闭合** | ① `data-model.md:72`：阶梯 ⑨ 改为「`resume`（产物齐备 ∧ 末行非 `ANOMALY:` ∧（末行哨兵 ∨ 完整 salvage 记录））；`resume` 仅当 attempt 已知才成立——attempt 未知且其余上述前提成立时动作降级为 `retry(attempt-unknown)`（C-48）」；② `data-model.md:82`：`spine_recovery_attempt` 类型改 `numeric string`，写明「缺失 attempt 的 `retry` 按 `0`；不写空串或字面量 `unknown`」；③ `data-model.md:145-146`：E-12 拒绝面与提交行写明 attempt 未知 → 降级 `retry(attempt-unknown)`（不产生提交）、`<n>` 为数值 attempt；④ `data-model.md:221`：V-14 同读法；⑤ `research.md:146,148`：R-12 同读法（原「attempt 未知写字面量 `unknown`」已删）。复算：`grep -n 'attempt-unknown' data-model.md research.md` → data-model 72/145/146/221 + research 146/148；`grep -n '字面量 .unknown.' data-model.md research.md` → 仅 data-model:82 的禁止句（无正向写入） |

- 复算命令：`grep -n 'attempt 未知' data-model.md research.md`；`sed -n '72p;82p;145p;146p;221p' data-model.md`。
- 结论：R1 唯一经确认 C/H（a2-F001）已闭合；本轮 CRITICAL 0 · HIGH 0。

## R1 其余 findings（M/L，非确认 C/H，对照用）

| R1 id | R1 severity | 复核结果 | R2 归并 |
|-------|-------------|----------|---------|
| a2-F002 | MEDIUM | 未闭合（plan.md:429 仍缺 C-62） | r2-a2-F001 |
| a2-F005 | MEDIUM | 未闭合（research R-16 仍无 Rejected 字段） | r2-a2-F002 |
| a2-F006 | MEDIUM | 未闭合（data-model 仍 0 命中两字段） | r2-a2-F003 |
| a2-F007 | MEDIUM | 已闭合（`data-model.md:82` 值域改写为 numeric string；`research.md:148` 对齐） | — |
| a2-F003 | LOW | 未闭合（plan.md:416 仍写 5 条） | r2-a2-F005 |
| a2-F004 | LOW | 未闭合（quickstart.md:179 仍称 EAS 成员） | r2-a2-F006 |
| a2-F008 | LOW | 未闭合（声明块仍 3 路径） | r2-a2-F007 |
| a2-F009 | LOW | 未闭合（V-13/旗标表仍无该 exit 2） | r2-a2-F008 |

## 覆盖与抽样读数（C/H = 0 的证据面）

- 计数复算：`data-model.md` E 节 12（E-01…E-12）/ I 项 13（I-01…I-13）/ V 项 20（V-01…V-20）；`research.md` M 节 10（M-01…M-10）/ R 节 16（R-01…R-16）；`quickstart.md` S 节 10（S-1…S-10）；`plan.md` F 项 14（F-1…F-14）/ EP 行 6（EP-001…EP-006）/ Constitution Check 原则行 26（I…XXVI，全 ✅ Pass，0 Fail/Partial）/ SC 行 10；`feature-ref.md` FR 行 20（FR-001…FR-020，无重复）/ SC 行 10（SC-001…SC-010，无重复）。
- FR→条款覆盖：脚本展开 §5 全部范围写法后 C-01…C-70 覆盖 70/70（missing=[]）；逐行核对各 FR 行的「契约文件」列与条款号段一致（check-spine C-01…C-16 / recovery-program C-17…C-48 / interruption-forms C-49…C-57 / compatibility-and-tests C-58…C-70）。
- SC→条款覆盖对照：脚本逐行比对 `plan.md:425-436` 与 `feature-ref.md:82-91` 的条款集合，9/10 行相同，仅 SC-003 有差集 {C-62}（r2-a2-F001）。
- Decision Tensions：`## Decision Tensions`（plan.md:89）直接位于 `## Constitution Check`（:50）与 `## Project Structure`（:115）之间；T-001/T-002 编号唯一递增，字段（decision/antithesis/binding_constraints 两极点/discriminating_evidence/expected_sacrifice/revision_trigger）齐全。
- Fact Impact Sweep 内部算术：F-1…F-14 共 14 条；`affected` 行 138/141/146/152/155 去重后 5 行 / 1 个测试函数，与 Reading 行一致；其余命中均为 coincidental。
- 镜像/交付面：plan Mirror Obligations 4 对源→镜像 + 1 条 no-mirror 行，与 feature-ref §4（4 + 1）及 Expected Artifact Set 的 4 条镜像成员一致；feature-ref §3 交付根 10 行、§5 20 行、§6 10 行、§7 4 行与 plan Phase 1 摘要声明一致。

## 备注（范围与边界）

- 本包为有界只读分析包：未修改任何既有文件；未读取域外文件作判定依据（`requirements.md`、`contracts/`、constitution、`features.md`、`tasks.md`、`tests/` 均未读取）；未写 journal/状态脊；未提交。
- 未检出 CRITICAL（域内 26 行 Constitution Check 全 Pass，未见可判定的宪法冲突）；未见重复定义、特性链接漂移（Feature 065 绑定与生命周期登记面在域内自洽）。
- cross-domain（仅作引用对象，未作判定依据）：constitution 的 26 条原则原文、requirements 的 FR/SC/Assumption/RS 文案、contracts 的 C-01…C-70 条款正文与 C-48 词表成员、features.md 的 `Total Features` 计数。
- R1 findings 原件仅作闭合核对比对；本包判定均以当前 5 个域内制品为准。
