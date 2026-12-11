# r4-a1-findings — analyze 第 4 轮 · 增量复检 · 有界只读分析包 analyze-r4-a1

- Line / stage_attempt / package: `124-docs-pattern-discipline` / 4 / `analyze-r4-a1`
- 日期: 2026-12-11 · 测量树: HEAD `2728505ec`（工作树对该读域干净）· 修复基线提交: `2728505ec`（analyze 回环 3 — FR-017/SC-008 ⑧ 镜像半边 + T006 措辞）
- 读域（判定依据，严格只读）: `.specify/specs/124-docs-pattern-discipline/requirements.md`（全文；wc -l 397 / validator 计 398）· `checklists/`（2 份）· `.specify/features.md` 124 行（物理行 133）· `.specify/features/124-docs-pattern-discipline.md`；只读对照 `contracts/wiring-and-scope.contract.md` C-17（:10）的「命中」操作定义
- 口径 owner（方法口径，非判定依据）: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 有效基线: `test-evidence/analyze/r2-a1-findings.md`（第 3 轮**未派发 a1 座位**；派发简报引用的 `r3-a1-findings.md` 不存在——见 §8 Anomalies 与判据）
- 增量范围: 第 3 轮修复在 requirements 的全部落点（FR-017 :250、SC-008 ⑧ :344，2 行 diff）+ 一跳邻居（FR-013/FR-015/FR-018/FR-021、SC-001/SC-002/SC-008、Clarifications Q6、Edge Cases 自指行）；checklists / registry / detail 未被第 3 轮触碰，按 hash 复用 r2-a1 结论
- 四态词表（本包显式声明，同 r2-a1）: **FIXED** = 落点收编且同对象无残留；**PARTIAL** = 主落点收编、同对象在相邻面仍留旧读（残留另立新发现，不双重计数）；**OPEN** = 未修复；**REGRESSED** = 修复引入更坏矛盾

## 0. 头部统计

| 项 | 读数 |
|----|------|
| 第 3 轮本域归属 C/H（a1 座位） | **0**（座位未派发；无 r3-a1 findings 文件——见 §7） |
| 跨域 r3-a3-F001 的 requirements 半边（本域 loci 复验） | **FIXED 1**（整体四态归 a3 包，不双重计数） |
| 本域历史 C/H 复检（第 1 轮 5 HIGH + r2-a1-F001 候选） | **FIXED 5 · PARTIAL 0 · OPEN 1 · REGRESSED 0** |
| 本轮新增 findings | **CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0**（噪声控制记录见 §4） |
| 第 2 轮本域 M/L residue | 5 行：open 4（F002 / F003 / F004 / F005）· deferred 1（a1-F012） |
| Checklist [Gap] 问责 | unchecked[Gap] 3 − raised 3 − undispositioned **0** |
| 确定性校验 | `validate-requirements.py` status ok，0 error / 0 warning，exit 0（398 lines / 33 definition rows / 1 shared strings） |
| 域内复用 | checklists 2 份 + registry 行 + 详情页：sha256 与 r2-a1 记录逐字节相同 → 复用；requirements 被 r3 触碰 → 全文重读 |

## 1. 第 3 轮跨域 HIGH 的本域半边复验（r3-a3-F001 → requirements）

### r3-a3-F001（HIGH，cross-domain；本域落点 = FR-017 / SC-008 ⑧）→ **FIXED（requirements 半边）**

- 第 3 轮残留: FR-017 无「命中」作用域、无必需指称除外；SC-008 ⑧ 无结构空行允让；按 requirements-first 读法 T012/T016 必需内容被判违规。
- 现状证据（`git show 2728505ec -- requirements.md` = 2 行；全文重读核对）:
  - `requirements.md:250`（FR-017）新增「**「命中」的作用域**：命中判定只针对**枚举成员名的复制**——(a) 以列表/枚举/表格成组（≥2 成员）重述他 owner 的枚举；(b) 以某个成员名作为其所属枚举的代表复列；**规则句自身的必需指称不计入命中**——R2 索引纪律句为定义源集 / 可达性 / 根入口角色而指称 `README.md`、`index.md` 是规则的构成要件（FR-013 的源集定义与 FR-015 的裁决句正需要该指称），不是对他 owner 枚举的重述；判据 = 新增节对基线枚举成员名的命中（按上述作用域）为空」。与 C-17（`contracts/wiring-and-scope.contract.md:10`，「analyze 回环 2 修复」段）逐义对齐：作用域 (a)(b) 同文；指称对象同（`README.md`、`index.md`）；跨引用按 requirements 内编号（FR-013 / FR-015）替代契约编号（C-13 / C-15）；「判据…（按上述作用域）为空」同文。
  - `requirements.md:250` 同句新增「(α)(β) 插入点处由 Markdown 分节所需的空行视为该增量的一部分，不另计新增行」；`requirements.md:344`（SC-008 ⑧）新增「analyze 回环 3 修复：(α)(β) 插入点处由 Markdown 分节所需的空行视为该增量的一部分，不另计新增行——与 FR-017 同文」——两处逐字一致。
  - 引用可解析：FR-013（`:243`）确含「索引节点 := 根入口 `README.md` 与全部 `index.md` 文件」源集定义；FR-015（`:245`）确含点名 `README.md` / `index.md` 的裁决句；validator `ref-resolvable` pass。
- 判定: 第 3 轮 HIGH 的 remedy（镜像 FR-017 + SC-008 ⑧ 同步）已按所选形态（同文镜像，非追认句）完整落地；两读法（requirements-first / C-17 细化）此后同判 → **FIXED（requirements 半边）**。C-17 原文未改（镜像目标符合第 3 轮写面声明；hash `ae083f88…` 与 r3-a3 记录一致）。
- 边界: r3-a3-F001 的整体四态归 a3 复检包；本包只确认本域 loci 不再残留在先读法。

## 2. 本域站立 C/H 复检（有效基线 = r2-a1）

### 第 1 轮 5 HIGH（r2-a1 判 FIXED）→ 仍 **FIXED**（第 3 轮未触其 loci）

| id | 落点（现状复核） | 四态 |
|----|------------------|------|
| a1-F001 | `:230` FR-006「唯一载体…不构成并列候选」；`:291` A-07「已终结…不再是三选一」 | FIXED |
| a1-F002 | `:256` FR-020「封闭五面全部（缺一面即不满足）」 | FIXED |
| a1-F003 | `:342` 例外集 (v)（本线注册表/详情元数据计 0） | FIXED |
| a1-F004 | `:343` SC-006 专用计数对象（正面指派句、句子级、含 (β)） | FIXED |
| a1-F005 | `:243` FR-013 到达性 = 索引链传递闭包（源集/边规则/孤儿谓词） | FIXED |

### r2-a1-F001（HIGH 候选，待独立 validator；从未被确认或处置）→ **OPEN**

- artifact: `requirements.md:345`（度量口径·比较方向）vs `:353`（SC-007）。
- 现状: `:345` 仍为「所有基线比较一律单向 `current − baseline`…**对称差不作判据**」；`:353` 仍要求失败对集合与冻结基线「**逐对相同**」（= 对称相等），其自身「判据：两项检查零新增」又取单向。同一对象两句两义逐字仍在；repair-r2 / repair-r3 的权威输入均只列 a2/a3 findings（见 repair-r2 :3–6、repair-r3 :13），本项从未进入修复波；亦无 a1 的独立 validator 波记录。
- 判定: **OPEN**（候选 status 维持；validator 边界同 r2-a1——若改善态按「零新增」窄读消解，可降 MEDIUM；本包不改判严重级）。
- propagation_surface: SC-007 → implement 收口读数（T030 / verification）。

### 四态计数

| 来源 | C/H 条数 | FIXED | PARTIAL | OPEN | REGRESSED |
|------|----------|-------|---------|------|-----------|
| 第 3 轮本域（a1 座位） | 0 | 0 | 0 | 0 | 0 |
| 跨域 r3-a3-F001 本域半边（复验） | 1 | 1 | 0 | 0 | 0 |
| 第 1 轮 5 HIGH（站立复检） | 5 | 5 | 0 | 0 | 0 |
| r2-a1-F001（第 2 轮新 HIGH 候选，站立） | 1 | 0 | 0 | 1 | 0 |

## 3. 第 2 轮本域 M/L residue（C/H-only 轮的残列表；供编排者投影）

| ID | Sev | 状态 | 证据锚（现状） |
|----|-----|------|----------------|
| r2-a1-F002 | MEDIUM | **open**（未处置） | `:229` FR-005(b)「形如仓库根相对路径…者 MUST 恰为 1」；「路径形 token」仍无封闭谓词，命令名/路径重叠不可判 |
| r2-a1-F003 | LOW | **open**（未处置） | `:385` Clarifications Q「Purpose 由 Reading scenario 行**或等价扩展**承载」、`:386`「最终载体由 plan…裁定」——与 FR-012 `:242`「不存在「等价扩展」通道」/ FR-006 终裁相反，且无 superseded 注记；详情页 `:23` 同族旧句（并入 a1-F012 族，不另立） |
| r2-a1-F004 | LOW | **open**（未处置） | `:140` US3 Independent Test 仍写「未被任何索引**直达**的孤儿 fixture 被判红」；FR-013 `:243` 为传递闭包 |
| r2-a1-F005 | LOW | **open**（未处置） | `:229` FR-005(d)「段落/枚举用同段末尾」——「同段」未定义；相邻两表共享一条 `Source:` 行的绑定未定 |
| a1-F012 | MEDIUM | **deferred / open**（具名延后续延） | `.specify/features.md:133`「≥1 个既有 pytest 守卫覆盖 R2 可机械面」；详情 `:5`「至少一个既有 pytest 守卫」、`:14`「at least one existing-style…adjudicated at plan」——与 FR-006/FR-020 五面终裁滞后；repair-r2 §G2 具名延后、T032 拥有 implement 期刷新 |

计数: 5 行 = open 4 / deferred 1；无 rejected、无新增 M/L。

## 4. 本轮新发现

**CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0。** 本轮无新增 findings。已排除候选（噪声控制记录，不立项）:

- **FR-017 镜像 = C-17 的手工副本（重复定义「命中」）**: 契约条款以「(FR-017)」标注需求覆盖、属 requirements 的下游设计投影（C-17 → FR-017 追溯在 C-17 末尾），且同文镜像正是 r3-a3-F001 的 sanction 形态（remedy 第一形态）；当前逐义对齐、无第二分支。按 analyze 口径的 stale-copy 决策测试不判为 drifting copy。
- **「由 Markdown 分节所需」空行未给数量/位置谓词**: 仅涉空白行（零语义载荷），C-17 / T006 同措辞，r3-a3-F002 已把任务侧自检同步；机械面（T006 人工 diff 复核、T029 只断言零删除/零修改）无冲突。不构成实质缺陷。
- **「以某个成员名作为其所属枚举的代表复列」的判定留评审**: 系 C-17 第 2 轮引入、a3 复检已接受的谓词，本轮镜像未新增判定分支；作者可完全避写基线枚举名。不另立。
- **「基线观察（2026-12-11 clarify 会话）」未在 Clarifications/证据落盘其内容**: 比较单位 = create-docs Desired-State Baseline 的枚举成员名（owner 在该 baseline，按指针），判定不需该观察的内容；此质量点已由 checklist CHK038（unchecked、非 [Gap]）承接，且非第 3 轮引入。不另立。
- **SC-008 ⑧「新增行仅限…」与空行允让的表面张力**: 允让句与限制句同句、显式「不另计新增行」；无歧义分支进入机器检查。不另立。
- **详情页 `:23`「或等价扩展」旧句**: 归 a1-F012 具名延后族（registry/detail 滞后），不另立新 ID（避免双计）。

## 5. Checklist [Gap] 问责（同前轮规则）

- unchecked 且标签含 `[Gap]` 的条目 3 条（`checklists/requirements-quality-2026-12-11.md`）: CHK008（`:24`）、CHK015（`:37`）、CHK019（`:44`）。
- disposition: `CHK008 → a1-F015`（FIXED）、`CHK015 → a1-F006`（FIXED）、`CHK019 → a1-F005`（FIXED）——仍有效。
- 计数: unchecked[Gap] 3 − raised 3 − undispositioned 0 = **0**（H 门不见红）。其余 37 条未勾选项不带 Gap 标签（含 CHK013 的旧前提句），属 checklist 自身声明的 append-only 待答面；checklist 是 dated 记录，不按现行正文改判。

## 6. 未触碰域复用声明（path + sha256）

本包未判定下列域内容；其复检归兄弟包。按当前树留 hash 供复用核对（工作树干净，HEAD `2728505ec`）:

| 域 | 路径 | sha256 | 备注 |
|----|------|--------|------|
| plan | `plan.md` | `0409d8b7b44ab1815134eb8d3b69523163ea376cfafd20ee61ac3150a3c5e40e` | 第 3 轮未触碰 |
| plan 制品 | `data-model.md` | `7a4322c95f47373b80121fc0e46442669d5e72c41041d7b7be0bf34ff82ed497` | 第 3 轮未触碰 |
| plan 制品 | `quickstart.md` | `493f91f10697fad92d006489cbe0e580512054faa84caabfa3a79f6fd990c440` | 第 3 轮未触碰 |
| plan 制品 | `feature-ref.md` | `00d658bc7157f293d3b6d095b4412d182b65dc8f296cbe6aed2f3305f3e52ac9` | 第 3 轮未触碰 |
| plan 制品 | `research.md` | `5b9e28093290f4258e350a244ec21ece08299877bad1e85b67dfd6d78912cd6c` | 自 r1 未变 |
| tasks | `tasks.md` | `412cfb070fa3092f635d6fff4120a4e2bda7986b75c8cda8aea4ad1b0115fa27` | **第 3 轮触碰**（T001/T006/T030）→ 不复用，归 a3 |
| contracts | `contracts/guard-module.contract.md` | `2fe4e18362cae26ae1656820a0feb5210da8c9d123f10efb581e4605e70d85cc` | 第 3 轮未触碰 |
| contracts | `contracts/input-and-verbatim.contract.md` | `3310de611e30a1333a6f7b22d0b16f0203facc89fe26a49f127fd23aa89464ec` | 第 3 轮未触碰 |
| contracts | `contracts/navigation-index.contract.md` | `dc89415fb968614297a81fc51e4e43f483aabf5c90d16b227743409a377eafec` | 第 3 轮未触碰 |
| contracts | `contracts/pattern-discipline.contract.md` | `a3a4f9f0874d789162e65106c0a4f17dc6f1529516274bc35923eee45f5aef50` | 第 3 轮未触碰 |
| contracts | `contracts/wiring-and-scope.contract.md` | `ae083f8819920afe84b44eed2decd0e60155b85bbc32360a4bb4d26cc1197111` | 只读对照 C-17（未改） |

本包读域文件 hash（判定所依据的树）:

| 文件 | sha256 | 复用判定 |
|------|--------|----------|
| `requirements.md` | `069e39c762192aed548fa7f2cfe8e17e697979cd3531908663181c3124027c2d` | 被 r3 触碰 → 全文重读（不可复用） |
| `checklists/requirements.md` | `d765c5789783205c663a1224ab89a12a33759177388de5e7af94375594efffbf` | = r2-a1 记录 → 复用 |
| `checklists/requirements-quality-2026-12-11.md` | `084c1f0f1f935df1662779f4cdd2624d6de122671a523f3c3dd9545848dfbcf7` | = r2-a1 记录 → 复用 |
| `.specify/features.md` | `3069cfe3c09a1641714eb33f9dd1eb676c1b5865fedb130644275d77a323c48f` | = r2-a1 记录 → 复用 |
| `.specify/features/124-docs-pattern-discipline.md` | `a3894a5c19d5aed7fbe3414cd3062de5212dcf0db7174e8856dadf14e99a669c` | = r2-a1 记录 → 复用 |

## 7. 覆盖、边界与读数声明

- 本包未提交、未 push、未派发子代理、未写状态脊；唯一写面 = 本文件。除 `validate-requirements.py`（只读）外未运行脚本。
- 只读证明: 工作树对读域干净；除本文件外未创建或修改任何文件。
- 域界: plan / data-model / quickstart / feature-ref / research / tasks 仅计算 hash，未作判定依据；contracts 仅 C-17 作只读对照；constitution 未读（沿前轮域外声明，本包不产出宪法冲突结论）。
- 跨域观察（不计入本包 findings，供编排者分流）: ① r3-a3-F001 的整体四态归 a3 包（本包仅证其 requirements 半边 FIXED）；② `r3-a2-F001`（MEDIUM，tasks 落点）归 a3；③ 第 3 轮无 verify-r3 validator 波记录——repair-r3 简报自称「待验证前先修」（编排者的显式决定，非本包发现的违规）；④ r2-a1 系列（含 HIGH 候选）连续两轮未进入任何修复波——建议编排者在本轮分流（修复 / 明确 rejected / 具名延后），否则 analyze 回环无法收敛。
- Systemic observation: 第 3 轮修复把契约的「命中」谓词镜像回 requirements 后，requirements 的**操作定义面**已自足；但 r2-a1 的 5 条 M/L 与 1 条 HIGH 候选全部落在「同一对象的非第 3 轮落点面」（SC-007 判据句、FR-005 子谓词、Clarifications 历史行、US3 IT 摘要、registry 摘要），本轮修复未也未被授权触碰它们——这解释了「每轮都能检出存量」的形态：修复波按当轮 a2/a3 输入选面，a1 域的站立面从未被拾取。

## 8. Anomalies

ANOMALY: 派发简报第 16 行引用的基线 `test-evidence/analyze/r3-a1-findings.md` 不存在；第 3 轮亦无 a1 座位派发记录（tmp 目录无 prompt-r3-a1 / pid / heartbeat / log），r3-a2 / r3-a3 头部复用声明均记载「a1 域未被 e2e200a55 触碰 → 沿用 r2-a1」。本包据此以 `r2-a1-findings.md` 为有效基线并全文重读 requirements；简报基线行同时缺失修复提交号（「；修复 」后为空）。此为模板/派发链缺陷，不阻断本轮（纠正性推断唯一）。
ANOMALY: 本域站立项从未被处置：r2-a1-F001（HIGH 候选）与 r2-a1-F002…F005（M/L）不在 repair-r2 / repair-r3 的权威输入中（两轮简报均只列 a2/a3 findings），亦无 a1 的独立 validator 波记录；其中 `requirements.md:345` vs `:353` 的张力现状逐字仍在。本包判 OPEN（§2/§3），请编排者分流。
