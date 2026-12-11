# analyze-r4-a3 — 增量复检发现（124-docs-pattern-discipline · 第 4 轮 · a3 读域）

- **Line / Run / Stage / Package / Attempt**: `124-docs-pattern-discipline` / `r20261211T040000Z-124a` / `analyze` / `analyze-r4-a3` / `stage_attempt 4`
- **Date**: 2026-12-11 · **Mode**: bounded read-only detection worker（fresh context；未派发子代理、未提交、未 push、未写状态脊；唯一写面 = 本文件）
- **口径 owner**: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`；四态词表（同 r3）= **resolved / partially-resolved / unresolved / invalidated-by-change**
- **读域（全量重读）**: `.specify/specs/124-docs-pattern-discipline/contracts/`（5 文件 / 23 主 + 8 子 = 31 条款）、`tasks.md`（34 任务行）、`research.md`
- **基线**: 第 3 轮 `r3-a3-findings.md`；修复提交 `2728505ec`（"analyze 回环3 — 镜像半边对齐（FR-017/SC-008 ⑧）+ T006 措辞"）；修复记录 `test-evidence/repair-r3-gates.txt`
- **域外只读前提核验（不作 a1/a2 域新判定）**: `requirements.md`（FR-013 :243 / FR-015 :245 / FR-017 :250 / FR-022 :258 / 度量口径 :337–:346 / SC-008 :354 / SC-008 Source :367）；`plan.md`（EAS `### Expected Artifact Set` :167 起、Constraints :31）；`.specify/skills/sdd-loop-driver/references/efficiency-model.md:91,:96,:98`；`.specify/skills/internal/implement-feature/SKILL.md:205`；`tests/contract/test_closure_hard_gate.py:87–:103`；同型先例 `116-red-run-evidence/tasks.md:22,:235` 与 `116/plan.md:131`；`122/123` 槽位文件入库提交 `1dfb4bcc8` / `4a41b770f`；`123-commission-fidelity/verification.md:37,:101`
- **复用声明**: `contracts/` 五文件与 `research.md` 自第 3 轮起 hash 未变（修复未触碰，本包仍全量重读）；**a2 域**（plan / data-model / quickstart / feature-ref）未被 `2728505ec` 触碰 → 沿用 `r3-a2` 结论（本域 C/H 3 fixed、M/L 10 fixed），其中 `r3-a2-F001`（MEDIUM，cross-domain）的修复落点在本域 `tasks.md`，已由本包核验；**a1 域** requirements 被本轮修复触碰 → **不可复用**，其复检归 a1 包；checklists / registry 未触碰。

## 0. 头部统计

| 项 | 读数 |
|----|------|
| 第 3 轮本域 C/H（含 partially-resolved） | 2：`r2-a3-F001`（r2 HIGH；r3 = partially-resolved）+ `r3-a3-F001`（r3 HIGH） |
| 四态计数 | **resolved 2** · partially-resolved 0 · unresolved 0 · invalidated-by-change 0 |
| 本域具名延后项 | `research.md` M-04 正文（r2-a3-F003 / §G1 具名）——**状态不变 = partially-resolved（deferred）** |
| 第 3 轮本域 M/L 修复复核 | `r3-a3-F002` LOW → resolved；`r3-a2-F001` MEDIUM（cross-domain）修复落点 T001/T030 已核验（四态归 a2 包） |
| 本轮新增 | **HIGH 1**（r4-a3-F001）· MEDIUM 0 · LOW 0 |
| Verdict | 第 3 轮镜像半边已闭合（FR-017 / SC-008 ⑧ 与 C-17 同文；T006 同步），第 3 轮 C/H 全部 resolved。但修复后的执行链仍在 spec 根强制写出槽位名单文件，而 C-20 / T029 的证据落点类不含它 → 新 HIGH。**不得读作 ready-to-implement**，须先裁定/修复 r4-a3-F001。 |

## 1. 增量复检协议字段

**Touched-loci（`2728505ec` 在本域触及）**: `tasks.md` T001 :81、T006 :104、T030 :192。**未触达**: `contracts/` 五文件、`research.md`（hash 不变）。域外同提交触及: `requirements.md` FR-017 :250、SC-008 ⑧ :344。

**本轮文件指纹（sha256）**:

| file | sha256 | vs 第 3 轮 |
|------|--------|-----------|
| `contracts/guard-module.contract.md` | `2fe4e18362cae26ae1656820a0feb5210da8c9d123f10efb581e4605e70d85cc` | unchanged |
| `contracts/input-and-verbatim.contract.md` | `3310de611e30a1333a6f7b22d0b16f0203facc89fe26a49f127fd23aa89464ec` | unchanged |
| `contracts/navigation-index.contract.md` | `dc89415fb968614297a81fc51e4e43f483aabf5c90d16b227743409a377eafec` | unchanged |
| `contracts/pattern-discipline.contract.md` | `a3a4f9f0874d789162e65106c0a4f17dc6f1529516274bc35923eee45f5aef50` | unchanged |
| `contracts/wiring-and-scope.contract.md` | `ae083f8819920afe84b44eed2decd0e60155b85bbc32360a4bb4d26cc1197111` | unchanged |
| `tasks.md` | `412cfb070fa3092f635d6fff4120a4e2bda7986b75c8cda8aea4ad1b0115fa27` | changed |
| `research.md` | `5b9e28093290f4258e350a244ec21ece08299877bad1e85b67dfd6d78912cd6c` | unchanged |

## 2. 第 3 轮 C/H 四态判定（附证据）

### r2-a3-F001（r2 HIGH；r3 = partially-resolved）→ **resolved**

- **round-3 未闭合面** = requirements 镜像半边：FR-017 无「必需指称」除外、SC-008 ⑧ 无结构空行允让。
- **现状（镜像六短语逐项复算）**: `grep -c` 对「以列表/枚举/表格成组（≥2 成员）重述他 owner 的枚举」「代表复列」「规则句自身的必需指称不计入命中」「不是对他 owner 枚举的重述」「判据 = 新增节对基线枚举成员名的命中」在 `requirements.md` 与 `wiring-and-scope.contract.md`（C-17 :10）各恰 1 次；「由 Markdown 分节所需的空行视为该增量的一部分，不另计新增行」在 requirements 2 次（FR-017 :250 + SC-008 ⑧ :344）、C-17 1 次。`grep -c '必需指称' requirements.md` → **1**（修前 0）。
- **两读法同判**: C-17 :10（契约）与 FR-017 :250（requirements）现给出同一「命中」操作判定；T012 :132（源集 = 根入口 `README.md` 与全部 `index.md`）与 T016 :158（根入口 `README.md` 分层导航 + 各区域 `index.md`）的必需指称逐字落入除外；实现侧 (α)(β) 分节空行在 FR-017 / SC-008 ⑧ / C-17 三处同文允许。
- **新句内部引用正确性**: FR-017 引「FR-013 的源集定义」= `requirements.md:243` 正文（索引节点 = 根入口 `README.md` ∪ 全部 `index.md`；源集 = 索引节点集）；引「FR-015 的裁决句」= `:245` 正文（根入口 `README.md` 分层导航 + 各区域 `index.md`）——两处均在 requirements 内且语义吻合。
- **判定**: resolved。

### r3-a3-F001（r3 HIGH）→ **resolved**

- 同一修复；r3-a3-F001 的 remedy 两形态中取「同文镜像」：FR-017 补 (a)(b) 作用域 + 必需指称除外 + 空行允让；SC-008 ⑧ 同步空行允让；C-17 本体未改（hash 不变，镜像目标）。
- **判定**: resolved。

## 3. 第 3 轮本域 M/L 与跨域修复复核（非 C/H，不计入四态主表）

| id | 严重级 | 状态 | 证据 |
|----|--------|------|------|
| r3-a3-F002 | LOW | **resolved** | T006 :104 验证句已为「`git diff` 仅含新增两行声明（(α)(β) 插入点处的分节空行按 C-17 不计入，analyze 回环 3 修复）」——与 C-17 / FR-017 允让同源，自检不再误红 |
| r3-a2-F001 | MEDIUM（cross-domain；a2 包立） | **fixed 落点已核验**（四态归 a2 包） | T001 :81 增「implement 入口已按该 SKILL 冻结的失败名基线 MUST 以名称级清单转录到本文件 `## Failure-name baseline (transcript)` 段」（转录件 = 带日期记录、非第二拼写）；T030 :192 比较面改引该转录件；框架槽位时点 = implement 起点（首个任务前，`efficiency-model.md:91`）先于 T001，转录可行；DoD-4 :21 / FR-023 的「记录于 `test-evidence/`」位置缺口闭合 |
| research M-04 正文 | r2-a3-F003 / §G1 | **partially-resolved（deferred，具名，状态不变）** | `research.md` hash 未变；:34–:39 直达口径仍记 Phase 0 历史记录；T002 :82 与 Coverage #2 :42 保留「不得混用」注记 |

## 4. 本轮新增发现

### r4-a3-F001 · HIGH · inconsistency（E/F，containment）· cross-domain: yes — C-20 / T029 的证据落点类不含框架强制写出的槽位名单文件；变更集判定会把 `<spec-dir>/baseline-failed.txt` 归为「违规」

- **artifact（本域锚点）**: `contracts/wiring-and-scope.contract.md:13`（C-20 证据落点类定义）· `tasks.md:191`（T029 逐路径归类枚举）· `tasks.md:68`（#28 证据落点族类行）；域外: `requirements.md:258`（FR-022 同文）、`requirements.md:340`（变更集定义 = `BASELINE..HEAD` ∪ 未跟踪）、`plan.md:31`（二层包含）、`efficiency-model.md:91,:96`（槽位路径唯一 owner）、`implement-feature/SKILL.md:205`（同路径）
- **statement**: 框架 owner 把失败名单槽位文件的唯一拼写钉为 `<spec-dir>/baseline-failed.txt`（implement 起点、首个任务前写入；closure 为 `final-failed*.txt`）。本轮修复（T001 转录）保留该框架落点，故该文件必然出现在变更集（`requirements.md:340` 的两源并集；122/123 先例中该文件在 setup 提交即入库：`1dfb4bcc8` / `4a41b770f`）。但 C-20 的**证据落点类**只列 `test-evidence/` 与 `notes/` 子树 + spec 根 `coverage-baseline.txt`，T029 的逐路径归类枚举同文；plan EAS 27 成员不含它（`grep -c 'baseline-failed' plan.md` → 0）。于是同一文件按 T029 的可执行枚举 = 「违规」，按 C-20「族类，不逐件枚举」的属名读法则可归「证据落点」——两读法相反判定；若按枚举执行，T029 的 C-20 合取①对合规运行亦判失败。
- **evidence（可复算）**: C-20 :13 原文；T029 :191 原文；#28 :68 原文；`efficiency-model.md:91`（baseline 槽位）/`:96`（唯一拼写）；`SKILL.md:205`（同路径）；`git check-ignore .specify/specs/124-docs-pattern-discipline/baseline-failed.txt` → 不被忽略（rc 1）；同型先例 116 T023（`tasks.md:22,:235`）把 `baseline-failed.txt` 显式纳入允许集合；124 SC-008 允许集 ① 覆盖 spec 子树（合取③可过），缺口仅在 C-20 合取①的落点类。
- **propagation_surface**: T029 § Scope readings → `verification.md` → DoD-4 复检与 SC-008 evidence。**非 none**，不适用 MEDIUM 封顶。
- **裁定边界（offer，不自动应用）**: 若编排者 / 框架 owner 追认槽位名单文件属证据落点族类（或按 stage-accounting 裁定豁免），本项可关闭；追认前按 HIGH 计。remedy（推荐 A）: 在 C-20 + FR-022 + plan:31 + #28 + T029 的落点类后追加族类行「本 spec 根的驱动槽位名单文件（`baseline-failed*.txt` / `final-failed*.txt`；拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs，按指针，不重述）」。不推荐 B（把槽位文件排除出变更集——与 122/123 的入库实践相抵）。
- **cross-domain**: **yes**（requirements FR-022 / plan Constraints / 框架 efficiency-model；修复侧锚点在本域 C-20 / T029）。

## 5. 确定性门读数（本轮只读复跑）

- `validate-tasks.py .specify/specs/124-docs-pattern-discipline/tasks.md` → `PASS … — 0 error(s), 0 warning(s)`，exit 0。
- `validate-requirements.py …/requirements.md` → `status: ok`；0 error(s), 0 warning(s)；scanned 398 lines / 33 definition rows（与修复记录一致）。
- 结构计数: 任务行 **34**（T001–T034）；`[green:]` **32**（`sort | uniq -c` 无计数 ≠ 1 的重复）；条款 **31**（23 主 + 8 子，编号未变：pattern 9 + nav 5 + wiring 5 + guard 2 + input 2 = 23；C-05.1–3 + C-22.1–5 = 8）。
- 占位符扫描（contracts/ tasks.md research.md）: 唯一命中 = C-21 的禁止性用语「另建 TODO/parked-idea 工件」，非未决占位符。
- 变更集现状读数（`requirements.md:340` 口径）: `git diff --name-only 4b7de3a5b..HEAD` = 67 路径；未跟踪 = 1（兄弟包 `r4-a1-findings.md`，在 ① 内）；允许集外 = **20**，全部为 `.specify/{exec-quant(5),feedback(5),retention(5),session(5)}` 框架阶段记账记录（见 §6）。
- 前提读数: FR-017 :250 含全部除外与空行允让；SC-008 ⑧ :344 含空行允让；`必需指称` 1 命中；T006 :104 已同步；T001 :81 转录句在场；research M-04 :34–:39 未变。

## 6. Cross-domain notes（不作本包判定）

- **框架阶段记账记录（非本包 finding）**: 变更集已含 20 个 `.specify/{exec-quant,feedback,retention,session}` 文件，均不在 ①–⑩；该条件为框架范围已知项——同型先例 123 T027（`verification.md:37,:101`）按「框架阶段记账」逐文件归类并记 SC partial，待 owner 口径修订或按 `DECLARED_ACCOUNTING_ROOTS`（`tests/contract/test_closure_hard_gate.py:87–:103`）裁定豁免；124 SC-008 为 supporting 路径（`:354`），T033 允许 supporting 按实测读数——本包不另立，供编排者合并口径裁决。
- a2 域（plan / data-model / quickstart / feature-ref）未被 `2728505ec` 触碰 → 沿用 `r3-a2` 结论；`r3-a2-F001` 的修复落点已在本域核验（§3）。
- a1 域 requirements 被本轮修复触碰 → 不可复用；FR-017 / SC-008 ⑧ 除本包 §2 前提核验之外的新判定归 a1 包。
- **已排除候选（噪声控制）**: ① T030 的 blockedBy 未列 T001——该隐式依赖修前即存在（T030 修前已引「T001 编辑前基线」），相位顺序保证，不另立；② T006 仅引 C-17 未引 FR-017——两处同文，引用任一成立；③ 转录件与框架槽位名单同内容——带日期记录属 OSOT 合法重复（例外 (iii)），T001 明写「非第二拼写」；④ FR-017 与 C-17 同文并存——round-3 remedy 指定的同文镜像形态，非漂移复制。

## 7. Anomalies

ANOMALY: C-20 / T029 的证据落点类（test-evidence/ + notes/ + coverage-baseline.txt）不含框架强制在 implement 起点写入的 `<spec-dir>/baseline-failed.txt`；按 T029 的可执行枚举它必被判「违规」，按 C-20 属名读法则可容纳——需编排者裁定或修复落点类（r4-a3-F001）。本包无 tasks/contracts 写面，未就地修。
ANOMALY: 变更集现状已含 20 个 `.specify/{exec-quant,feedback,retention,session}` 框架阶段记账记录（不在 ①–⑩ 内）——框架范围已知项（123 T027 先例；`DECLARED_ACCOUNTING_ROOTS` 在册；124 SC-008 为 supporting 可吸收）；口径修订归框架 owner，本包不作为 finding。

## 8. Metrics / 只读声明

- 第 3 轮本域 C/H 四态: **resolved 2** / partially-resolved 0 / unresolved 0 / invalidated-by-change 0。
- 本域具名延后项: 1（research M-04 正文，deferred，状态不变）+ 1 附带候选（`research.md:30`，T018 归类）。
- 本轮新增: **HIGH 1 / MEDIUM 0 / LOW 0**；第 3 轮修复复核: r3-a3-F002 resolved、r3-a2-F001 修复落点已核验。
- 读数: 条款 31（23+8）/ 任务 34 / 绿点 32 全唯一 / validate 双 PASS（0/0）。
- 只读证明: 除本文件外未创建或修改任何文件（`git status` 内唯一新增 = 本文件与兄弟包 `r4-a1-findings.md`）；未提交、未 push、未派发子代理、未写状态脊；域外读取仅作前提核验。
