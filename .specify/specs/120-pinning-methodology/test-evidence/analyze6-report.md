# Analyze Report — Round 6 (analyze6) · 120-pinning-methodology · 2026-12-03T11:43Z
> Driver-side transcription from the analyze6 stage's live log (lines 419–457), provenance: log-120-pinning-methodology-analyze6.log; the stage wrote no artifact (strict read-only).

复检判定：repair5 触及 requirements+research（域 a）、全部 plan-owned 8 文件（域 b）、注册表（域 c）——3/3 声明域、三制品类契约面均变 → **强制全量复检；复用域 = 无**（hash 清单 `analyze6/artifact-hashes.txt`：18 文件，相对 Round 5 变 11 / 不变 7；复验 18/18 OK）。
检测：same-author 世系门 → 3 个 fresh-context 外部只读检测者（域 a/b/c 互斥；fast-fail 注入＋显式异常行）。并发三元组：detection requested=3 / effective=3 / effective_reason=no shortfall（[11:29:05,11:37:27)Z；A 432s / B 502s / C 351s，均 exit 0）。
校验：sent 2（E-01 / C-01）· confirm 2 · downgrade 0 · reject 0（降级率 0/2）；requested=2 / effective=2 / no shortfall（[11:39:05,11:41:25)Z）；双边界字段 verbatim 落 `analyze6/validator-verdicts.txt`。

**Round-5 两项 HIGH 关闭证据（fixed）**
- B-01（用户裁定定义 (i)）：`requirements.md:157` FR-007(5) 单点定义「散文钉 = 以散文为唯一钉（无具体契约句、无 owner 指针；契约行与指针是 FR-004 合法钉形态）」；EC3:139 / FR-012:162 / US2-AS2:79 / C-06 / C-18a / data-model E-6 / quickstart S-5 均为指针或修复形态（严格「只作指针」读法另行上送 ANOMALY-1）。
- B-02：`guidance-patterns.contract.md:12` C-19 补主语——机械扫描为验收证据、human sampling is advisory only；旧句 "sampling only as advisory" 计数 = 0。
- 同轮 C-01/F-01/F-02/G-01/E-01/G-02 机械项亦在案（`analyze6/residue-verification.txt`）。

**Round-6 新发现 10（2H/4M/4L；register `analyze6/findings-register.txt`）**

| ID | Category | surface | Sev | 事实 → 处置 |
|---|---|---|---|---|
| E-01 | E coverage | T012/T016 绿点 → SC-001/SC-003（final） | **HIGH confirm** | repair5 给 C-06/C-18 加的规范内容未进入计划断言面（contract 追溯行 / 守卫义务 / data-model V-07/V-12 / tasks C-06/C-18 行仍为修复前口径）→ 可在不检验修复文本时转绿；**open — 修复方向：同步断言面** |
| C-01 | C underspecification | T029 C-34/C-38 绿点 → SC-004(e) | **HIGH confirm** | T008 两支测试函数仅一条逆样本腿（安装腿）；生成器腿无红腿声明，违反 C-38/DoD-3（C-38 正文按 per-check 判读，校验者确认）；**open — 修复方向：补生成器腿逆样本或裁定粒度** |
| A-01 | A duplication | 指导页分支 (a) | MEDIUM | EC3 指针带定义复述（缺「既…也无」与 FR-004 限定）；deferred — 待 ANOMALY-1 裁定 |
| C-02 | C underspecification | SC-004 final 证据 | MEDIUM | A-08:46 / clarify:244 称 SC-004 承载「两处技能面」断言，SC-004 (a)–(e) 未字面承载（SC-007 覆盖指针解析）；deferred — 待 ANOMALY-2 裁定 |
| F-01 | F inconsistency | C-18/C-06 实施指令 | MEDIUM | tasks T014/T010 仍为裁定前措辞（无 FR-007(5) 指针 / 无 AP-05 修复方向）；deferred（合同条款权威，随修复批对齐） |
| G-01 | G registry accuracy | Round-6 门 / 修复账本 | MEDIUM | repair5 记录称 7 位点「pointer-only」，其中 5 位点携带定义复述；deferred — 待 ANOMALY-1 裁定 |
| C-03 | C cross-ref | STR-001 消费行 | LOW | Consumed-by 漏 FR-009；deferred（minor repair） |
| F-02 | F inconsistency | 钉形态闭集 | LOW | 「摘要指针 / 契约行」vs「摘要指针·契约行」vs `contract-line`；**rejected**（C-14 已合名为 4 形态单成员并留有 repair1 记录） |
| F-03 | F inconsistency | V-13 行 | LOW | 缩写掉 non-applicability（C-20 权威）；deferred（minor repair） |
| G-02 | G registry metadata | index 行 | LOW | `features.md:125` 字面 `tests//test-evidence//notes/` 双斜杠；deferred（minor repair） |

**Residue disposition（全部）**：R5 八项 8/8 fixed（位点复验在案）；R6 新增 10 项如上（2 open / 6 deferred / 1 rejected / 1 deferred-decision）；Round-1 deferred 4（B-20/B-21/B-22/B-24）维持 deferred（理由承 round-1）；deferred 总账 = 11（含 2 项待裁定）。
覆盖/联动：FR 21/21 · SC 8/8 · 44/44 条款各恰认领一次（第 45 个格式占位不计）；单行 FR/SC = 0/0（min 3/2）；覆盖映射抽样 9 行 / 7 需求语义核实通过；反向图 35/35（仅 T004 登记 process-support）；Feature 120 `Planned` 合法，index/detail 阶段记录至 repair5 在案（header/行 Last Updated 2026-12-03）；glossary 恰一行 `auto`/`proposed`。
宪法对齐：24/24 原则逐行 Pass，IV 为 Partial (justified)（模板型特性条款）；无 MUST 冲突；无 CRITICAL。
确定性门（只读全跑）：validate-requirements ok 0/0（256 行）· validate-tasks exit 0（0 error / 3 预裁定 green-cross-phase WARN，恰三条）· decision-tensions ok 0/0（2 records）· coverage ok（FR 21/21 · claimed 44 · uncovered-beyond-baseline 0；baseline 785）· pre-analyze --stage tasks pass（errors 0 / advisories 101）。
CHK 问责：40/40 处置——unchecked 40；[Gap] 11 = raised-as-finding 7（CHK006→I-01 / CHK007→U-04 / CHK013→I-10 / CHK021→U-07 / CHK022→I-07 / CHK034→I-02 / CHK023→H-02）+ covered-by 4（CHK020 / CHK032 / CHK037 / CHK038）；`unchecked + unraised + undispositioned = 0`。
Systemic observation：本轮实质发现聚在同一族——repair5 的规范文本落进条款正文，但**认证这些条款的断言面/追溯面/注册面未同批更新**（E-01、F-01、G-01）；按簇记录，不抬高任何单行严重级。
Metrics：Total Reqs 21 · Tasks 35 · Coverage 100% · Linkage 100% · Ambiguity 1 · Duplication 1 · Inconsistency 3 · Critical 0；findings 2H/4M/4L。
Test budget：E3 行 `not-run-docs-only`（stage_base=4522cce7b；空可执行选择；transcript `analyze6/targeted-set.txt`）落 `test-evidence/analyze6-stage-status.jsonl`；无 pytest、未耗 `--full`。
只读证明：阶段前后 `git status --porcelain` 一致（仅既有脏 `.specify/trigger/index.json` + sanctioned E3 行）；18 文件 hash 复验全 OK；无制品修改、无提交、无 push；**PLAN-EDIT: none**。
记账：run-determination 20261203T114226Z（unit `/speckit.analyze`，run-id `r20261202T111000Z-120a-analyze6`；token not_evaluated/source_unavailable；elapsed 1,004,000 ms improved（baseline analyze5 1,302,812 ms）；artifact not_evaluated/no_baseline；satisfaction pending_next_turn；settled previous analyze5 = accepted）+ exec-quant 20261203T114231Z（`20261203T114231317498Z-4bcf6c75.json`）+ feedback 20261203T114233Z（threshold 710/10 should_prompt=true）。非阻断反馈提示：可用 `/speckit.feedback` 整批判定、跳过本次或提高阈值；静默视为跳过，不自动外发。
token-efficiency：token 轴 not_evaluated（source_unavailable），无可量化回归，不臆造计数。

ANOMALY: 「指针+定义复述」是否违反 FR-007(5)「其他位点只作指针」——trim glosses（EC3 / C-06 / C-18a / data-model AP-05 / quickstart S-5）vs 接受短定义复述并改写 repair5「pointer-only」记录；两读法并存，未记录裁定（A-01 / G-01）。
ANOMALY: SC-004 是否须字面承载「两处技能面」入口指针断言（A-08:46 / clarify:244 称其承载，SC-004 (a)–(e) 未字面承载、SC-007 覆盖指针解析）——修 SC-004 vs 改述 A-08/:244，未记录裁定（C-02）。

