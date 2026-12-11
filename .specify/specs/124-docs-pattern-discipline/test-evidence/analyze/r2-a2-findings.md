# analyze r2-a2 findings — 124-docs-pattern-discipline

- Package: `analyze-r2-a2` · Line: `124-docs-pattern-discipline` · Stage attempt: 2 · Date: 2026-12-11
- Mode: 严格只读（未修改制品、未派发、未写状态脊）；唯一写面 = 本文件
- 读域（四文件，全量重读）: `plan.md` · `data-model.md` · `quickstart.md` · `feature-ref.md`；四文件自 plan 产物提交 `f5fafa6f8` 起**零改动**（`git diff f5fafa6f8..HEAD -- <四文件>` 为空）
- 读域 blob: plan `fb3751b8` · data-model `80281dbf` · quickstart `840cd5e0` · feature-ref `bd33cc36`
- 基线: 第 1 轮 `a2-findings.md`（9 findings — CRITICAL 0 · HIGH 2 · MEDIUM 5 · LOW 2）；修复 = `fe1908097`（12 HIGH 联合修复；写面 = requirements / contracts / tasks / 证据；**plan 级四文件未触碰**，见 `test-evidence/repair-r1-gates.txt` 头部与 § Residual deferrals）
- 口径: `skills/internal/analyze-artifacts/SKILL.md` + references（仅方法）；四态取值 = `fixed`（读域内矛盾已消除）/ `deferred`（读域残留、修复门已具名延后）/ `rejected`（不成立）/ `open`（残留且未具名）
- 结论: 第 1 轮本域 C/H 四态 = fixed 0 · **deferred 2** · rejected 0 · open 0；第 1 轮 M/L 残渣 7 行全部 `deferred`（均具名）；本轮新增 **4** 行 — HIGH 1 · MEDIUM 2 · LOW 1。HIGH 的独立验证波归编排者，本包不含验证结论。

## 一、第 1 轮归属本域的 CRITICAL/HIGH — 四态判定

### a2-F001 · HIGH — 四态 = `deferred`（owner 侧 fixed；读域具名延后）

- 修复面证据（owner 侧）: `requirements.md:220-228` FR-004 改为「适用范围句 + 两问 + 唯一三态判定表」：Q1 三值（找到 / 不存在 / 无法判定，按 OSOT 次序）、Q2 仅在 Q1=找到时求值；S1 指针引用 / S2 MUST NOT 入文 / S3 MUST NOT 入文（保守）。`contracts/pattern-discipline.contract.md` C-04 改为只引用 FR-004 表体。修复门 disposition #1 判 `fixed`，并**具名**残留："data-model.md E-2/I-02 与 quickstart.md S-1：仍载修复前三态分支措辞（owner=none 双归属）；权威表体 = requirements FR-004"（`repair-r1-gates.txt` § Residual deferrals #1）。
- 读域残留证据: `data-model.md:27` 原句未动："两问皆真 → 具体事实；`owner=none` → 不得入文；任一为假 → 非具体事实（允许）。"——按布尔两问读法，owner=none 同时落入「不得入文」与「任一为假→允许」，文件内自相矛盾仍在；`data-model.md:96` I-02 的三态划分（具体事实-有 owner / 无 owner / 非具体事实）与 FR-004 的 S1/S2/S3 不是同一划分；`quickstart.md:12-16` 三条 bullet 未动（含「两问皆真但无法指认唯一 owner → MUST NOT 入文」）。
- 判定: 本域 loci 未修复；已被修复门具名延后（下一授权 plan-edit pass 刷新，或 implement T007 落文后自然退役）→ `deferred`，非 `open`。
- 传播面: implement T007 落文与评审的判别口径（读 data-model/quickstart 时会遇到旧分支措辞）。

### a2-F002 · HIGH — 四态 = `deferred`（owner 侧 fixed；读域具名延后）

- 修复面证据（owner 侧）: `contracts/navigation-index.contract.md` C-15 改为**所有权分层（唯一读法）**：索引面 owner（唯一）= docs 根索引层；R2 规则规范正文 owner = `documentation-model.md` R2 节（唯一）；create-docs Desired-State Baseline 只是「根入口 = README、覆盖全部 docs/」**事实**的 owner，"不是 R2 规则的所有权声明，也不构成第二 owner"；`contracts/wiring-and-scope.contract.md` C-18 钉住 baseline 非编号段落 = 义务指针（非规范正文、非第二声明）；`requirements.md:245` FR-015 同步。修复门 disposition #6 判 `fixed`，残留具名："E-7「规则 owner」与「索引全部 docs/」表述——均在 plan 级制品"（Residual deferrals #2）。
- 读域残留证据: `data-model.md:63` 原句未动："`owner = docs root index layer`：……规则 owner = create-docs Desired-State Baseline（按指针）；维护者 = `/speckit.docs` reconcile。"——与修复后 C-15 的「baseline 不是 R2 规则的所有权声明」直接相抵；`plan.md:105` T-002 的「裁决句与 Map 角色句只落 owner 页 R2 节」与 C-15 一致，不涉残留。
- 判定: 本域 E-7 未修复；具名延后 → `deferred`。注意：延后方案（按 C-15 改写 E-7）**不能**消除本轮 r2-a2-F001——改写后的正句仍属 SC-006 计数对象。
- 传播面: SC-002 裁决句定位与评审对「规则 owner」的引用口径。

## 二、第 1 轮 MEDIUM/LOW 残渣（本域，全部具名延后）

| r1 id | 严重级 | 读域残留（证据） | 四态 | 修复门承接 |
|-------|--------|------------------|------|-----------|
| a2-F003 | MEDIUM | `plan.md:16` / `data-model.md:63`「索引全部 docs/」分层语义未回写 | deferred | disposition a2-F003：owner 侧 fixed（FR-013/C-13/C-15），plan 级具名延后 |
| a2-F004 | MEDIUM | `plan.md:128` / `:267` / `:303` 的 91 / 95 / 99 分母未加换算注记 | deferred | disposition a2-F004：owner 侧 fixed（requirements § 现状锚点两套分母），plan 侧具名延后（Residual #2） |
| a2-F005 | MEDIUM | `feature-ref.md:72` SC-007 证据行仍无 `--only` 作用域 | deferred | disposition a2-F005：owner 侧 fixed（SC-007 同作用域），feature-ref 具名延后（Residual #2） |
| a2-F006 | MEDIUM | `feature-ref.md:66-67` SC-001/002 证据行未引度量口径 | deferred | disposition a2-F006：owner 侧 fixed，feature-ref 具名延后（Residual #2） |
| a2-F007 | MEDIUM | `plan.md:43` PA5 / `feature-ref.md:72,75` 失败名载体未回写 | deferred | disposition a2-F007：owner 侧 fixed（SC-010 含失败名集合差），plan/feature-ref 具名延后（Residual #2） |
| a2-F008 | LOW | `plan.md:16,18` / `feature-ref.md:15`「Readers/Purpose」名称未改 | deferred | disposition a2-F008：FR-012 已注明简称，plan/feature-ref 具名延后 |
| a2-F009 | LOW | `quickstart.md:13` 反引号嵌套未修 | deferred | 修复门具名延后（Residual #4：LOW、非规范示例） |

## 三、本轮新增 findings（修复引入 / 修复面一跳邻居）

### r2-a2-F001 · HIGH · F（兼 B）— SC-006 计数对象 × 例外集 (iv) 未分类 data-model：计数 = 1 不可判定

- artifact: `data-model.md:6`（自称例外 (iv)）· `data-model.md:63`（正面指派句）· 参照 `requirements.md:342`（例外集 (iv) 枚举）与 `requirements.md:343`（SC-006 计数对象）· `tasks.md:160`（T018 执行该计数）
- statement: 修复新增的 SC-006 计数对象规定：**一句正面把命名面指派为「全量机器可读索引」或其唯一 owner / 单一索引角色的句子**均计入（含描述式裁决句；句子级；**扫描范围 = repo scan；例外集同 (i)–(v)**；"任何第二条正面指派句即为违规"）。但例外集 (iv) 的枚举是「`.specify/specs/124-docs-pattern-discipline/` 下的 requirements / plan / tasks / contracts / checklists」——**不含 data-model / quickstart / feature-ref / research**。`data-model.md:63` 的首句 "`owner = docs root index layer`" 正是 (β) 描述式正面指派，按对象定义应计数；`data-model.md:6` 却自称「本文件……SC 度量口径例外 (iv)」。
- 真值分叉（两种读法均未被文本排除）: A. (iv) 为封闭枚举 → E-7 计入 → 计数 ≥ 2（owner 页裁决句 + E-7）→ SC-006 失败；B. (iv) 首短语「本特性自身的规格与设计制品」为开放类、破折号列表仅示例 → data-model 豁免 → 计数 = 1。对照：`plan.md:16` / `:105` 也含正面指派句，但 plan 在 (iv) 枚举内、豁免确定——恰证明计数结果取决于 (iv) 的闭合性。
- 为何未被具名延后处置: Residual #2 只延后 E-7「规则 owner」措辞的改写；按 C-15 改写后的 E-7 仍会以「索引面 owner（唯一）= docs 根索引层」成句——**句子形态不变则计数问题仍在**；SC-006 的成败取决于 (iv) 是否覆盖 data-model，与该句如何措辞无关。
- evidence（逐字）: `requirements.md:342` "(iv) 本特性自身的规格与设计制品——`.specify/specs/124-docs-pattern-discipline/` 下的 requirements / plan / tasks / contracts / checklists"；`:343` "扫描范围 = repo scan；例外集同 (i)–(v)。期望读数：计数 = 1（owner 页 R2 节的裁决句）；任何第二条正面指派句即为违规。"；`data-model.md:6` "本文件与规格同为设计来源（A-12、SC 度量口径例外 (iv)）"；`data-model.md:63` 首句同前。
- propagation_surface: T018 → `test-evidence/single-owner-readings.txt` → SC-006 计数证据 → `verification.md` 与评审。SC-006 是成功判据；按「不可判定的验收判据」记 HIGH（验证边界由编排者的独立验证器收敛）。
- cross-domain: no（判定证据全在读域内；requirements 仅作修复参照）。

### r2-a2-F002 · MEDIUM · F — plan 的单层包含句与修复后 FR-022 / C-20 的二层包含互斥

- artifact: `plan.md:31`（Constraints）· 参照 `requirements.md:258`（FR-022 二层级）· `contracts/wiring-and-scope.contract.md` C-20（三合取）· `tasks.md` Plan-Derived Coverage #28
- statement: `plan.md:31` 仍写 "变更集 MUST ⊆ Expected Artifact Set ⊆ 允许差异集 ①–⑩（SC-008）"——单层包含；修复后的 FR-022/C-20 改为 "变更集 ⊆ EAS **∪ 证据落点类**，且并集 ⊆ 允许差异集"（证据落点类 = 本 spec 子树 `test-evidence/` 与 `notes/` 子树 + spec 根 `coverage-baseline.txt`）。二者对同一对象（变更集包含关系）给出互斥判据：修复提交自身已写入 `test-evidence/analyze/a1-findings.md` 等 EAS 外证据文件，按 `plan.md:31` 判违规、按 C-20 判合规。Residual deferrals #2 未列该句。
- evidence: `plan.md:31` 原句；FR-022 原句；C-20 "可复算判据（三合取）"；对照 `plan.md:86` ④ "变更集 ⊆ 允许差异集 ①–⑩（Expected Artifact Set 逐成员归入）"——该句与三合取 ③ 相容，冲突仅在 `:31` 的中项合取。允许差异集 ① = spec 子树，故证据文件不触 SC-008 ③；缺陷在 EAS 层包含陈述。
- propagation_surface: SC-008 的评审/T029 口径（按 plan 读会误判证据文件越界）→ `verification.md`。
- cross-domain: no（锚点在本域；C-20/FR-022 作修复参照）。

### r2-a2-F003 · MEDIUM · F — I-05 / V-09 的基线比较缺方向，与修复后单向 current−baseline 规则不一致

- artifact: `data-model.md:99`（I-05）· `data-model.md:116`（V-09）· 参照 `requirements.md` FR-023 / C-21（"所有集合差单向 `current − baseline`；对称差不作判据"）· C-22.2 与 `tasks.md:93` T004（均显式 "方向 = `current − baseline`"）
- statement: 修复把基线比较方向写死为单向；但 I-05 "相对 E-8 名称级集合差为空" 与 V-09 "做名称级差 → 空" 均未写方向。按对称差读法，基线条目转合规（如 owner 页补声明使基线内「无声明」条目消失）会产生非空差 → 误判红；按单向差则属改善、不判红。Residual deferrals 未列此两行。
- evidence: I-05 / V-09 逐字；C-21 与 C-22.2 逐字；T004 "方向 `current − baseline`"。
- 缓解: 守卫实现输入（T004/C-22.2）已写死方向，故不升 HIGH；残留风险在按 data-model V 表实现或评审的读者。
- propagation_surface: 守卫 face 2 的基线断言 → SC-004 / SC-010 证据读数。
- cross-domain: no。

### r2-a2-F004 · LOW · F — E-8 把「测试失败名」section 归到 SC-007，与修复后 SC-007 / SC-010 的载体划分不符

- artifact: `data-model.md:69`（E-8 `section` 行）· 参照 `requirements.md:353` SC-007（仅镜像/副本漂移）· `:356` SC-010（"含测试失败名集合差；方向 = `current − baseline`"）
- statement: E-8 写 "`[orphans]` / `[no-declaration]` / `[broken-links]`（语料）与镜像/测试失败名（SC-007）"——把测试失败名归到 SC-007；修复后的 SC-007 只辖镜像/副本零新增漂移，测试失败名已明确归 SC-010。此为 a2-F007 修复面（SC-007/SC-010 载体拆分）的一跳邻居；Residual #2 具名了 plan PA5 与 feature-ref 行，未含 E-8。
- evidence: E-8 逐字；SC-007 / SC-010 逐字。
- propagation_surface: 冻结基线账本的结构（T001/T003）→ SC-010 证据指针。LOW（引注漂移，不影响判据成立）。
- cross-domain: no。

## 四、已排除候选（噪声控制记录，不立项）

- **V-08「直达」vs C-13 传递闭包**: 当源集 = 根入口 ∪ **全部** `index.md` 时，「任一索引节点的文件级直链」与闭包可达外延等价（索引节点恒在源集内；非索引节点不产生边），不构成互斥判据。
- **`data-model.md:35` / `quickstart.md:18` 的 Source 锚点 `SHOULD`**: 归 C-05.3 管辖（Source 指针行锚点仍 SHOULD）；修复后 C-14 的 MUST 只辖**跨文档引用锚点**，两对象不同，不构成 MUST/SHOULD 漂移。
- **C-08 的 B2 OSOT 限定句无机器检查**: `tasks.md:119` T010 已具名承接落文义务，内容句验证归评审维度——有承接，不立项。
- **quickstart S-3 / `feature-ref.md:32` / `plan.md:207` 的编辑前读数复述**: 均为带日期记录（OSOT 合法重复类）；C-21「基线位置唯一」辖 implement 冻结基线位置，不辖计划期 dated 记录复述。
- **E-3 / V-04 未列目录路径红与 fenced 豁免**: C-22.4 / T004 已完整承接 face-4 夹具清单；data-model 为投影而非互斥判据，按噪声底线不立项。

## 五、覆盖读数与域界

- 第 1 轮 C/H 四态（本域）: fixed 0 · deferred 2 · rejected 0 · open 0
- 第 1 轮 M/L 残渣（本域）: deferred 7 · rejected 0 · open 0
- 本轮新增: HIGH 1（r2-a2-F001）· MEDIUM 2（r2-a2-F002、F003）· LOW 1（r2-a2-F004）；category 全部为 F（F001 兼 B）
- 域内复用: 无——四文件全量重读
- 域外: requirements / contracts / tasks 仅作**修复参照**按需摘读（FR-004 表、C-04 / C-05.1 / C-13 / C-15 / C-20 / C-21 / C-22.2、SC-007 / SC-010、例外集 (iv) / SC-006 计数对象、T004 / T010 / T018），未对其重做检测判定；其所属包的表决归各自包。`checklists/`（H 面）、registry、`research.md` 主体、语料与其余契约条文未读。**未触碰域的复用声明：无**（本包不主张域外复用结论）。
- 跨域观察（不计入本包 findings，供编排者分流）: ① `requirements.md:369` SC-010 Source 行未载「测试失败名」读数（body 已含、Source 未含）；② 修复门 Residual #3 与 a1-F012 的 registry 滞后仍按具名延后处置。

## Anomalies

未发现异常。
