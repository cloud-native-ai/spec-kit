# analyze-r5-a3 — 增量复检发现（124-docs-pattern-discipline · 第 5 轮终检 · a3 读域）

- **Line / Run / Stage / Package / Attempt**: `124-docs-pattern-discipline` / `r20261211T040000Z-124a` / `analyze` / `analyze-r5-a3` / `stage_attempt 5`
- **Date**: 2026-12-11 · **Mode**: bounded read-only detection worker（fresh context；未派发子代理、未提交、未 push、未写状态脊；唯一写面 = 本文件）
- **口径 owner**: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`；四态词表（同 r3/r4）= **resolved / partially-resolved / unresolved / invalidated-by-change**
- **读域（全量重读）**: `.specify/specs/124-docs-pattern-discipline/contracts/`（5 文件 / 23 主 + 8 子 = 31 条款）、`tasks.md`（34 任务行）、`research.md`
- **基线**: 第 4 轮 `r4-a3-findings.md`；修复提交 `02b9aa497`（"analyze 回环4 — 证据落点族类补驱动槽位名单文件（C-20/FR-022/plan/#28/T029）"）；修复记录 `test-evidence/repair-r4-gates.txt`
- **域外只读前提核验（不作 a1/a2 域新判定）**: `requirements.md`（FR-022 :258 / 度量口径 :337–:346 / 允许差异集 :344 / SC-008 :354 / SC-008 Source :367）；`plan.md`（:31 Constraints、EAS :167–:201）；`.specify/skills/sdd-loop-driver/references/efficiency-model.md` §2（:83 节标题、:91/:92 槽位表、:96 唯一拼写、:98 轮次命名）；`.specify/skills/internal/implement-feature/SKILL.md` § Test runs（:198 标签、:204–:206 基线捕获、:291 自引「§ Test runs」）；`tests/contract/test_closure_hard_gate.py:87–:103`（`DECLARED_ACCOUNTING_ROOTS`）；`123-commission-fidelity/verification.md:37,:101`（T027 先例）
- **复用声明**: `contracts/` 四文件与 `research.md` 自第 4 轮起 hash 未变（本包仍全量复读，结论不变）；**a1 域** requirements 被 `02b9aa497` 触碰（FR-022）→ 其复检归 a1 包；**a2 域** plan.md 被触碰（Constraints :31）→ 其复检归 a2 包（本包只作前提核验：条款在场、EAS 仍 27 成员行）；checklists / registry 未触碰。

## 0. 头部统计

| 项 | 读数 |
|----|------|
| 第 4 轮本域 C/H（含 partially-resolved） | 1：`r4-a3-F001`（r4 HIGH） |
| 四态计数 | **resolved 1** · partially-resolved 0 · unresolved 0 · invalidated-by-change 0 |
| 本域具名延后项 | `research.md` M-04 正文（r2-a3-F003 / §G1 具名）——状态不变 = **partially-resolved（deferred）**，非 C/H |
| 第 4 轮 M/L / 跨域修复复核 | `r4-a3` 无 M/L 新增；`r3-a3-F002`（LOW）与 `r3-a2-F001` 落点 T001/T030 未被本修复触碰，状态不变 |
| 本轮新增 | **HIGH 0** · MEDIUM 0 · LOW 0（排除候选见 §4.2，依据 detection-and-severity 的 DO-NOT-FLAG 与 OSOT 指针判定） |
| Verdict | 第 4 轮 HIGH 已闭合：五个落点（C-20 / FR-022 / plan / #28 / T029）对槽位名单文件的归类同判为「证据落点」，两种读法不再相反；无新问题。**本域侧 ready-to-implement**（整体裁决归编排者；跨域记账口径见 §6/§7）。 |

## 1. 增量复检协议字段

**Touched-loci（`02b9aa497` 在本域触及）**: `contracts/wiring-and-scope.contract.md:13`（C-20）、`tasks.md:68`（#28）、`tasks.md:191`（T029）。**未触达**: 其余四契约、`research.md`（hash 不变）。域外同提交触及: `requirements.md:258`（FR-022）、`plan.md:31`（Constraints）。

**本轮文件指纹（sha256）**:

| file | sha256 | vs 第 4 轮 |
|------|--------|-----------|
| `contracts/guard-module.contract.md` | `2fe4e18362cae26ae1656820a0feb5210da8c9d123f10efb581e4605e70d85cc` | unchanged |
| `contracts/input-and-verbatim.contract.md` | `3310de611e30a1333a6f7b22d0b16f0203facc89fe26a49f127fd23aa89464ec` | unchanged |
| `contracts/navigation-index.contract.md` | `dc89415fb968614297a81fc51e4e43f483aabf5c90d16b227743409a377eafec` | unchanged |
| `contracts/pattern-discipline.contract.md` | `a3a4f9f0874d789162e65106c0a4f17dc6f1529516274bc35923eee45f5aef50` | unchanged |
| `contracts/wiring-and-scope.contract.md` | `83a3c2626ec7c5c1d5f9616ffd9f10d2958aeeed78df1739027c532c9bc4882f` | changed |
| `tasks.md` | `7f1baa577c0f4f8ff455f192556d7700f0448e1d297085928efd8e2a604cb185` | changed |
| `research.md` | `5b9e28093290f4258e350a244ec21ece08299877bad1e85b67dfd6d78912cd6c` | unchanged |

## 2. 第 4 轮本域 C/H 四态判定（附证据）

### r4-a3-F001（r4 HIGH）→ **resolved**

- **round-4 缺陷**：C-20 证据落点类（`test-evidence/` + `notes/` 子树 + spec 根 `coverage-baseline.txt`）不含框架强制在 implement 起点写出的 `<spec-dir>/baseline-failed.txt`；T029 的逐路径归类枚举会把该文件判「违规」，与 C-20 族类属名读法相反。
- **修复核验（五落点同文）**: 逐字子句「本 spec 根的驱动槽位名单文件（`baseline-failed*.txt` / `final-failed*.txt`；拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs，按指针，不重述）」+「亦属证据落点类（analyze 回环 4 修复）」在 `wiring-and-scope.contract.md` 1 次、`requirements.md` 1 次、`plan.md` 1 次、`tasks.md` 2 次（#28 :68 / T029 :191）——`grep -c` 复算总计 **5**，无措辞漂移。
- **两读法同判**: C-20 :13 把槽位名单文件并入证据落点类；T029 :191 的逐路径归类枚举同步列入（「EAS 成员 / 证据落点（… + 驱动槽位名单文件）/ 违规」），#28 :68 族类行同文。槽位文件此后按任一路径读法均归「证据落点」，不再出现「按枚举判违规、按属名可容纳」的相反判定。
- **owner 指针可解析**: `efficiency-model.md` §2 = `## 2. 两槽位测试预算（Test Budget）`（:83）；槽位表 :91（`baseline` → `<spec-dir>/baseline-failed.txt`）/ :92（`closure` → `<spec-dir>/final-failed.txt`）；唯一拼写 :96；轮次命名规则 :98。`implement-feature/SKILL.md` 的 `**Test runs — the runner is the only entry**`（:198）含基线捕获（:204–:206），且 SKILL 自引「§ Test runs」（:291）——与 GATE-1 :29 / T001 :81 的既有指针形态一致。
- **三合取前提复核**: 允许差异集 ① = `.specify/specs/124-docs-pattern-discipline/` 子树（`requirements.md:344`），覆盖 spec 根槽位文件；证据落点类整体 ⊂ ①，故合取 ② 亦成立；槽位路径 `git check-ignore` rc 1（不被忽略，会进入变更集——这正是需要归类的原因）。
- **判定**: resolved。

## 3. 第 4 轮具名延后项与既有 M/L 复核（非 C/H，不计入四态主表）

| id | 严重级 | 状态 | 证据 |
|----|--------|------|------|
| research M-04 正文 | r2-a3-F003 / §G1 | **partially-resolved（deferred，具名，状态不变）** | `research.md` hash 未变；:34–:39 直达口径仍记 Phase 0 历史记录；T002 :82 与 Coverage #2 :42 保留「不得混用」注记 |
| r3-a3-F002 | LOW | **resolved（状态不变）** | T006 :104 验证句未被本修复触碰；与 C-17 空行允让同源 |
| r3-a2-F001 | MEDIUM（a2 包立） | **落点仍核验在案（四态归 a2 包）** | T001 :81 转录句、T030 :192 比较面未变；转录件 = 带日期记录（OSOT 例外 (iii)） |
| r4-a1 / r4 兄弟包 | — | 0 新增 findings（修复记录载明）；其文件随 `02b9aa497` 入库 | — |

## 4. 本轮新增发现

### 4.1 新发现

**无。** 修复引入的变更逐项复核后未产生新的不一致、漂移或覆盖缺口（详见 §4.2 排除候选与 §5 门读数）。

### 4.2 已排除候选（噪声控制，附判定依据）

1. **`baseline-failed*.txt` glob 宽于 owner 唯一拼写 `baseline-failed.txt`**（轮次后缀仅 `final-failed` 获准，`efficiency-model.md:96,:98`）：不立——拼写权威已由同句「按指针，不重述」显式让渡；该类只决定「证据落点 vs EAS 成员」的包含判定，不承担命名合规；命名合规归 owner 的 MUST NOT，且 SC-008 合取 ③ 仍由允许集 ① 独立兜底（detection-and-severity DO-NOT-FLAG：带基线 referent 与逐类比较单位的 class-level allowed-delta set 属合法形态）。
2. **五落点逐字复刻同一子句**：不立——这正是 `r4-a3-F001` 推荐 A 的处方形态，且与本 spec 既有的 FR-022↔C-20 镜像模式一致；非漂移复制。
3. **C-20 的 `:=` 定义句后跟「亦属」追加句**：不立——两读并举为类定义的并集扩展，判定结果无歧义（槽位文件两处均归证据落点）。
4. **`final-failed*.txt` 含无轮次形态 vs owner「无轮次 MUST NOT 作缺省收口读数」（:98）**：不立——消费哪一个是 owner 的收口规则；本 spec 的类只规定该路径可作证据落点写入，不构成第二命名规则。

## 5. 确定性门读数（本轮只读复跑）

- `validate-tasks.py .specify/specs/124-docs-pattern-discipline/tasks.md` → `PASS … — 0 error(s), 0 warning(s)`，exit 0。
- `validate-requirements.py …/requirements.md` → `status: ok`；0 error(s), 0 warning(s)；scanned 398 lines / 33 definition rows（与修复记录一致）。
- 结构计数: 任务行 **34**（T001–T034）；`[green:]` **32**（`sort | uniq -c` 无计数 ≠ 1 的重复）；条款 **31**（23 主 + 8 子；guard 2 + input 2 + nav 5 + pattern 9 + wiring 5 = 23；C-05.1–3 + C-22.1–5 = 8）。
- plan EAS 成员行 **27**（`plan.md` :175–:201），不含槽位文件——与其作为 C-20 族类、非 EAS 第 28 成员的定义一致。
- 「证据落点类」全 spec 出现点复算（7 处）: C-20 :13、C-20 追溯行 :23（指针式）、tasks :37（指针式）、tasks :68、tasks :191、plan :31、requirements :258——无需同步而未同步的残余枚举。
- 占位符扫描（contracts/ tasks.md research.md）: 唯一命中 = C-21 的禁止性用语「另建 TODO/parked-idea 工件」，非未决占位符。
- 变更集现状读数（`requirements.md:340` 口径）: `git diff --name-only 4b7de3a5b..HEAD` = 70 路径；未跟踪 = 0；允许集外 = **20**，全部为 `.specify/{exec-quant(5),feedback(5),retention(5),session(5)}` 框架阶段记账记录（与第 4 轮读数一致，见 §6）。
- 工作区状态: `git status --short` 空（本文件写入前）；槽位路径与证据路径 `git check-ignore` 均 rc 1（不忽略）。

## 6. Cross-domain notes（不作本包判定）

- **框架阶段记账记录（非本包 finding，状态不变）**: 变更集含 20 个 `.specify/{exec-quant,feedback,retention,session}` 文件，均不在 ①–⑩；`DECLARED_ACCOUNTING_ROOTS`（`tests/contract/test_closure_hard_gate.py:87–:103`）四根均在册；同型先例 123 T027（`verification.md:37,:101`）按「框架阶段记账」逐文件归类并记 SC partial。124 SC-008 为 supporting 路径（`requirements.md:354`），T033 允许按实测读数——待编排者 / 框架 owner 合并口径裁决，本包不另立。
- **a1 域** requirements 被 `02b9aa497` 触碰（FR-022）→ 不可复用第 4 轮 a1 结论；除本包 §2 前提核验之外的新判定归 a1 包。
- **a2 域** plan.md 被触碰（Constraints :31）→ 该行判定归 a2 包；本包前提核验：条款在场、EAS 27 成员未变。
- 其余四契约与 research.md hash 未变 → 沿用第 3/4 轮全量读结论。

## 7. Anomalies

ANOMALY: 变更集仍含 20 个 `.specify/{exec-quant,feedback,retention,session}` 框架阶段记账记录（不在 ①–⑩ 内）——与第 4 轮读数一致、非本修复引入；框架范围已知项（`DECLARED_ACCOUNTING_ROOTS` 在册；123 T027 先例；124 SC-008 为 supporting 可吸收实测读数），口径修订或豁免裁定归框架 owner / 编排者，本包不作为 finding。

## 8. Metrics / 只读声明

- 第 4 轮本域 C/H 四态: **resolved 1** / partially-resolved 0 / unresolved 0 / invalidated-by-change 0。
- 本域具名延后项: 1（research M-04 正文，deferred，状态不变）。
- 本轮新增: **HIGH 0 / MEDIUM 0 / LOW 0**；排除候选 4 条（§4.2）。
- 读数: 条款 31（23+8）/ 任务 34 / 绿点 32 全唯一 / EAS 27 / validate 双 PASS（0/0）。
- 只读证明: 除本文件外未创建或修改任何文件（写入前 `git status --short` 为空）；未提交、未 push、未派发子代理、未写状态脊；域外读取仅作前提核验。
