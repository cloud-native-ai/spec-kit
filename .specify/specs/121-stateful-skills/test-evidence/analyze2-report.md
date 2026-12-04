# Analyze Report — 121-stateful-skills · Round 2 · 2026-12-04
> Driver-side transcription from the analyze2 stage's live log (lines 590–617), provenance: log-121-stateful-skills-analyze2.log; the stage wrote no artifact (strict read-only).

**判定：1 CRITICAL / 3 HIGH（4/4 经独立校验 confirm）— 分析门未清（目标 0C/0H 未达）；另 9 MEDIUM / 8 新 LOW / F-17→F-23 re-raised / 7 条 round-1 LOW deferred / F-16 carried / F-01 rejected（不变）。**

- 复检形态：**full re-run（强制）**——repair1 触达全部 3 个声明域（a spec↔plan↔research；b plan↔contracts↔data-model↔tasks；c linkage+registry+constitution）；reused domains: none；分析集哈希与机器前提 `analyze2/artifact-hashes.txt` / `premises.txt`（HEAD 8dfb5703f，stage_base 4ad0974c3）。
- C/H 逐条（校验判定 · 分类）：
  - **D-01 CRITICAL · substantive · confirm**：plan 把 standalone 运行期块声明为「机器校验副本」（C-002(b)/C-045），位于 SSOT 指南三类合法重复之外且无再生成命令；`plan.md:48` 仍记 XIV ✅ Pass。plan-audit A-F4 早已以 accepted-high 记录同一事实，未转为偏差记录或生成器。
  - **D-02 HIGH · substantive · confirm**：通知字面量所有权分裂——FR-001(f) 称 owner 页拥有字面量，C-040 又称 requirements STR 表为「值权威」、owner 页仅为「规则载体」（必须携带一次）；两处皆 authored、无生成器；plan-audit A-F2 记录同一冲突。
  - **F-18 HIGH · certification-surface · confirm**：SC-005/T002/T031 冻结的 `scan-confirmation-gates.py --root . --summary` 只输出聚合计数（`--summary` 声明但从未被读取；逐条 finding 仅在 `--json`），声明的比较单元「每个扫描器的逐条 finding 输出行」对该扫描器为空集 → 零新增腿真空绿；命令根路径亦不一致（`scripts/` vs `.specify/scripts/`）。修复方向：命令形态与比较单元同批对齐（如 `--json` 逐 gate 行）并统一命令根。
  - **E-04 HIGH · certification-surface · confirm**：repair1 把 Step 3（写 `## State Declaration` + standalone 块）加入 C-026/FR-009(1)/T015，但 T006 守卫断言清单与 CS-1/E-6/plan:108 仍只列 Step 2/6/8 → 删除 Step 3 句子时 C-026 与 C-060 均保持绿。
- 降级：C-02 HIGH→MEDIUM（downgrade，采纳其证据边界：容器审计基线标签不实、after-tree 未钉 ref、分类谓词 owner 分裂；有界/已披露/下游缓解）。校验波：requested=5 / effective=5 / effective_reason=—（07:16:24–07:21:19Z 全重叠）；confirm 4 / downgrade 1 / reject 0（降级率 1/5）；每行均带 evidence_supported / evidence_not_supported。
- 新 MEDIUM（8）：C-02（如上）· E-05（SC-003「两载体」框架漏掉 C-053 第三载体；quickstart S-9 与 T026 冲突）· F-19（C-084「与源逐字节一致」与 init 的 rewrite_paths 投影矛盾）· F-20（Requirement Coverage Map 非任务标签的忠实反向投影：T031 挂 FR-001 无据、FR-009/SC-005 行漏项；无覆盖后果）· F-21（C-047 第四格/manage-anchor 与 C-066 只读义务被条款表承诺，但无任务行断言）· A-04（plan.md:13 复述 FR-012 九成员封闭集）· A-05（FR-006 六项否定清单在 Out of Scope 与 C-010 逐字复制；A-03 修复只覆盖 FR-012 集）· F-22（013 详情 L123 复述「默认无状态」，F-09 同类邻面）。
- 新 LOW（8）：E-06（fresh-init 清单腿缺 improve 清单）· B-01（SC-004(e) gate-owner 例外不可判）· A-06（plan XI 证据措辞过宽）· F-24（EP-003/B-1「六镜像对逐字节一致」漏六个 projected script mirror）· F-25（quickstart S-8/S-4 漏已修复腿）· F-26（F-07 部分：owner-page/attribute 头部仍漏 FR-009）· F-27（T027/T028 可先于 T026）· F-28（merge-skills 义务未点名指针目标，SC-002 三面指针无对应字面量）。
- Rerun delta：**Resolved**——E-01 / F-02 / F-03 / G-01 修复；F-05 命名项修复、残余升级为 F-18；A-03/C-01/E-02/E-03/F-04/F-06/F-07/F-08/F-09/F-15 修复（6 项残留投影见 A-05/E-04/E-06/F-20/F-26/F-22）。**Carried**——F-16。**Deferred**——A-01/A-02/F-10…F-14。**Rejected**——F-01（不变，附录边界保留）。
- F-16 最终读法（单一裁定方向）：读法 (i) 成立——SC-002 正向腿在分发表面真空（双树 122 个 `SKILL.md` 全缺省），唯一合规夹具在 C-022 扫描单元之外；US2 Independent Test 已记录意图（「用有/无状态夹具验证声明形状的成对成立」）→ 修复方向 = 在 SC-002 及其 Source、T006/T020 点名夹具对作为正向载体；MEDIUM、minor、不扩 scope；不维持 decision 上送。
- 特别复核——consumer-surfaces 未声明触碰：**误归因**。引用组行属于 tasks 阶段提交 `e42da4fcf`（tasks 阶段审计 undeclared=false，声明 5/5）；`git diff e42da4fcf 4ad0974c3 -- consumer-surfaces.contract.md` 为空，repair1 未触碰该文件。审计范围（plan_commit..repair1-head）包含 e42 造成误判；该追加是 metadata-only 可接受纠正，不构成 plan 约束违规。上节 spine 归因应以此更正（不改写历史）。
- SC-003/SC-005 可判定性：SC-003 两命名载体可判定（a1–a4/b），但第三载体（C-053 模板 Feedback 指针）未纳入 → E-05；SC-005 命名齐备但扫描器 #1 腿不可判 → F-18，容器审计 → C-02。
- Checklist 问责：**40/40 已处置**（raised 5：CHK004→D-02、CHK014→A-05、CHK034→F-16、CHK037→F-23、CHK039→B-01；covered-by 34；deferred 1：CHK007「同批」边界；未处置 0）；`checklists/requirements.md` 未勾选 0。
- 覆盖/链接：FR 13/13 · SC 7/7 · 57/57 条款各恰认领一次（机械 diff 无差）· 35 任务全映射（4 条 process-support）· 单行 FR/SC = 0/0（最小 2 行）· Feature 013 `Implemented`（索引 L22；详情 L121/L134；checklist 记录在场）· 词汇表 L213 auto/proposed 指针化 · 索引 112/112 行 · 宪法 v1.21.0、24 原则逐名一致（23 Pass / 1 Partial-IV 正当）。
- 确定性门（全绿，读数 `analyze2/gate-*.txt`）：validate-requirements ok 0/0（242 行/20 定义行/3 STR）· validate-tasks PASS 0/0 · validate-decision-tensions ok 0/0（1 记录）· account-clause-coverage ok（FR 13/13；claimed 57；基线 785 名 delta 0；clause-unparsable 111 语料基线伴生）· pre-analyze `--stage tasks`/`--stage requirements` pass errors=0 advisories=72（全部计划内路径）。
- 并发读数：检测 requested=3 / effective=3 / effective_reason=—（06:59:27–07:08:51Z 全重叠）· 校验 requested=5 / effective=5 / effective_reason=—（07:16:24–07:21:19Z 全重叠）。
- 只读证明：121 分析集 13 文件 sha256 波前后逐文件一致；制品零改动；波中仓库级 git status 变化来自外部并发线（122 requirements.md 于 07:11Z 新建、088 tasks.md 修改）——非波内进程，波结论按分析集作用域成立（严格读法下仓库级证明失效，已披露）；sanctioned 记账 = E3 行（`analyze2-stage-status.jsonl`，`not-run-docs-only`，stage_base=4ad0974c3）+ 状态脊 + wrap-up 引擎记录；**PLAN-EDIT: none**；未提交、未 push。
- 账目：run-determination `20261204T072224Z-run-determination-speckit-analyze-r20261204t042000z-121a-ana`（complexity complex；token not_evaluated；elapsed 1,695,000 ms regressed；artifact/satisfaction not_evaluated；change_point clean=false findings=4）+ exec-quant `20261204T072227200789Z-1c155124.json` + feedback `20261204T072239Z-speckit-analyze.md`（阈值 739/10 → should_prompt=true，非阻塞、绝不自动上送）。docs-sync 评估：无 docs/ 影响；本命令只读、无制品可提交 → close-out 跳过提交。
- 下一步：主代理裁决 repair2（必修 D-01 / D-02 / F-18 / E-04；单读法 MEDIUM/LOW 可机械修复），随后 rebaseline + analyze round 3；D-01 的补救属宪法层（真生成器或显式修订/偏差记录），可能需用户裁定；implement 仅在 0C/0H 后。
- ANOMALY: 外部并发线在波中写入 `.specify/specs/122-user-authentication-system/requirements.md`（07:11Z）并修改 `.specify/specs/088-speckit-visualization/tasks.md`；121 分析集逐文件哈希不变，波内进程未写入。
- ANOMALY: F-16 简报前提称合规夹具「位于 tests/fixtures/stateful-skills/」；HEAD 上该目录尚不存在（T004 为计划任务），正向样本为计划而非既存。
- ANOMALY: plan-audit A-F2/A-F4（`test-evidence/plan-audit.md:21-22`）已把自己记录为 accepted-high 的 XIV 冲突，而 `plan.md:48` 仍报 XIV ✅ Pass——「已知并接受」未进入 Constitution Check 或 Complexity Tracking。
- ANOMALY: 检测者 B 的 `account-clause-coverage.py | head` 触发 BrokenPipeError；无头重跑 status ok、无写入（只读证明不受影响）。
- 未发现制品级异常；上述环境/进程级异常已就地核实并明示。

