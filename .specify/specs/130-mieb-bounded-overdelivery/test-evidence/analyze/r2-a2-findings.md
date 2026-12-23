# analyze-r2-a2 — 130-mieb-bounded-overdelivery — Round 2（修复后全量重跑）有界只读分析发现件

- line: `130-mieb-bounded-overdelivery` / run: `r20261218T024002Z-130a` / package: `analyze-r2-a2`
- 日期: 2026-12-18
- 读域（唯一判定依据，均只读）:
  - `.specify/specs/130-mieb-bounded-overdelivery/plan.md`
  - `.specify/specs/130-mieb-bounded-overdelivery/data-model.md`
  - `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md`
  - `.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md`
  - `.specify/specs/130-mieb-bounded-overdelivery/research.md`
- Round-1 对照（仅作 residue 对照）: `test-evidence/analyze/a2-findings.md`、`.specify/.tmp/sdd-loop/tmp/130-mieb-bounded-overdelivery/wp/130-mieb-bounded-overdelivery-analyze-a2-a2-F00{1,2,3,4}.verdict.json`
- 修复提交: `4adcd6221`（repair-r1；FR/SC 集合不变 29/11）
- 口径 owner（规则参考，非判定对象）: `.specify/skills/internal/analyze-artifacts/{SKILL.md, references/detection-and-severity.md, references/validation-and-report.md}`；`.specify/shared/guidelines/decision-tension.md`；`.specify/shared/guidelines/fast-fail.md`
- 本轮模式: full re-run（全量严重级 C/H/M/L 重审）
- 唯一写面: `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/analyze/r2-a2-findings.md`（本文件；未修改任何既有文件）
ANOMALY: (corrected, disclosed) 派发 Assignment 的「唯一写面」字面为 `test-evidence/analyze/r2-r2-a2-findings.md`，与同提示任务正文 `test-evidence/analyze/r2-a2-findings.md` 冲突；按任务正文与跨线先例（line 128 analyze-r2-a2 提示唯一写面 = `r2-a2-findings.md`）为唯一读法，已纠正落盘为 `r2-a2-findings.md`；其余未发现异常。

## 计数摘要

| Severity | Count | IDs |
|----------|-------|-----|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | 0 | — |
| LOW | 4 | r2-a2-F001, r2-a2-F002, r2-a2-F003, r2-a2-F004 |
| Total | 4 | |

按严重级条数: C=0 / H=0 / M=0 / L=4

## Round-1 residue disposition

口径: `fixed` = repair-r1 已修复且 Round 2 不复现；`deferred` = 未修复、当前树仍复现（作为 carried finding 复列）；`rejected` = 不成立。

| Round-1 id | severity | disposition | reason / reproduction |
|------------|----------|-------------|------------------------|
| `a2-F001` | HIGH | fixed | `plan.md:109` T-001 `pole_b` 已改写为反题所服务的约束（历史读数须落盘可读文档、与 FR-015 零落盘互斥）；`decision`（L105）不满足 `pole_b`，判据 3 成立。`validate-decision-tensions.py --json`：status ok、`dtr-*` 六标签全 pass、records=3 |
| `a2-F002` | HIGH | fixed | `plan.md:120` T-002 `pole_b` 已改写为配置轮换约束（原句须归 facts 条目拥有并由引擎读取，与 FR-009 不可改写意图互斥）；`decision`（L116）不满足 `pole_b`，判据 3 成立；同 validator ok |
| `a2-F003` | HIGH | fixed | `plan.md:131` T-003 `pole_b` 已改写为共享编辑面约束（共享常量应经独立裁定、不随内容特性同趟改动，与 FR-019 同趟抬升互斥）；`decision`（L127）不同时满足两极，判据 3 成立；同 validator ok |
| `a2-F004` | HIGH | fixed | `data-model.md:88`（E-9）、`:112`（E-10 candidates）、`:117`（十键）、`:141`（I-8）现一致定义：`accepted` 行 `reason = null` 且 `bound_index` 为接受序 1…n，`rejected` 行 `reason` 为 E-9 拒绝令牌之一且 `bound_index = null`；`quickstart.md:70` 补 `reason: null` |
| `a2-F005` | MEDIUM | fixed | `data-model.md:126` E-11 现为「否则为 `null`（键在位，不缺席）」；与同表值域「固定句或 null」、`I-1`（L134）与 `quickstart.md:71,112,159,179` 一致，无「缺席」二义 |
| `a2-F006` | MEDIUM | fixed | `feature-ref.md:92` 新增「条款覆盖说明」：C-48 仅绑 SC-009 与 SC-005（无 FR 绑定），34 个不同条款 + C-48 = 35；与 `plan.md:66,95`「C-48 仅绑 SC」一致；FR 表 distinct 计数复算仍 34 |
| `a2-F007` | MEDIUM | fixed | `data-model.md:143` I-10 已限定「在 `evaluated` 状态下」，并注明 `not_evaluated` 时 `verdict`/`degree` 为 null；与 E-7（L80）、E-10（L109）不再冲突 |
| `a2-F008` | LOW | fixed | `plan.md:47` PA6 现为「`data-model.md` E-9 / E-10 所列表」；拒绝令牌表在 E-9（L90-99）、not-evaluated 理由集在 E-10（L115） |
| `a2-F009` | LOW | fixed | `plan.md:68` Constitution Check 行 III 现为「PA1…PA13」；Plan Assumptions 实有 PA1…PA13（L42-54） |
| `a2-F010` | LOW | fixed | `research.md:200` D-10 Rationale 现为「F-5/F-6/F-7，F-4 为零命中」；与 `plan.md:325`「F-1…F-4 显式零命中」一致 |
| `a2-F011` | LOW | fixed | `plan.md:95` 复检要点 ② 标签现为「候选行十键、已应用增量行七键、降级顺序与降级读数七键形态」，与 `data-model.md` E-10/E-11 嵌套层级对应 |
| `a2-F012` | LOW | deferred | 修复提交 4adcd6221 未改 `plan.md:351-357` F-4：pattern/command 仍仅含 8 个拒绝令牌中的 3 个（3/8）；当前树仍复现 → carried as `r2-a2-F001` |

Residue counts: fixed = 11 / deferred = 1 / rejected = 0

## 发现

### r2-a2-F001

- **id**: r2-a2-F001
- **severity**: LOW
- **category**: underspecification（Pass C / 扫描覆盖）
- **carried_from**: a2-F012
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:351-357`（F-4：标题 L351、pattern L353、command L355、hits L357）
- **statement**: F-4 标题称覆盖「新声明域标识（… / 拒绝令牌）」，但 pattern 只枚举 8 个拒绝令牌中的 3 个（`decision-not-eligible`、`beyond-category-allowance`、`beyond-step-bound`）；其余 5 个（`outside-delta-set`、`not-in-user-scope`、`reverses-explicit-decision`、`duplicate-element`、`no-grounding-evidence`）未入扫描；「F-4 显式零命中」只对这 3 个令牌成立，对另 5 个令牌的既有测试命中无覆盖。
- **evidence**: `sed -n '353p' plan.md` 的 pattern 字面量；与 `sed -n '92,99p' data-model.md` 的 8 个拒绝令牌逐项比对，命中 3/8；`sed -n '353p' plan.md | grep -c 'outside-delta-set\|not-in-user-scope\|reverses-explicit-decision\|duplicate-element\|no-grounding-evidence'` → 0。
- **propagation_surface**: 计划 → 任务 / 实现

### r2-a2-F002

- **id**: r2-a2-F002
- **severity**: LOW
- **category**: inconsistency（Pass F）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:16`（Summary 事实条目枚举）↔ `data-model.md:19-29`（E-2 十一键）↔ `feature-ref.md:16`（十一域枚举）
- **statement**: plan Summary 以「拥有全部机器可读值域——」引入无「等」的完整枚举（判决令牌、逐判决类别允许量、degree 度量与阈值、per-run 上限、投影字段集、class/disposition 域、三组封闭理由集 = 10 个域），漏列 E-2 的 `evaluation_states`（读数状态域 `evaluated`/`not_evaluated`）；feature-ref 同一枚举写「十一域」并含「状态」，两处枚举不一致。
- **evidence**: `sed -n '16p' plan.md` 逐项对照 `sed -n '19,29p' data-model.md` 的 11 个 statement 键（差集 = `evaluation_states`）；`sed -n '16p' feature-ref.md` 写「十一域：判决/状态/…」；`sed -n '19,29p' data-model.md | grep -c '^| `'` → 11。
- **propagation_surface**: none

### r2-a2-F003

- **id**: r2-a2-F003
- **severity**: LOW
- **category**: ambiguity / inconsistency（Pass B/F，术语漂移）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/data-model.md:130`（E-12 `degraded/<reason>/`）↔ `data-model.md:115`（E-10 理由令牌）↔ `plan.md:270-293`（Expected Artifact Set 降级夹具路径）
- **statement**: E-12 称降级夹具位于 `tests/fixtures/mieb/degraded/<reason>/`，但 9 个单树夹具目录使用缩写 slug（`user-missing/-unreadable/-incomplete`、`agent-*`、`candidate-*`），与 E-10 的 reason 令牌（`user-projection-*`、`agent-projection-*`、`candidate-input-*`）不一致；按 `<reason>` 字面（理由令牌）解析这 9 个路径会落空，实际路径以 EAS 的缩写目录名为准；`facts-invalid` 另由 4 个 `facts-invalid-*` 变体树实例化（E-12 已说明）。
- **evidence**: `sed -n '130p' data-model.md`（`degraded/<reason>/`）；`sed -n '115p' data-model.md`（13 个理由令牌）；`grep -oE '^\| `tests/fixtures/mieb/degraded/[^/]+' plan.md | sed 's/.*degraded\///' | sort -u` → `agent-incomplete/agent-missing/agent-unreadable/candidate-incomplete/candidate-missing/candidate-unreadable/facts-incomplete/facts-invalid-cap-range/facts-invalid-non-integer/facts-invalid-threshold-range/facts-invalid-unknown-member/facts-missing/facts-unreadable/user-incomplete/user-missing/user-unreadable`（9 个不含 `-projection-`/`-input-` 的缩写）。
- **propagation_surface**: none

### r2-a2-F004

- **id**: r2-a2-F004
- **severity**: LOW
- **category**: inconsistency（Pass F）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md:81,88`（SC→证据载体 表 SC-002 / SC-009 行）↔ `plan.md:498,505`（SC Acceptance Coverage 表）
- **statement**: feature-ref 的「SC → 证据载体」表比 plan 的 Success Criteria Acceptance Coverage 表少两类验证载体且未标「等」：SC-002 缺 `tests/contract/test_mieb_engine.py`（facts-invalid 腿），SC-009 缺 `flow-class-check.py --action lookup`；两表同为 SC→证据映射，仅据 feature-ref 会漏掉这两条验证路径。
- **evidence**: `sed -n '81p' feature-ref.md` vs `sed -n '498p' plan.md`（SC-002）；`sed -n '88p' feature-ref.md` vs `sed -n '505p' plan.md`（SC-009）；复算：`sed -n '81p' feature-ref.md | grep -c test_mieb_engine` → 0；`grep -c 'flow-class-check' feature-ref.md` → 0。
- **propagation_surface**: none

## 已核验且未出发现的要点（复算留痕）

- **Constitution Check**：26 行（`awk` 计 `| I |`…`| XXVI |` = 26），锚点顺序 `## Constitution Check` L56 → `## Decision Tensions` L97 → `## Project Structure` L136 连续；Gates Status 26/26 Pass；`validate-decision-tensions.py --spec … --json` → status ok、errors 0 / warnings 0、records 3、六标签全 pass（cross-domain 校验，仅佐证）。
- **Decision Tensions**：T-001…T-003 六字段 + 双极点行文法完整，`antithesis` 均为可独立采纳方案且给出更优条件，`discriminating_evidence` 二值、`expected_sacrifice` 绑定 `SC-008/SC-004/SC-007 Source ↓`，`revision_trigger` 在位；修复后三对极点均不双满足（判据 3 恢复成立），无稻草人/不可判定措辞。
- **Expected Artifact Set**：122 成员行 = feature-delivery 106 + standard-spec-stage 11 + pinned-test 3 + lifecycle-target 2；`tests/fixtures/mieb/` 成员 90 行与 plan.md:38「90 个夹具文件」一致；降级 16 树（12 单树 + 4 `facts-invalid-*` 变体）与 E-12/S-6 一致；变异夹具 2 个；镜像义务 5 行与 feature-ref 镜像映射 5 行一致（含 `generate-instructions.sh` projected 镜像说明）。
- **data-model**：12 个 E 实体 + 12 条 I 不变量；E-2 11 个 statement 键；三组理由集 2/8/13 计数一致；阈值 3/3 标定方向「条目 → 夹具」在 PA2、E-2、research D-2 一致；E-9 评估顺序与 plan.md:17 摘要顺序逐项一致；`no_over_delivery` 规则（E-11/I-1/I-2/quickstart 四例）一致；`degree` 关系（E-7/E-10/I-2/I-3/I-10）一致。
- **quickstart**：S-1…S-6 六块均含逐例免责声明 + Premises + Pinned by；预期读数与 E-12/PA9 一致（typo small/1、omitted-flag bounded-max/3、semantic-error small/2、no-evidence off/0、over-reach small/1）；降级读数含 `grounding_evidence: []`（与 I-1 一致）。
- **feature-ref / research**：FR 行 29 / SC 行 11；FR→条款表 34 个 distinct 条款 + C-48 说明 = 35；overlap 44 = same-path 32（25+7）+ nested-path 12（7+2+1+1+1）；research R-1…R-10、D-1…D-10、RU-1…RU-2 齐全，plan 摘要计数一致；研究测量抽核（worktree 实测，仅佐证）：模板 39104 B / 43 节 / 333 行，live 42942 B / 44 节 / 353 行，`generate-instructions.sh:131` `INSTRUCTIONS_BUDGET_BYTES=43008`，`declaration_reader.py` 496 行、`script_interface_cli.py` 642 行、facts 45 个 / 13 个 `mapping`、`tests/contract` 447 / `tests/unit` 111、五个集成 owner 行数 669/149/310/212/187。
- **Fact Impact Sweep**：F-1…F-3 与 F-5…F-8 结构完整；affected 3 文件 7 唯一行（F-5:1；F-6:4；F-7:+2，534-535 共享）与 plan.md:325 读数一致；F-4 残余见 r2-a2-F001。
- **Execution Premises / Inherited Blockers / SC Acceptance Coverage**：EP-001…EP-010 十行全 `verified`；依赖声明 12 个、源行 16 + 零行读数 1 = 17 表行；SC 覆盖表 11 行覆盖 SC-001…SC-011。

## Cross-domain notes（未作判定依据）

- 宪法正文、`requirements.md`、`contracts/`、`tasks.md`、`checklists/`、`.specify/features*`、`tests/` 与 `test-evidence/*` 本体均在读域之外，未据以判定；涉及 FR/SC/条款正文、features 登记、契约可追溯性行与实测原始读数的引用均标 `cross-domain`，未验证。
- 额外只读复算仅用于工作树数值佐证（M-02/M-03/M-04/M-05 相关行数/字节/计数与 owner 文档行数），不作为任何 finding 的判定依据。
