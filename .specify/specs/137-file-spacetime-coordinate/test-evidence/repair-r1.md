# Feature 137 — Analyze repair-r1

- **worker**: analyze repair-r1 执行者（叶子；不派发驱动、不写状态脊、不加载驱动/循环技能）
- **日期**: 2026-12-23
- **worktree**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/137-file-spacetime-coordinate`
- **baseline HEAD**: `9fc5885fbbac7dcac5541eca0ccc69e9bfa1feb1`
- **输入 findings**: `test-evidence/analyze/verify-h1.md`、`verify-h2.md`（fresh-context 独立复核 confirm 的 7 条 HIGH）与 `a1/a2/a3-findings.md`
- **协议边界**: 未改变协议设计（仍 `file://<filepath>@<hash>`、last-`@` 切分、零转义、9 类结果）；仅做制品一致性修复
- **门读数**: 见 `test-evidence/repair-r1-gates.txt`（全部 rc=0）

**结论**: **7/7 confirmed HIGH 已关闭**（a1-F001、a1-F002、a2-F001、a2-F002、a3-F001、a3-F002、a3-F003）；其中 a1-F002 与 a2-F002 同根，一次半角术语修订同时关闭两条。另以低风险方式顺带修正 2 条 MEDIUM（a3-F005 变异演练目标、a3-F006 close-out 身份语义，折入任务文本）；其余 MEDIUM/LOW 留作 residue 转 implement。

---

## 1. a1-F001（HIGH · verify-h1 confirm）— 值域副本冲突

**根因**: FR-013/SC-004 无条件禁止「第二份对外值域副本/第二份封闭元组」，与 plan T-005 / C-30 / Complexity Tracking 要求引擎代码保留 6 个值域成员表并做集合相等断言自相矛盾。

**修复（单一真源裁决）**: 明确引擎的「最小发射条件表」**就是**每次动作前经 `scripts/python/declaration_reader.py` 读取声明事实所得的值域（单一真源）；发射与断言所用成员词表来自该读取结果；引擎代码 MUST NOT 硬编码第二份对外值域副本；事实缺失/损坏/结构键集不合 exit 2。

- `requirements.md:203`（FR-013）：改写断言/失败措辞为读取所得值域为唯一发射词汇、不硬编码第二份副本、结构/键集不合 exit 2 且不静默默认。
- `requirements.md:137`（US4 场景 3）、`:180`（边缘情形）、`:272`（Declaration Fact 实体）、`:289`（A-11）、`:308`（RS-005）、`:339`（SC-004）、`:404`（Clarification Q7）：同步为同一口径（「无第二份硬编码值域副本」「唯一发射词汇」）。
- `plan.md:55`（Constitution XIV 由 `⚠ Partial` 改为 `✅ Pass`）、`:69`（`26 Pass + 0 Partial + 0 Fail`）、`:71`（Re-check 同步）、`:123-132`（T-005 重写：decision/antithesis/pole_a/pole_b/discriminating_evidence/expected_sacrifice/revision_trigger）、`:393-395`（Complexity Tracking 无宪法违规）。
- `contracts/engine-interface.contract.md:38`（C-30）：校验顶层键/statement 6 键/成员类型结构/canonical_form_tokens 2 键/exit_codes 3 键；最小发射条件表 MUST 即读取所得值域，不得硬编码第二份副本；`:71` 可追溯性判定同步。
- `data-model.md:165`（I-12）、`:187`（V-18）：断言相等改为读取所得值域为唯一发射词汇、结构键集失配。
- `research.md:66`（R-07）：同步裁决措辞。
- `tasks.md:22`（DoD-4）、`:176`（T008 篡改反例改为 missing key/wrong type/extra statement key/leftover anchor_kinds）、`:243`（T033 重写为 fact-read value domain 作为唯一发射条件表、不硬编码第二份副本）。

**修复后读数**:
- 规格检索：旧冲突措辞 `无第二份封闭元组`/`集合相等断言` 已从 requirements 与 plan 正文消除（仅存于 T-005 被拒反题 `antithesis`/`discriminating_evidence` 与 135 现状测量 `M-04` 的描述语境）。
- `validate-decision-tensions.py`：`status: ok`，5 records，0 error / 0 warning（T-005 `expected_sacrifice` 为 `SC-004 Source ↓`，映射到已声明 SC Source）。
- `pre-analyze-check --stage plan` / `--stage tasks`：均 `decision=pass errors=0`。
- XIV 判定复核：`plan.md:55` `✅ Pass`，`Gates Status` `26 Pass + 0 Partial + 0 Fail`，Complexity Tracking 无违规行。

---

## 2. a1-F002 + a2-F002（HIGH ×2 · 同一根因）— 全角括号违反 Bilingual Expression

**根因**: STR-007 首选术语使用全角括号 `文件时空坐标（File Space-Time Coordinate）`，违反 `.specify/shared/guidelines/bilingual-expression.md:48` 半角括号与 `:55` 唯一形态正则 `[^\s()（）]+\([^()\n]+\)`，且检查器对全角紧贴判 `full-width-parens` error。

**修复**: 首选术语统一改为半角 `文件时空坐标(File Space-Time Coordinate)`，并全链重钉。

- `requirements.md:370`（STR-007 值）、`:192`（FR-003 半角括号形态+遵守 owner）、`:336`（SC-001 半角标注）、`:209`（FR-019 半角形态）、`:343`（SC-008 半角标注）、`:16`/`:48`/`:191`/`:403`/`:406`（其他字面同步）；`:24`/`:266` 的 `Feature Name` 英文在前注册展示形态保持不动产（a1-F007 LOW 留 residue）。
- `plan.md:13`/`:15`（Summary 术语）、`:270`/`:271`/`:275`（F-3 expected re-pin `CANONICAL_TERM = "文件时空坐标(File Space-Time Coordinate)"` 及 wiring/init 断言）。
- `contracts/declaration-and-wiring.contract.md:20`（C-42）、`:26`（C-45）：首选术语与 glossary 原地更新目标字面改为半角。
- `tasks.md`（11 处：DoD-2/DoD-6、T005 CANONICAL_TERM、T009、T010、T015 glossary 目标、T044、T047 等）、`quickstart.md:242` grep 目标、`checklists/requirements-quality-2026-12-23.md` CHK004 字面：同步半角。（glossary 本体不在本修复阶段改动；implement T015 按半角目标原地更新。）

**修复后读数**:
- 全规格检索 `文件时空坐标（File Space-Time Coordinate）` = **0 命中**（修订文件集：requirements/plan/contracts/data-model/research/tasks/quickstart/checklist）。
- `judge_segments("文件时空坐标(File Space-Time Coordinate)")` → `[]`；`judge_segments("文件时空坐标（File Space-Time Coordinate）")` → `[('full-width-parens', ...)]`。
- 形态正则 `[^\s()（）]+\([^()\n]+\)`：半角 `match=True`；全角 `match=False`。
- 上述 10 个修改文件扫描：`total_full_width_findings=19`（均为既有非术语行），`canonical_term_hits=0`；requirements 扫描 4 findings 全为既有 `same-language-bracket`（未新增）。
- `.specify/glossary.md` 未改动：基线 `findings_count=34` / `full-width-parens=4`（历史行，不属本特性范围）。

---

## 3. a2-F001（HIGH · verify-h1 confirm）— 文本 reflog 拒绝失效

**根因**: last-`@` 切分使 `file://src/app.py@HEAD@{1}` 的 hash 变成 `{1}`，绕过 `@{...}` 检查并合法通过。

**修复（钉死规则与正反例）**: hash 合法性校验追加禁用 `{`/`}`（reflog 花括号），使文本与结构化输入对称判 `invalid-locator`（`unsupported temporal expression`）；filepath 侧 `{`/`}` 仍为零转义字面字符。

- `contracts/coordinate-grammar.contract.md:20`（C-05）：`<hash>` MUST NOT 含 `{`/`}`；文本 `file://src/app.py@HEAD@{1}` 切分得 hash `{1}` 与结构化 `{"filepath":"src/app.py","hash":"HEAD@{1}"}` 均判 `invalid-locator`（`unsupported temporal expression`）；正例 `file://a@{1}/b@<full40>` 合法。`:14`（C-02）补充文本 reflog 切分说明与左侧字面边界；`:16`（C-03）字面字符集加入 `{`/`}` 与正例。
- `data-model.md:37`（E-03）：约束加入 `{`/`}` 禁用、文本/结构化对称、filepath 字面；同步修正 `@` 不在本层禁止的表述（结构化 hash 仍按 C-05 判定）。`:173`（V-04）：reflog 拒绝加入 `{`/`}` 文本/结构化对称示例。
- `research.md:58`（R-05）：hash 词法规则加入 `{`/`}` 与正反例。
- `requirements.md:195`（FR-006）：hash 禁用 `{`/`}`，文本/结构化对称拒绝；filepath 字面 `{`/`}` 合法。`:176`（hash token 异常）加入 `HEAD@{1}` → hash `{1}` 与结构化对称说明；`:283`（A-05）、`:284`（A-06）、`:399`（Clarification Q2）同步字面集。
- `plan.md:120`（T-004 expected_sacrifice）：改写「hash 侧含 `@` 自然判 invalid-locator」的失真句为末位切分语义 + `{`/`}` 禁用对称拒绝。
- `tasks.md:174`（T006 grammar 守卫新增正反 fixture）、`:208`（T020 实现 hash token 规则列出 `{`/`}` 禁用与正反例）、`:22`（DoD-4 补充）。

**修复后读数**:
- 规则检索：`{`/`}` 禁用同时出现在 C-02/C-03/C-05、E-03/V-04、R-05、FR-006/边缘情形、T-004、T006、T020、DoD-4；正例 `file://a@{1}/b@<full40>` 与反例 `file://src/app.py@HEAD@{1}` 成对成文。
- `validate-requirements.py` 0 error / 0 warning；`validate-tasks.py` PASS。

---

## 4. a3-F001（HIGH · verify-h2 confirm）— 缺 E2 baseline 槽位任务

**根因**: tasks.md 无任何 `--full` 任务行；T011 用定向 24 模块名单且拼写 `test-evidence/baseline-failed-implement.txt`，与 efficiency-model §2 唯一拼写 `<spec-dir>/baseline-failed.txt` 与 implement 起点槽位冲突；SC-009 允许差异集未含该 spec-root 文件。

**修复**:
- `tasks.md:160` 新增 **T001**（Phase 1 最前，首个任务前）：命令 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/137-file-spacetime-coordinate/baseline-failed.txt`；写状态脊 E2 baseline 行（seq/slot/stage/selection_basis/command/rc/passed/failed/failed_names_path/evidence_ptr；`merge_source`/`merged_at=na`）与 premise-drift reading 落 `test-evidence/baseline-slot.txt`；唯一拼写 `<spec-dir>/baseline-failed.txt`（owner：efficiency-model §2）。
- 任务编号顺移：旧 T001…T060 → 新 T002…T061（61 行），保留 green 认领单调顺序。`tasks.md:161-163` T002–T004 加 `[blockedBy: T001]`，Phase 1 说明、Phase Dependencies、Parallel Example、WP-1（`T001–T012`，12 行）同步。
- `tasks.md:180` 旧 T011→新 **T012** 重写为：确认 T001 基线槽位存在且为唯一 baseline 文件名（删除 `test-evidence/baseline-failed-implement.txt` 第二拼写）、不重跑全量、记录 GATE-1 比较指针（`baseline-pointer.txt`）。
- `tasks.md:34` GATE-1 显式 `<baseline> = .specify/specs/137-file-spacetime-coordinate/baseline-failed.txt`（由 T001 捕获）。
- `requirements.md:211`（FR-021）与 `:344`（SC-009）允许差异集加入 `baseline-failed.txt` 与 `final-failed*.txt`；`:207`（FR-017）、`:341`（SC-006）、`:293`（A-15）补 baseline 槽位拼写说明；`tasks.md:287`（T055）scope-closure 归类显式含两类名单文件。
- `tasks.md:23`（DoD-5）「禁 `--full` 于本阶段」改为「implement 全量仅 T001 baseline 槽位，任务阶段文档型不运行测试」；`:417` 增加两槽位预算说明。
- `checklists/requirements-quality-2026-12-23.md:7`/`:95`：任务计数一致性更新 `60 → 61`、行数 `416 → 421`（pre-analyze `count-claim` 门要求）。

**修复后读数**:
- `validate-tasks.py`：`PASS`（0 error / 0 warning；61 行唯一、blockedBy 可解析、green 认领单调）。
- `decomposition-check --mode tasks`：`decision=proceed`，`task_count=61`，`fr_count=22`。
- `pre-analyze-check --stage tasks`：`decision=pass errors=0 advisories=10`（advisory 与修复前同类）。
- `account-clause-coverage.py`：claimed clauses 52、FR 22/22、uncovered beyond baseline 0、status ok。
- `--full` 任务行恰 1 行（T001），`baseline-failed-implement.txt` 仅出现在 T012 的「禁止」否定语境。

---

## 5. a3-F002（HIGH · verify-h2 confirm）— T057 缺 RS joint_acceptance

**根因**: closure-acceptance-check 对 `requirements.md` 的 `Form=in-scope` RS 行（RS-001/RS-002/RS-003）强制要求 `verification.md` 存在 `RS-NNN_joint_acceptance=` 键（键格式 `^(RS-\d{3})_joint_acceptance$`，缺失即阻断 `runtime-dependency-not-owned`）；原 T057 字段清单未含该键，也未列非 pass supporting SC 的五字段 ladder。

**修复**:
- `tasks.md:299`（现 **T058**，旧 T057+1）：显式要求每个 in-scope RS 行写 `RS-NNN_joint_acceptance=`（RS-001、RS-002、RS-003；键格式 `^(RS-\d{3})_joint_acceptance$`；取值 `pass|fail|partial|blocked|deferred|unknown` 并附证据指针；缺失阻断 closure），并补齐非 pass supporting SC 的五字段 ladder（`SC-NNN_blocked_at` / `SC-NNN_reduced_measurement` / `SC-NNN_reduced_measurement_run` / `SC-NNN_why_reduced_insufficient` / `SC-NNN_unblock`）；smoke 记录要求 `smoke_command` 为无前导 `VAR=` 的单行命令。
- `tasks.md:26`（DoD-8）：verification.md 收口条件加入「每个 in-scope RS 行 `RS-NNN_joint_acceptance=` 记录（RS-001…RS-003）」与非 pass supporting SC 五字段 ladder。

**修复后读数**:
- `tasks.md` 中 RS 键格式/三行 ID/五 ladder 字段均出现；取值域与 `.specify/templates/verification-log-template.md:205-210` / `:61-65` 一致；键格式与 `scripts/python/closure-acceptance-check.py:305` 及 `:1047-1052`（缺失即 `R_RUNTIME="runtime-dependency-not-owned"`）一致。
- `validate-tasks.py` PASS；`pre-analyze-check --stage tasks` pass。

---

## 6. a3-F003（HIGH · verify-h2 confirm）— close-out 顺序错误

**根因**: 原 T058（候选树 C closure）→ T059（close-out B 翻转）→ T060（Completion Gate readings）顺序中，C 时 T059/T060 仍未勾（`no_open_rows=false`，无法满足 T058 的「no open rows」确认项），B 翻转后 `claimed_status=Implemented` 且 T060 仍开放会触发 `R_CLAIMED`（`status-claims-implemented-but-blocked`），且原 T058 未定义 candidate tree C 的提交动作。

**修复（重排后的 Phase 9 任务序列，保持 ID 顺序执行）**:
- `tasks.md:299` **T058**（旧 T057）：verification.md 收口（SC 行 + RS joint acceptance 行 + ladder + smoke）。
- `tasks.md:300` **T059**（原 T060 移前）：Completion Gate final re-validation，在全任务已勾前完成（明确标记剩余 close-out 行 `[x]`），记录 GATE-1…GATE-6 读数。
- `tasks.md:301` **T060**（原 T058）：记录式硬门 candidate tree C——`with all task rows [x] and every implement product final, commit the candidate close-out tree C (git status --porcelain empty) while both carriers still read Planned`，运行 closure-acceptance-check 要求 `accept`（`claimed_status=Planned`、no open rows、final-path 全 pass、smoke 记录在场、reasons/waived 空），落 `closure-verdict.json` 与 reading identity（`CLOSURE_READING_COMMIT` / `CLOSURE_READING_TREE_STATE=candidate-close-out-tree` / `CLOSURE_READING_AT`），写 `HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA=<C>`。
- `tasks.md:302` **T061**（原 T059）：Close-out B 翻转两载体 `Planned → Implemented`（Total 130、135/136 不动）、写 close-out receipt；在 B 上复跑 checker 到独立路径（如 `closure-verdict-rerun.json` 或 stdout，不覆盖执行侧载荷；`verdict=accept`，`CLOSURE_READING_COMMIT` 保持 C=`B^`）；`git rev-parse <B>^` 确认等于 `CLOSURE_READING_COMMIT`；`test_closure_hard_gate.py` 作为既有 115 回归守卫运行并记录；U4 post-B 重写 `HARD_GATE_END_SHA` 与 record-line 提交按 stage-prompts 规则后续完成。
- 依赖链：`T057 → T058 → T059 → T060 → T061`（`[blockedBy]` 逐级）；Phase 9 Purpose、Phase Dependencies 说明、Plan-Derived Coverage 第 6/10/26/27 行（`tasks.md:52` / `:56` / `:72` / `:73`）同步（carrier 翻转 owning task 为 `T056, T061`）。

**修复后读数**:
- 在候选树 C 提交点全部任务行 `[x]`（含 T059 终态读数与其余 close-out 行），`parse_tasks` 得 open=0 → `no_open_rows=true`；`claimed_status=Planned` 不触发 `R_CLAIMED` → verdict accept 可实现。
- 在 close-out B（T061 复跑）时任务行保持全 `[x]`，`claimed_status=Implemented` 时 `R_CLAIMED` 不触发；`CLOSURE_READING_COMMIT` 保持 C=`B^` 与 `stage-prompts.md:105` 要求一致（同时修复 a3-F006 的三个子点）。
- `validate-tasks.py` PASS（blockedBy 全可解析、green C-52 认领保持单调）。
- 任务顺序检索：`T057 quickstart → T058 verification close → T059 Completion Gate readings → T060 candidate C → T061 close-out B`。

---

## 7. 顺带修复（低风险 MEDIUM，非本轮 7 条 HIGH 必需）

- **a3-F005（MEDIUM）**: `tasks.md:271`（T050）drill 1 的具名目标由 `test_canonical_form_and_segmentation` 改为 `test_anchor_syntax_invalid_locator_cases`，与 T005 对该节点的 legacy rejection 分配一致，消除变异后守卫不转红的风险。
- **a3-F006（MEDIUM）**: 已折入 T061 文本（`CLOSURE_READING_COMMIT=C=B^` 不覆盖执行侧载荷、独立复跑路径、`test_closure_hard_gate.py` 仅作 115 既有回归守卫、`git rev-parse B^` 显式确认、U4 post-B record-line 动作归属）。

---

## 8. PLAN-EDIT 声明（plan-owned minor 一致性修复）

- `PLAN-EDIT: plan.md — a1-F001（T-005/Constitution XIV/Complexity Tracking 单一事实值域口径）+ a2-F001（T-004 expected_sacrifice 末位切分与花括号禁用）+ a1-F002/a2-F002（F-3 CANONICAL_TERM 与 Summary 半角术语）；分类=minor`
- `PLAN-EDIT: contracts/coordinate-grammar.contract.md — a2-F001（C-02/C-03/C-05 禁用 { } 花括号、last-@ 正反例与 filepath 字面边界）；分类=minor`
- `PLAN-EDIT: contracts/engine-interface.contract.md — a1-F001（C-30 读取所得值域为唯一发射条件表、不硬编码第二份副本；可追溯性判定同步）；分类=minor`
- `PLAN-EDIT: contracts/declaration-and-wiring.contract.md — a1-F002/a2-F002（C-42/C-45 首选术语与 glossary 目标字面改半角括号）；分类=minor`
- `PLAN-EDIT: data-model.md — a1-F001（I-12/V-18 唯一发射词汇与结构键集失配）+ a2-F001（E-03/V-04 花括号禁用与文本/结构化对称）；分类=minor`
- `PLAN-EDIT: research.md — a1-F001（R-07 声明事实启动读取口径）+ a2-F001（R-05 hash 花括号禁用与正反例）；分类=minor`
- `PLAN-EDIT: quickstart.md — a1-F002/a2-F002（S-6/glossary 检索命令字面改半角括号）；分类=minor`

**非 plan-owned 一致性修正（允许类）**:
- `requirements.md`（FR/SC/A/边缘情形/Clarifications/STR-007）：上述 a1-F001、a1-F002/a2-F002、a2-F001、a3-F001（允许差异集 baseline/final-failed 名单）。
- `tasks.md`（任务行重排、T001 新增、编号顺移、RS 行、close-out 顺序、术语/花括号/值域口径）。
- `checklists/requirements-quality-2026-12-23.md`：任务计数修正 `60 → 61`、`416 → 421` 行（为通过 `pre-analyze-check --stage tasks` 的 `count-claim` 检查）。

---

## 9. residue（未修 findings 转 implement）

| 来源 | 已关闭 | 剩余 residue |
|------|--------|--------------|
| a1（11 条） | HIGH 2（F001、F002） | MEDIUM 3（F003、F004、F005）；LOW 6（F006–F011） |
| a2（10 条） | HIGH 2（F001、F002） | MEDIUM 6（F003–F008）；LOW 2（F009、F010；E-03 的 `@` 备注已随 a2-F001 部分改善，其余仍留 residue） |
| a3（10 条） | HIGH 3（F001、F002、F003）；顺带 MEDIUM 2（F005、F006） | MEDIUM 4（F004 依赖闭包、F007 SC-010 时点漂移、F008 调用标志、F009 最终树范围闭合复测）；LOW 1（F010） |
| **合计** | **7/7 confirmed HIGH + 2 MEDIUM** | **22 条（MEDIUM 13 / LOW 9）转 implement** |

- **a1-F003/F004/F005、a2-F003…F008、a3-F004/F007/F008/F009 等为 MEDIUM 措辞/语义边界/测试调用标志/时点漂移问题，按任务约束不扩大本次 repair 范围**；a3-F004 依赖闭包的显式边、a3-F007 SC-010 时点口径、a3-F008 `--serial`/`--workers 4` 标志、a3-F009 最终树 scope-closure 复测建议在 implement 阶段其对应任务/收口前处理。

---

## 10. 门与证据

- 确定性门全文读数：`test-evidence/repair-r1-gates.txt`（validate-requirements、validate-decision-tensions、clause_extract、validate-tasks、account-clause-coverage、decomposition-check --mode tasks、pre-analyze-check --stage tasks/plan、bilingual-expression-check 半角术语复核、sync-mirrors --check、git diff --check 均 rc=0）。
- 关键读数汇总：requirements `0 error(s), 0 warning(s)`；decision tensions `5 record(s), 0 error`；contracts `16+21+15=52` continuous（C-01…C-52）；tasks `PASS 0/0`、`61` tasks；coverage `claimed 52 / FR 22/22 / uncovered-beyond-baseline 0 / status ok`；pre-analyze `stage=tasks decision=pass errors=0 advisories=10`；半角术语 `judge_segments=[]`、`canonical_term_hits=0`；glossary 未触动 `34 findings / 4 full-width baseline`。

