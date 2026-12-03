# Analyze Report — Round 7 (analyze7) · 120-pinning-methodology · 2026-12-03T12:19Z
> Driver-side transcription from the analyze7 stage's live log (lines 522–553), provenance: log-120-pinning-methodology-analyze7.log; the stage wrote no artifact (strict read-only).

复检判定：repair6 触及 3/3 声明域（a requirements / b plan-owned contracts+data-model+tasks / c registry）且三类制品契约面均变 → 强制全量复检；复用域 = 无（hash 清单 18 文件：相对 R6 变 7 / 不变 11；18/18 复验 OK）。相同作者世系门 → 3 个 fresh-context 只读检测者（域 a/b/c 互斥；fast-fail 注入）；detection requested=3 / effective=3 / no shortfall（[12:04:36,12:13:56)Z；A 560s / B 309s / C 238s，均 exit 0）。校验 sent 3 → confirm 2 · downgrade 1 · reject 0（降级率 1/3；[12:15:11,12:17:39)Z）；双边界字段 verbatim 落 `analyze7/validators/validator-verdicts.txt`。

**Round 7 判定：GATE NOT CLEARED — 0 CRITICAL / 2 HIGH open（均经独立校验 confirm）**：E-01 = 认证面同族（certification-surface，处置条款可「已处置」）；B-01 = 实质（substantive，契约语义，按条款停线）。

**Round-6 两项 HIGH 关闭证据（fixed，位点复验）**
- E-01：断言面同批同步到位——owner-page C-06 追溯行(:32)＋守卫义务(:43)、guidance C-18 追溯行(:21)＋守卫(:29)、data-model V-07(:154)/V-12(:159)、tasks C-06/C-18 行(:104/:116)、T010(:206)/T014(:223)。
- C-01：T008(:191) 携带安装腿＋生成器腿两条逆样本（per-check）；同批 A-01/C-02/F-01/G-01 裁定关闭、C-03/F-03/G-02 修复在位（`analyze7/residue-verification.txt`）。

**Round-7 新发现 8（2H / 3M / 3L；`analyze7/findings-register.txt`）**

| ID | surface | Sev | 事实 → 处置（C/H 附分类） |
|---|---|---|---|
| E-01 | T012 绿点 → DoD-3 / SC-001 / SC-002 | HIGH confirm · **certification-surface** | T012 的 `-k "not guidance and not pattern"` 以子串匹配误排除 C-06 唯一测试 `test_anti_pattern_closed_list`（含 `pattern`）→ C-06 修复文本无绿点检验；修法 = 收窄过滤 / 重命名（单读法、局部、可逆） |
| B-01 | C-08 / C-39 / V-17 → SC-002 证据 | HIGH confirm · **substantive（契约语义）** | C-08 计量单位含「双语概念行 `Pinning（钉住）`」而守卫面仅扫三表 → 两读法并存（概念行复制是否计数、由谁扫），须裁定 |
| E-02 | SC-004 Source / plan:157 / research:87 | LOW（validated downgraded H→L） | 「无守卫腿」主张被 C-33 `::test_framework_map_rows` → T029 排期证伪；残留 = Source/摘要未点名该腿 |
| C-01 | Shared Strings → 下游追溯 | MEDIUM | STR-003 Consumed-by(:224) 漏 FR-020（:170 实引）— repair6 C-03 同类下一行 |
| C-02 | C-38 per-check 断言面 | MEDIUM | T007 十项检查仅 3 项声明逆样本腿（T006/T008 有 per-check 短语；C-38 权威义务仍在） |
| F-01 | 注册面 → 后续审计 | MEDIUM | repair6 记录把 F-01 误归「resolved by adjudication」，实为按编辑修复（T010/T014） |
| F-02 | none | LOW | 测量前提 grep 推导不可复现（fresh-init「2 函数」来自 C-34 措辞） |
| G-01 | none | LOW | features.md 行内 repair2 dated 记录保留同类 `scripts//skills//src` 字面（dated 记录不改写） |

**Residue disposition（全部）**：R6 十项 10/10 关闭（6 fixed / 3 resolved-by-adjudication / 1 rejected 维持）；R1 deferred 4（B-20/B-21/B-22/B-24）维持 deferred（承 R1 理由）。R7 新增 8 项如上（2 H open / 3 M open / 3 L open）。
覆盖/联动：FR 21/21 · SC 8/8 · 44/44 条款各恰认领一次；FR 任务宽 min=2；SC 映射宽 min=1（SC-003→T016/T019/T029 语义核实通过）；抽样 11 行语义核实通过；Feature 120 `Planned` 合法，index/detail 阶段记录至 repair6（F-01 措辞不准确在案）；glossary 恰一行 `auto`/`proposed`；CHK 40/40 处置（unchecked 40；[Gap] 11 = raised 7 + covered-by 4；checklists 哈希未变，复用具名）；宪法 24/24 原则 Pass（IV Partial justified），无 MUST 冲突。
确定性门（只读全跑）：validate-requirements ok 0/0 · validate-tasks exit 0（0 error / 3 预裁定 WARN 恰三条）· decision-tensions ok 0/0（2 records）· coverage ok（FR 21/21 · claimed 44 · uncovered-beyond-baseline 0；baseline 785）· pre-analyze --stage tasks pass（errors 0 / advisories 105）。
Test budget：E3 行 `not-run-docs-only`（stage_base=e33772090；空可执行选择；transcript `analyze7/targeted-set.txt`）→ `test-evidence/analyze7-stage-status.jsonl`；无 pytest、未耗 `--full`。
只读证明：阶段前后 `git status --porcelain` 一致（仅既有脏 `.specify/trigger/index.json` + sanctioned 记账：E3 行、determination/exec-quant/feedback 记录、analyze6 记录 settle）；18/18 哈希复验 OK；无制品修改、无提交、无 push；**PLAN-EDIT: none**。
记账：determination 20261203T121921Z（run-id `r20261202T111000Z-120a-analyze7`；token not_evaluated/source_unavailable；elapsed 1,138,748 ms **regressed** vs analyze6 1,004,000 ms，如实记录；settled analyze6 = accepted，engine side effect disclosed）+ exec-quant 20261203T121924Z + feedback 20261203T121927Z（threshold 712/10 should_prompt=true，非阻断、不自动外发）。

ANOMALY: C-08 计量单位两读法并存——「双语概念行 `Pinning（钉住）`」计入计量单位但同句仅表内键单元计数、守卫面不扫概念行；概念行复制是否计数未记录裁定（B-01，decision 型，实质，停线）。
ANOMALY: T019 的 `-k "pattern"` 会顺带选中 C-06 测试但无 C-06 归属（选择器分区冲撞；校验者边界注记，随 E-01）。
ANOMALY: CHK025/U-01 只修了 exact-match/ASCII 豁免一半；「全角概念行表外是否计数且被扫描」一半从未裁定（校验者注记，随 B-01）。

