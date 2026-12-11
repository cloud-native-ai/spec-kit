# r5-a1-findings — analyze 第 5 轮 · 终检增量复检 · 有界只读分析包 analyze-r5-a1

- Line / stage_attempt / package: `124-docs-pattern-discipline` / 5 / `analyze-r5-a1`
- 日期: 2026-12-11 · 测量树: HEAD `02b9aa497`（工作树对该读域干净；`git status --porcelain` 空）· 修复基线提交: `02b9aa497`（analyze 回环 4 — C-20/FR-022/plan #28/T029 证据落点族类补驱动槽位名单文件）
- 读域（判定依据，严格只读）: `.specify/specs/124-docs-pattern-discipline/requirements.md`（全文重读；wc -l 397 / validator 计 398）· `checklists/`（2 份）· `.specify/features.md` 124 行（物理行 133）· `.specify/features/124-docs-pattern-discipline.md`；只读对照 `contracts/wiring-and-scope.contract.md:13` C-20 族类行，及指针目标 `efficiency-model.md` §2、`implement-feature/SKILL.md` § Test runs
- 口径 owner（方法口径，非判定依据）: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 有效基线: `test-evidence/analyze/r4-a1-findings.md`（第 4 轮 a1 座位已派发并入库；本轮为其终检增量复检）
- 增量范围: 回环 4 修复在 requirements 的全部落点（`FR-022 :258`，1 行 diff）+ 一跳邻居（SC-008 `:344`、度量口径 `:337–:346`、FR-019 `:252`、FR-023 `:259`）；checklists / registry / detail 未被回环 4 触碰，按 sha256 复用 r4-a1 结论
- 四态词表（本包显式声明，同 r2-a1 / r4-a1）: **FIXED** = 落点收编且同对象无残留；**PARTIAL** = 主落点收编、同对象在相邻面仍留旧读（残留另立新发现，不双重计数）；**OPEN** = 未修复；**REGRESSED** = 修复引入更坏矛盾

## 0. 头部统计

| 项 | 读数 |
|----|------|
| 第 4 轮本域归属 C/H（a1 座位） | **0**（r4-a1 已入库：0 新增 findings） |
| 跨域 r4-a3-F001 的 requirements 半边（本域 loci 复验） | **FIXED 1**（整体四态归 a3 包，不双重计数） |
| 本域历史 C/H 站立复检（第 1 轮 5 HIGH + r2-a1-F001 候选） | **FIXED 5 · PARTIAL 0 · OPEN 1 · REGRESSED 0** |
| 本轮新增 findings | **CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0**（噪声控制记录见 §4） |
| 第 2 轮本域 M/L residue | 5 行：open 4（F002 / F003 / F004 / F005）· deferred 1（a1-F012）——状态不变 |
| Checklist Gap 问责 | unchecked 含 Gap 词 3 − raised 3 − undispositioned **0** |
| 确定性校验 | `validate-requirements.py` status ok，0 error / 0 warning，exit 0（398 lines / 33 definition rows / 1 shared strings）；FR 23 / SC 10（计数不变） |
| 域内复用 | checklists 2 份 + registry 行 + 详情页：sha256 与 r4-a1 记录逐字节相同 → 复用；requirements 被回环 4 触碰 → 全文重读 |

## 1. 第 4 轮跨域 HIGH 的本域半边复验（r4-a3-F001 → requirements）

### r4-a3-F001（HIGH，cross-domain；本域落点 = FR-022）→ **FIXED（requirements 半边）**

- 第 4 轮残留: 证据落点类（`test-evidence/` + `notes/` 子树 + spec 根 `coverage-baseline.txt`）不含框架在 implement 起点强制写出的 `<spec-dir>/baseline-failed.txt` / `final-failed.txt`；按 T029 的可执行枚举该文件判「违规」，按 C-20 属名读法可容纳——两读法相反（r4-a3-F001 :63–:69）。
- 现状证据（`git show 02b9aa497 -- requirements.md` = 1 行；全文重读核对）:
  - `requirements.md:258`（FR-022）新增:「本 spec 根的驱动槽位名单文件（`baseline-failed*.txt` / `final-failed*.txt`；拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs，按指针，不重述）亦属证据落点类（analyze 回环 4 修复）」——与 r4-a3-F001 推荐 A 的 remedy 文本逐字一致。
  - 镜像对照: 与 `contracts/wiring-and-scope.contract.md:13`（C-20）同句脚本比对，requirements / 契约各恰 1 次命中；仅「证据落点类」粗体标记差异，无语义差异。
  - 指针可解析: `efficiency-model.md` 有 `## 2. 两槽位测试预算（Test Budget）`（§2.1 槽位表 `baseline` → `<spec-dir>/baseline-failed.txt`、`closure` → `<spec-dir>/final-failed.txt`，并自称「证据路径拼写（本节唯一 owner）」）；`implement-feature/SKILL.md:198`「**Test runs — the runner is the only entry**」含同路径（该 SKILL `:291` 亦以「§ Test runs」自称该节）。
  - 包含算术: 槽位名单文件位于 spec 根 ⊆ SC-008 ①（`.specify/specs/124-docs-pattern-discipline/` 子树）→ FR-022 判据②（EAS ∪ 证据落点类 ⊆ ①–⑩）不受影响（见 §4 排除候选）。
  - 无其它残留面: requirements 全文「证据落点」grep = 1 命中（`:258` 自身）；checklists 0 命中——五落点之外无未随修的复述。
- 判定: remedy 已按推荐 A 完整落地于本域，requirements 侧证据落点类此后覆盖框架强制写出的槽位名单文件 → **FIXED（requirements 半边）**；C-20 与 FR-022 族类行同文、无第二分支。
- 边界: r4-a3-F001 的整体四态归 a3 复检包；本包只确认本域 loci 不再残留在先矛盾。

## 2. 本域站立 C/H 复检（有效基线 = r2-a1，经 r4-a1 转交）

### 第 1 轮 5 HIGH（r4-a1 判 FIXED）→ 仍 **FIXED**（回环 4 diff 仅 `:258` 一行，未触其 loci）

| id | 落点（现状复核） | 四态 |
|----|------------------|------|
| a1-F001 | `:230` FR-006「唯一载体…不构成并列候选」；`:291` A-07「已终结…不再是三选一」 | FIXED |
| a1-F002 | `:256` FR-020「封闭五面全部（缺一面即不满足）」 | FIXED |
| a1-F003 | `:342` 例外集 (v)（本线注册表/详情元数据计 0） | FIXED |
| a1-F004 | `:343` SC-006 专用计数对象（正面指派句、句子级、含 (β)） | FIXED |
| a1-F005 | `:243` FR-013 到达性 = 索引链传递闭包（源集/边规则/孤儿谓词） | FIXED |

### r2-a1-F001（HIGH 候选，待独立 validator；连续第 5 轮未处置）→ **OPEN**

- artifact: `requirements.md:345`（度量口径·比较方向）vs `:353`（SC-007）。
- 现状: `:345` 仍为「所有基线比较一律单向 `current − baseline`…**对称差不作判据**」；`:353` 仍要求失败对集合与冻结基线「**逐对相同**」（= 对称相等），其自身「判据：两项检查零新增」又取单向。同一对象两句两义逐字仍在；repair-r2 / repair-r3 / repair-r4 的权威输入均只列 a2/a3 findings（repair-r4-gates 头 :3–:4），本项从未进入修复波；亦无 a1 的独立 validator 波记录。
- 判定: **OPEN**（候选 status 维持；validator 边界同 r2-a1——若改善态按「零新增」窄读消解，可降 MEDIUM；本包不改判严重级）。
- propagation_surface: SC-007 → implement 收口读数（T030 / verification）。

### 四态计数

| 来源 | C/H 条数 | FIXED | PARTIAL | OPEN | REGRESSED |
|------|----------|-------|---------|------|-----------|
| 第 4 轮本域（a1 座位） | 0 | 0 | 0 | 0 | 0 |
| 跨域 r4-a3-F001 本域半边（复验） | 1 | 1 | 0 | 0 | 0 |
| 第 1 轮 5 HIGH（站立复检） | 5 | 5 | 0 | 0 | 0 |
| r2-a1-F001（第 2 轮新 HIGH 候选，站立） | 1 | 0 | 0 | 1 | 0 |

## 3. 第 2 轮本域 M/L residue（C/H-only 轮的残列表；供编排者投影；回环 4 未触碰 → 行号与状态不变）

| ID | Sev | 状态 | 证据锚（现状） |
|----|-----|------|----------------|
| r2-a1-F002 | MEDIUM | **open**（未处置） | `:229` FR-005(b)「形如仓库根相对路径…者 MUST 恰为 1」；「路径形 token」仍无封闭谓词，命令名/路径重叠不可判 |
| r2-a1-F003 | LOW | **open**（未处置） | `:385` Clarifications Q「Purpose 由 Reading scenario 行**或等价扩展**承载」、`:386`「最终载体由 plan…裁定」——与 FR-012 `:242`「不存在「等价扩展」通道」/ FR-006 终裁相反，且无 superseded 注记；详情页同族旧句（并入 a1-F012 族，不另立） |
| r2-a1-F004 | LOW | **open**（未处置） | `:140` US3 Independent Test 仍写「未被任何索引**直达**的孤儿 fixture 被判红」；FR-013 `:243` 为传递闭包 |
| r2-a1-F005 | LOW | **open**（未处置） | `:229` FR-005(d)「段落/枚举用同段末尾」——「同段」未定义；相邻两表共享一条 `Source:` 行的绑定未定 |
| a1-F012 | MEDIUM | **deferred / open**（具名延后续延） | `.specify/features.md:133`「≥1 个既有 pytest 守卫覆盖 R2 可机械面」；详情 `:5`「至少一个既有 pytest 守卫」、`:14`「at least one existing-style…adjudicated at plan」——与 FR-006/FR-020 五面终裁滞后；repair-r2 §G2 具名延后、T032 拥有 implement 期刷新 |

计数: 5 行 = open 4 / deferred 1；无 rejected、无新增 M/L。

## 4. 本轮新发现

**CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0。** 修复面（FR-022）逐项核对未检出引入的新问题。已排除候选（噪声控制记录，不立项）:

- **族类行 glob 与效率模型「唯一拼写」的表面张力**: `baseline-failed*.txt` / `final-failed*.txt` 是**族类边界**（包含侧过近似，不造成漏判合规），精确拼写与轮次后缀规则按指针归 efficiency-model §2.1（自称「本节唯一 owner」）；该文本即 r4-a3-F001 推荐 A 的 sanction 形态，本包不另立。
- **FR-022 与 C-20 的族类行同文并存（OSOT 重复）**: r4-a3 remedy A 指定的五落点镜像形态；契约行尾追溯 (FR-022)，属 requirements 的下游设计投影，无第二分支；判法同 r4-a1 §4 对 FR-017/C-17 的处理。
- **SC-008 未同步提及槽位名单文件**: 无需同步——spec 根 ⊆ ①，判据②不受影响；把族类成员再写入 SC-008 反而制造第二份成员枚举（FR-022 明写「不构成 EAS 的第三套成员枚举」）。
- **「拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs」的双指针**: 拼写为单 owner（§2.1 自称）；SKILL § Test runs 是同一动作的操作载体，且 SKILL `:291` 自身以「§ Test runs」互引——两目标均可解析、无冲突分支。
- **Checklist 标签形态**: r4-a1 §5 记作 `[Gap]`，实际为 tag 列表内裸词 `Gap`（如 `[Coverage, Gap, Req §FR-005]`）；计数不变（3 条），Dated record 不改写，本包按裸词 Gap 复核。
- **20 个框架阶段记账文件在 ①–⑩ 外（变更集）**: cross-domain——r4-a3 §6 已具名并交框架 owner（123 T027 先例 / `DECLARED_ACCOUNTING_ROOTS`）；SC-008 为 supporting，T033 按实测读数；本域不另立。

## 5. Checklist Gap 问责（covers `checklists/requirements-quality-2026-12-11.md`）

- 未勾选且标签含 `Gap` 词的条目 3 条: CHK008（`:24`）、CHK015（`:37`）、CHK019（`:44`）。
- disposition: `CHK008 → a1-F015`（fixed）、`CHK015 → a1-F006`（fixed）、`CHK019 → a1-F005`（FIXED）——目标 loci 未被回环 3/4 触碰，仍有效。
- 计数: 3 − raised 3 − undispositioned **0**（H 门不见红）。其余 37 条未勾选项不带 Gap 词（含 CHK013 的旧前提句），属 checklist 自身声明的 append-only 待答面；checklist 是 dated 记录，不按现行正文改判。

## 6. 未触碰域复用声明（path + sha256）

本包未判定下列域内容；其复检归兄弟包。按当前树留 hash 供复用核对（HEAD `02b9aa497`，工作树干净）:

| 域 | 路径 | sha256 | 备注 |
|----|------|--------|------|
| plan | `plan.md` | `2308830277056ce8f99ba57daf5c5e53fb8d78a6059ad4072a8c96679403107e` | **回环 4 触碰**（Constraints :31）→ 归 a2 |
| plan 制品 | `data-model.md` | `7a4322c95f47373b80121fc0e46442669d5e72c41041d7b7be0bf34ff82ed497` | 未触碰 |
| plan 制品 | `quickstart.md` | `493f91f10697fad92d006489cbe0e580512054faa84caabfa3a79f6fd990c440` | 未触碰 |
| plan 制品 | `feature-ref.md` | `00d658bc7157f293d3b6d095b4412d182b65dc8f296cbe6aed2f3305f3e52ac9` | 未触碰 |
| plan 制品 | `research.md` | `5b9e28093290f4258e350a244ec21ece08299877bad1e85b67dfd6d78912cd6c` | 自 r1 未变 |
| tasks | `tasks.md` | `7f1baa577c0f4f8ff455f192556d7700f0448e1d297085928efd8e2a604cb185` | **回环 4 触碰**（#28 :68 / T029 :191）→ 归 a3 |
| contracts | `contracts/guard-module.contract.md` | `2fe4e18362cae26ae1656820a0feb5210da8c9d123f10efb581e4605e70d85cc` | 未触碰 |
| contracts | `contracts/input-and-verbatim.contract.md` | `3310de611e30a1333a6f7b22d0b16f0203facc89fe26a49f127fd23aa89464ec` | 未触碰 |
| contracts | `contracts/navigation-index.contract.md` | `dc89415fb968614297a81fc51e4e43f483aabf5c90d16b227743409a377eafec` | 未触碰 |
| contracts | `contracts/pattern-discipline.contract.md` | `a3a4f9f0874d789162e65106c0a4f17dc6f1529516274bc35923eee45f5aef50` | 未触碰 |
| contracts | `contracts/wiring-and-scope.contract.md` | `83a3c2626ec7c5c1d5f9616ffd9f10d2958aeeed78df1739027c532c9bc4882f` | **回环 4 触碰**（C-20）；diff 仅 C-20 hunk，C-17 行文本未变（FR-017 镜像前提仍成立）→ 归 a3 |

本包读域文件 hash（判定所依据的树）:

| 文件 | sha256 | 复用判定 |
|------|--------|----------|
| `requirements.md` | `4faf2caf3d2095f029b21c461e20c015723647c9449c374efdf9b8d2d29d2777` | 被回环 4 触碰 → 全文重读（不可复用） |
| `checklists/requirements.md` | `d765c5789783205c663a1224ab89a12a33759177388de5e7af94375594efffbf` | = r4-a1 记录 → 复用 |
| `checklists/requirements-quality-2026-12-11.md` | `084c1f0f1f935df1662779f4cdd2624d6de122671a523f3c3dd9545848dfbcf7` | = r4-a1 记录 → 复用 |
| `.specify/features.md` | `3069cfe3c09a1641714eb33f9dd1eb676c1b5865fedb130644275d77a323c48f` | = r4-a1 记录 → 复用 |
| `.specify/features/124-docs-pattern-discipline.md` | `a3894a5c19d5aed7fbe3414cd3062de5212dcf0db7174e8856dadf14e99a669c` | = r4-a1 记录 → 复用 |

## 7. 覆盖、边界与读数声明

- 本包未提交、未 push、未派发子代理、未写状态脊；唯一写面 = 本文件。除 `validate-requirements.py`（只读）与 hash/grep 读数外未运行脚本。
- 只读证明: 除本文件外未创建或修改任何文件；plan / tasks / contracts 的 `驱动槽位名单文件` 五落点 grep（各 ≥1 命中）仅作只读交叉核对，不作判定。
- 域界: plan / data-model / quickstart / feature-ref / research / tasks 仅计算 hash 与只读 grep；contracts 仅 C-20 族类行与 C-17 未变核对；constitution 未读（沿前轮域外声明，本包不产出宪法冲突结论）。
- 终检读数（本域）: 回环 4 修复后本域无新的 C/H/M/L；a2/a3 域的修复面（plan / tasks / C-20）只读确认与 FR-022 同文，判定归各包。本域唯一阻碍收敛的站立项 = **r2-a1-F001**（HIGH 候选连续 5 轮无处置）——请编排者在终检分流（修复 / 明确 rejected / 具名延后），否则 a1 域无法给出「全 C/H 闭合」结论。
- 跨域观察（不计入本包 findings）: ① r4-a3-F001 的整体四态归 a3；② 20 个框架阶段记账记录在 ①–⑩ 外的口径归框架 owner（r4-a3 §6 已具名）；③ 第 4 轮有 repair-r4-gates 记录与双门读数（validate 双 PASS），修复链完整。

## 8. Anomalies

ANOMALY: 派发简报基线行截断（「基线：第 4 轮 `r4-a1-findings.md`；修复 」后修复提交号缺失）——与 r4-a1 §8 记录的同一模板缺陷；纠正性推断唯一：修复提交 = `02b9aa497`（r4 基线 `2728505ec` 之后唯一 fix 提交，`repair-r4-gates.txt` 头 `# base: 2728505ec` 且该提交含全部五落点）。不阻断。
ANOMALY: r2-a1-F001（HIGH 候选）连续第 5 轮无处置——repair-r2 / r3 / r4 权威输入均只列 a2/a3 findings；`requirements.md:345` vs `:353` 的「逐对相同 / 对称差不作判据」张力逐字仍在。本包判 OPEN（§2），请编排者在终检分流。
