# analyze r3-a2 findings — 124-docs-pattern-discipline

- Package: `analyze-r3-a2` · Line: `124-docs-pattern-discipline` · Stage attempt: 3 · Date: 2026-12-11
- Mode: 严格只读（未修改制品、未提交、未派发、未写脊）；唯一写面 = 本文件
- 读域（四文件，全量重读）: `plan.md` · `data-model.md` · `quickstart.md` · `feature-ref.md`
- **域状态**: 四文件均被本轮修复提交 `e2e200a55` 触碰（最后触碰 = `e2e200a55`;`git diff fe1908097..HEAD -- <四文件>` 非空）→ **不主张复用**；按「全量重读 + 对第 2 轮结论逐条复验」执行
- 读域 blob（HEAD `e2e200a5`）: plan `a33393abb` · data-model `319076b5c` · quickstart `7e7aa6ac9` · feature-ref `ea20bd596`；工作树对该四文件干净
- 基线: 第 2 轮 `r2-a2-findings.md`（本域 C/H 三条 = a2-F001 / a2-F002 deferred + r2-a2-F001 HIGH；M/L 十条）· 修复记录 `repair-r2-gates.txt`（声称 13 条处置全部 fixed）· 修复提交 `e2e200a55`（写面 = plan 四文件 + contracts C-04/C-17/guard §评审维度 + tasks T002/T016/T024/T027/#2 + 证据）
- 口径: `skills/internal/analyze-artifacts/SKILL.md` + references（仅方法）；四态 = `fixed` / `deferred` / `rejected` / `open`（同 r2-a2 词表）

## 0. 头部统计

| 项 | 读数 |
|----|------|
| 第 2 轮本域 C/H（含 deferred） | 3（HIGH）：a2-F001、a2-F002（r1 deferred）+ r2-a2-F001（r2 new） |
| 四态计数 | **fixed 3 · deferred 0 · rejected 0 · open 0** |
| 第 2 轮本域 M/L 复核 | 10（a2-F003…F009 + r2-a2-F002/F003/F004）：fixed 10 · 残留 0 |
| 本轮新增 | **1**：MEDIUM 1（F 类，cross-domain: yes）；CRITICAL / HIGH / LOW = 0 |
| 域内复用 | 无（读域被本轮修复触碰，四文件全量重读） |

## 一、第 2 轮本域 CRITICAL/HIGH 四态判定

### a2-F001 · HIGH（r1；r2 = deferred）→ 四态 = `fixed`

- 第 2 轮残留: data-model E-2 的两问布尔句（`owner=none` 双归属）、I-02 旧三划分、quickstart S-1 旧分支措辞。
- 现状证据（读域内矛盾已消除）:
  - `data-model.md:24-25` 字段表 `owner` = 「路径 / `not-found` / `undecidable`——问 1 的三值结果；后两者分别落 S2 / S3（均 MUST NOT 入文）」；`:27` 判定段 = FR-004 唯一表：**S1**（找到 ∧ 是）具体事实、**找到 ∧ 否** → 非具体事实（允许）、**S2**（不存在）MUST NOT、**S3**（无法判定）MUST NOT（保守）；同句明写「表体与复核程序归 requirements FR-004，本文件不复述」。
  - `data-model.md:96` I-02 = S1/S2/S3 三态 + 问 2 仅在问 1 = 找到时求值 + 复核不一致按 S3——与 `requirements.md:224-226` FR-004 唯一表体逐行同构；`owner=none` 只出现在 `:27` 的修复注记引述中，不再构成分支。
  - `quickstart.md:10-23` S-1 按同一三态表重写（S1 / 找到∧否 / S2 / S3），示例围栏化。
- 判定: 双归属消除，三处读域 loci 与权威表体一致 → fixed。

### a2-F002 · HIGH（r1；r2 = deferred）→ 四态 = `fixed`

- 第 2 轮残留: `data-model.md:63`（旧）「规则 owner = create-docs Desired-State Baseline」等正面指派句与 C-15 所有权分层相抵。
- 现状证据: `data-model.md:63` 已改为纯指针表述——「该面的所有权裁决、`Documentation Map` 的角色边界与维护义务，**唯一规范表达**在 `docs/concepts/documentation-model.md` R2 节（按指针；分层口径读 requirements FR-015 / C-15）；本文件是投影，不复述、不指派、不构成第二声明」。原两处指派句（`owner = docs root index layer`、`规则 owner = create-docs …`）与「维护者 = reconcile」句均已删除；与 `requirements.md:245` FR-015、`contracts/navigation-index.contract.md:14` C-15 的分层（索引面 owner = docs 根索引层；R2 规则正文 owner = owner 页 R2 节；baseline 仅为其「根入口事实」的 owner）一致。
- 判定: 具名延后项已按 C-15 落地 → fixed。

### r2-a2-F001 · HIGH（r2 new）→ 四态 = `fixed`

- 第 2 轮命题: data-model 自称例外 (iv) 成员但 (iv) 枚举不含它；E-7 的 (β) 指派句按计数对象定义应计入 → SC-006 计数在封闭读法下 ≥2、不可判定。
- 现状证据（两条独立腿）:
  - **成员主张已删**: `data-model.md:6` 明写「本文件不主张例外集成员身份（requirements § 度量口径的例外集 (iv) 枚举不含本文件）」——与 `requirements.md:342` (iv) 枚举（requirements / plan / tasks / contracts / checklists）一致。
  - **句式腿成立**: `grep -n '全量机器可读索引\|单一索引\|唯一 owner\|single machine-readable' data-model.md` → 仅 `:6`（计数口径元陈述）与 `:119` V-12（地标描述，非指派句）；无「正面指派句」。E-7 首句仅逻辑视图组合定义（「根索引层 = 根入口与各区域索引节点的集合」），属 `requirements.md:343` 明示不计入的「根入口定义」类事实句；第二句为指针 + 否定元陈述。quickstart / feature-ref 同 grep 0 命中。
  - 结论: 例外集 (iv) 按封闭读法（扫描但计 0）或开放读法（豁免）均贡献 0；计数 = 1 由 owner 页裁决句单独承担（`requirements.md:343`；C-15 逐字裁决句），可达。
- 残余（域外，已具名）: `research.md:30` 的 (β) 形候选句由 `repair-r2-gates.txt` §G#1 具名（(iii) 候选 / 下一授权 pass），不在本域、不计入本包判定。
- 判定: fixed。

## 二、第 2 轮本域 MEDIUM/LOW 复核（全部 fixed，一行证据）

| id | 轮次 | 严重级 | 现状证据（读域） | 四态 |
|----|------|--------|------------------|------|
| a2-F003 | r1 | MEDIUM | `plan.md:16` 分层覆盖义务 + `data-model.md:58`（C-13 边规则）/`:63`（分层导航） | fixed |
| a2-F004 | r1 | MEDIUM | `plan.md:128` / `:267`（F6）/ `:303`（EP-006）三处分母换算（99 = 91 + 7 + 1；95 = 91 + 4），与 `requirements.md:77` 现状锚点一致 | fixed |
| a2-F005 | r1 | MEDIUM | `feature-ref.md:72` SC-007 行含两个 `--only` + 同作用域 + 方向 | fixed |
| a2-F006 | r1 | MEDIUM | `feature-ref.md:66-67` SC-001/002 行引度量口径（repo scan + 判别 (a)–(c) + 例外集 (i)–(v)） | fixed |
| a2-F007 | r1 | MEDIUM | `plan.md:43` PA5 载体拆分（测试失败名 → SC-010 侧 / 镜像失败对 → SC-007 侧）；`feature-ref.md:75` 含失败名集合差 + 方向。**落点残余并入本轮 r3-a2-F001** | fixed |
| a2-F008 | r1 | LOW | `plan.md:16,18`、`feature-ref.md:15` 三处简称 + 逐字形（`**Readers**:` / `**Reading scenario**:`） | fixed |
| a2-F009 | r1 | LOW | `quickstart.md:14-16` 示例围栏化；`:23` 围栏判定口径（FR-005(f)） | fixed |
| r2-a2-F002 | r2 | MEDIUM | `plan.md:31` 二层包含（EAS ∪ 证据落点类 ⊆ 允许集，三合取按 C-20） | fixed |
| r2-a2-F003 | r2 | MEDIUM | `data-model.md:99`（I-05）/`:101`（I-07）/`:116`（V-09）均含单向 `current − baseline` | fixed |
| r2-a2-F004 | r2 | LOW | `data-model.md:69`（E-8）镜像失败对 → SC-007 / 测试失败名 → SC-010 | fixed |

## 三、本轮新增 findings

### r3-a2-F001 · MEDIUM · F（cross-domain: yes）— 测试失败名基线的落点：权威要求 `test-evidence/`，plan PA5 + 框架路径指向 spec 根 / 状态脊

- artifact（本域锚点）: `plan.md:43`（PA5：全量 `--names-out` E2 行写入状态脊；测试失败名基线供 SC-010 测试侧读数）· 参照 `feature-ref.md:75`（SC-010 证据行）· 域外: `requirements.md:345`、FR-023（`requirements.md:259`）、`tasks.md:21`（DoD-4）、`tasks.md:81`（T001 指针委托）、`contracts/wiring-and-scope.contract.md:14`（C-21）、`.specify/skills/sdd-loop-driver/references/efficiency-model.md:91,96`、`.specify/skills/internal/implement-feature/SKILL.md:205`
- statement: 权威两处把**测试失败名基线**要求为「记录于 `test-evidence/`」：`requirements.md:345`「…镜像失败对与测试失败名基线 MUST 在编辑前一次性采集并记录于 `test-evidence/`」；`tasks.md:21` DoD-4「冻结基线（孤儿 / 无声明 / 既有 broken-link / 镜像失败对 / 测试失败名）编辑前具名采集于 `test-evidence/`」。但执行链的实际落点为**框架 owner 的路径**：efficiency-model §2（自称「证据路径拼写本节唯一 owner」）把失败名单文件固定为 `<spec-dir>/baseline-failed.txt` 与 `<spec-dir>/final-failed.txt`（spec 根，非 test-evidence/）；T001 以指针把「失败名基线的路径与冻结动作」整体委托给 implement-feature SKILL § Test runs（`SKILL.md:205` 同路径）；本域 PA5 将 SC-010 测试侧基线的载体钉为**状态脊 E2 行**。叠加结果：五类冻结基线中四类落在 `test-evidence/`（语料三清单 → `docs-pattern-baseline.md`；镜像失败对与 reader 面 → `pre-change-measurements.md`），唯测试失败名不在。
- 后果: T027「冻结基线诚实性」评审与 DoD-4 复检按权威在 `test-evidence/` 查找测试失败名基线将找不到；T030 的 `test-evidence/relative-criteria.txt` 在 T026 绿跑**之后**才记录失败名集合与 `comm -13` 比较，不满足「编辑前…记录于 test-evidence/」的时点要求。另 `requirements.md:369` SC-010 Source 行只列「冻结基线文件；变更前后孤儿/无声明集合差读数」，未载测试失败名读数（r2 已作跨域观察，仍未处置，与本条同族）。
- 为何未被既有处置吸收: `repair-r2-gates.txt` §B R2-a2-F002 后的 a2-F007 处置（§A#7）判「拆分 fixed」——拆分成立，但未触及落点；`r2-a3-findings.md:53` 对 a3-F008 的 resolved 结论（「DoD-4 不再冲突」）只覆盖镜像 / reader 腿，未覆盖测试失败名腿。
- 两种读法均未被文本排除（故只报不移，归编排者裁定）: A. 权威字面优先 → pre-edit 阶段把失败名清单（或冻结副本 + 摘要）也记入 `test-evidence/`（改 T001/T030 或补任务）；B. 框架 owner 优先 → 修订 `requirements.md:345` / FR-023、`tasks.md:21` DoD-4 与 C-21 的 `test-evidence/` 作用域，显式把测试失败名委托给框架路径（改 requirements / tasks / contracts——均在本包读域之外）。
- 缓解: 失败名单的冻结时点（implement 起点、首个任务前）与比较判据（名称级、单向）均已由效率槽位与 C-21/PA5 钉住；缺的是「位置」而非「时点或判据」。
- propagation_surface: T027 基线诚实性评审 → DoD-4 复检 → SC-010 证据指针 → `verification.md`。

## 四、已排除候选（噪声控制记录，不立项）

- **`quickstart.md:64`（S-4 收束句）「名称级集合差，差为空」未写方向**: 期望句复述目标而非判据；单向规则由 `requirements.md:345` + C-21 全局拥有，S-3（`:54`）已显式写方向；无机器承接对称差读法，不立项。
- **`plan.md:71`（XIV）「design 投影按『无正面指派句』移出计数对象」**: 「design 投影」在 `data-model.md:6` 自述中特指本文件（并带「见 data-model.md 头部注记」指针）；research 的 (β) 候选句由 `repair-r2-gates.txt` §G#1 以 (iii) 具名处置，不构成该句的反例。
- **`data-model.md:69`（E-8）section 域含镜像 / 测试项 vs `quickstart.md:61`（S-4 前提 2）基线文件三节**: E-8 是 Frozen Baseline 逻辑实体（多载体），S-4 描述语料载体文件；`plan.md:43` PA5 已给出载体分派，不构成互斥判据。
- **`feature-ref.md:75` SC-010「冻结基线」未点名状态脊载体**: 并入 r3-a2-F001 陈述，不另计。
- **`plan.md:32`「规格子树 6 份 plan 产物（5 契约）」为估算行**: 制品集权威 = EAS 27 成员（`plan.md:173-201`，本轮未变）；估算措辞不产生判定分支。

## 五、覆盖读数与域界

- 第 2 轮本域 C/H 四态: fixed 3 · deferred 0 · rejected 0 · open 0
- 第 2 轮本域 M/L 复核: fixed 10 · 残留 0
- 本轮新增: CRITICAL 0 · HIGH 0 · MEDIUM 1（r3-a2-F001，cross-domain: yes）· LOW 0
- 域内复用: 无——四文件被 `e2e200a55` 触碰，全量重读
- 域外（仅修复参照按需摘读）: `requirements.md`（FR-004 表 :220-229、FR-013 / FR-015 / FR-022 / FR-023、§ 度量口径 :336-345、现状锚点 :77、SC-007 / SC-010 与 Source 行）、`contracts/`（C-04 / C-13 / C-15 / C-17 / C-20 / C-21 / C-22.2/3）、`tasks.md`（DoD-4、T001 / T002 / T004 / T016 / T018 / T030）、`research.md:30`（残余核对）、efficiency-model 与 implement-feature SKILL（路径核对）。未读: `checklists/`、registry、其余契约条文、语料。**未触碰域的复用声明：无**（本包不主张域外复用结论）。
- 跨域观察（不计入本包 findings，供编排者分流）: ① `requirements.md:369` SC-010 Source 行仍未载「测试失败名」读数（body 已含）——与本包 MEDIUM 同族；② `requirements.md` SC-007 正文「逐对相同」与 § 度量口径「对称差不作判据」的措辞张力属 r2-a1 已立 finding（a1 域）；本域 `feature-ref.md:72` 已按单向方向书写，不构成第二读法。

## Anomalies

未发现异常。
