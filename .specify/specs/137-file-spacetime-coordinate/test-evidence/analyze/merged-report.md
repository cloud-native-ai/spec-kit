# analyze 合并报告 — 137-file-spacetime-coordinate

- **Run**: `r20261223T031800Z-137a` · stage `analyze` · unit `skill:analyze-artifacts`
- **归并时点**: 2026-12-23 · worktree HEAD `53c726b74e0e8e25ea9f2a14573f63757ac78611`（repair-r4 后）
- **输入（只读，未改写）**: `test-evidence/analyze/{a1,a2,a3}-findings.md`（R1）；`r2-{a1,a2,a3}-findings.md`、`r3-{a1,a2,a3}-findings.md`、`r4-{a1,a2,a3}-findings.md`、`r5-{a1,a2,a3}-findings.md`；`verify-h1.md`、`verify-h2.md`、`verify-r2.md`、`verify-r3.md`、`verify-r4.md`；`repair-r1.md`…`repair-r4.md`；`test-evidence/repair-r1-gates.txt`…`repair-r4-gates.txt`；`test-evidence/{coverage-accounting.txt,plan-derived-coverage.txt,eas-snapshot-a7e29a69f.txt,fact-impact-sweep.txt}`。
- **写面声明**: 本报告是 analyze 唯一合并分析报告；仅归并已验证的检测/验证/修复记录，不改写输入 findings/verdict/repair 记录，不触碰任何规格制品（requirements / plan / contracts / tasks / data-model / research / quickstart / feature-ref / checklists 零触碰；repair-r1…r4 的改动已分别提交于 `c37ec947a` / `e10a1cd01` / `adb5afccc` / `53c726b74`）。
- **最终门判定**: **PASS**（R5 新增经确认 CRITICAL/HIGH = 0；先前全部 18 条经确认 HIGH 均已修复闭合；18 = 7 + 4 + 5 + 2）。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | worker 包 | 新增 C | 新增 H | 新增 M | 新增 L | 合计 | 独立验证波 sent / confirm / downgrade / reject | repair 关闭 | 累计 residue（按 repair 文件记录） |
|---|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | 7 | 15 | 9 | 31 | 7 / 7 / 0 / 0（`verify-h1` 4 + `verify-h2` 3） | `repair-r1`（`c37ec947a`）：7/7 confirmed HIGH + 2 MEDIUM | 22（MEDIUM 13 / LOW 9；R1 单独清单） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 4 | 11 | 14 | 29 | 4 / 4 / 0 / 0（`verify-r2`） | `repair-r2`（`e10a1cd01`）：4/4 confirmed HIGH + 1 可选 MEDIUM | 24（MEDIUM 10 / LOW 14；`repair-r2` 基线） |
| R3 | r3-a1 → r3-a2 → r3-a3 | 0 | 6 | 19 | 8 | 33 | 6 / 5 / 1 / 0（`verify-r3`；`r3-a3-F001` → MEDIUM） | `repair-r3`（`adb5afccc`）：5 confirmed HIGH + 1 downgraded MEDIUM | 51（MEDIUM 29 / LOW 22 = 24 + R3 新 27） |
| R4 | r4-a1 → r4-a2 → r4-a3 | 0 | 2 | 7 | 12 | 21 | 2 / 2 / 0 / 0（`verify-r4`；另顺带报告 2 sibling） | `repair-r4`（`53c726b74`）：2 confirmed HIGH + 2 sibling | 70（MEDIUM 36 / LOW 34 = 51 + R4 新 19） |
| R5 | r5-a1 → r5-a2 → r5-a3 | 0 | 0 | 8 | 5 | 13 | 无需验证波（R5 raw C/H = 0） | —（无 R5 HIGH 待修） | **83（MEDIUM 44 / LOW 39 = 70 + R5 新 13）** |
| **合计** | 15 个 worker 包 | **0** | **19** | **60** | **48** | **127** | **19 / 18 / 1 / 0** | 4 份修复提交：**18/18 confirmed HIGH 闭合**（+ 4 个额外 MEDIUM/sibling） | **83 条 open M/L（44 MEDIUM / 39 LOW），全部 `deferred`** |

> 计数口径说明：R1 的 22 条 residue 为 `repair-r1.md` §9 单独记录；`repair-r2.md` §7 以 R2 新 findings（25 条非 HIGH − 1 条关闭 = 24）作为“未修 findings 转 implement”基线，`repair-r3.md` §5 与 `repair-r4.md` §4 沿用该链（24 → 51 → 70，即 R2 全量复跑对 R1 residue 的重判/吸收口径）。本报告终态采用该链 + R5 新 13 条 = **83**；R1 的 22 条不再额外叠加以免与 R2 重报 id 重复计数（见 §5 注）。

### 1.1 逐轮逐 worker findings 计数（从各 findings 文件汇总表逐项复核）

| 轮次 | worker | CRITICAL | HIGH | MEDIUM | LOW | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 2 | 3 | 6 | 11 |
| R1 | a2 | 0 | 2 | 6 | 2 | 10 |
| R1 | a3 | 0 | 3 | 6 | 1 | 10 |
| R2 | r2-a1 | 0 | 0 | 2 | 3 | 5 |
| R2 | r2-a2 | 0 | 3 | 4 | 7 | 14 |
| R2 | r2-a3 | 0 | 1 | 5 | 4 | 10 |
| R3 | r3-a1 | 0 | 0 | 7 | 4 | 11 |
| R3 | r3-a2 | 0 | 5 | 5 | 1 | 11 |
| R3 | r3-a3 | 0 | 1 | 7 | 3 | 11 |
| R4 | r4-a1 | 0 | 0 | 2 | 3 | 5 |
| R4 | r4-a2 | 0 | 2 | 2 | 5 | 9 |
| R4 | r4-a3 | 0 | 0 | 3 | 4 | 7 |
| R5 | r5-a1 | 0 | 0 | 2 | 1 | 3 |
| R5 | r5-a2 | 0 | 0 | 3 | 3 | 6 |
| R5 | r5-a3 | 0 | 0 | 3 | 1 | 4 |
| **合计** | 15 | **0** | **19** | **60** | **48** | **127** |

## 2. 验证波统计（Validation waves）

### 2.1 逐验证器 confirm / downgrade / reject 与 verdict 文件指针

| 验证器 | 轮次 · 域 | 被验证 finding | sent | confirm | downgrade | reject | verdict 文件指针 |
|---|---|---|---|---|---|---|---|
| `verify-h1` | R1 · a1+a2 | `a1-F001`, `a1-F002`, `a2-F001`, `a2-F002` | 4 | 4 | 0 | 0 | `test-evidence/analyze/verify-h1.md`（§ 汇总：confirm 4 / downgrade 0 / reject 0；去重后独立 HIGH 缺陷 3，`a1-F002` ≡ `a2-F002` 同根） |
| `verify-h2` | R1 · a3 | `a3-F001`, `a3-F002`, `a3-F003` | 3 | 3 | 0 | 0 | `test-evidence/analyze/verify-h2.md`（§ 汇总：confirm 3 / downgrade 0 / reject 0） |
| `verify-r2` | R2 · a2+a3 | `r2-a2-F001`, `r2-a2-F002`, `r2-a2-F003`, `r2-a3-F001` | 4 | 4 | 0 | 0 | `test-evidence/analyze/verify-r2.md`（§ 汇总：confirm 4 / downgrade 0 / reject 0；`r2-a2-F002` 给出分层消解方向） |
| `verify-r3` | R3 · a2+a3 | `r3-a2-F001`…`r3-a2-F005`, `r3-a3-F001` | 6 | 5 | 1（`r3-a3-F001` → MEDIUM） | 0 | `test-evidence/analyze/verify-r3.md`（§ 汇总：confirm 5 / downgrade 1 / reject 0） |
| `verify-r4` | R4 · a2 | `r4-a2-F001`, `r4-a2-F002`（另顺带扫描 2 sibling：E-06/C-10/C-20 hash 动作面、E-04 resolve 失败形状） | 2 | 2 | 0 | 0 | `test-evidence/analyze/verify-r4.md`（§ 汇总：confirm 2 / downgrade 0 / reject 0；2/2 severity_after HIGH） |
| **合计** | 5 次子派发 | 19 条 raw HIGH | **19** | **18** | **1** | **0** | **downgrade 率 1/19 ≈ 5.3% · reject 率 0%** |

### 2.2 验证器子派发判死边界读数（从 raw 日志计算）

| verifier_id | requested_wall_clock_s | wall_clock_start（epoch，raw `.ts.jsonl` 首事件） | elapsed_s（末−首） | events_since_last_verdict（raw 行数） | result / cause / fallback_line | raw 日志指针 |
|---|---|---|---|---|---|---|
| `verify-h1` | 720 | 1798002951 | 116 | 83 | `verdict` / `na` / `na` | `.specify/.tmp/sdd-loop/tmp/137-file-spacetime-coordinate/raw-137-file-spacetime-coordinate-verify-h1.jsonl`（+ `.ts.jsonl`） |
| `verify-h2` | 720 | 1798002951 | 120 | 103 | `verdict` / `na` / `na` | 同目录 `raw-137-file-spacetime-coordinate-verify-h2.jsonl`（+ `.ts.jsonl`） |
| `verify-r2` | 720 | 1798004374 | 233 | 119 | `verdict` / `na` / `na` | 同目录 `raw-137-file-spacetime-coordinate-verify-r2.jsonl`（+ `.ts.jsonl`） |
| `verify-r3` | 720 | 1798006056 | 191 | 106 | `verdict` / `na` / `na` | 同目录 `raw-137-file-spacetime-coordinate-verify-r3.jsonl`（+ `.ts.jsonl`） |
| `verify-r4` | 720 | 1798008313 | 217 | 78 | `verdict` / `na` / `na` | 同目录 `raw-137-file-spacetime-coordinate-verify-r4.jsonl`（+ `.ts.jsonl`） |

- `elapsed_s` 范围 **116–233 s**，全部低于 `requested_wall_clock_s=720`；`events_since_last_verdict` 范围 **78–119**（> 0）；5/5 `result=verdict`、`cause=na`、`fallback_line=na` → **无判死 / 无回退**。
- 上述 5 行已写入 `test-evidence/analyze.jsonl`（`row_type=verifier-dispatch`，`evidence_ptr` 指向对应 `test-evidence/analyze/verify-*.md`）。
- 验证器独立性：5 个验证器均为 fresh-context 只读子代理，与检测 worker 不重叠；每条 finding 一份 verdict；`evidence_supported` / `evidence_not_supported` 边界字段见各 `verify-*.md` 原文（本归并仅引用计数与 verdict，不重判严重级）。

## 3. 修复闭合矩阵（Repair closure matrix）

### 3.1 18 条经确认 HIGH 逐轮闭合

| 轮次 | 经确认 HIGH（confirmed） | repair 提交 | 关闭证据 | 同轮额外关闭（MEDIUM / sibling） |
|---|---|---|---|---|
| R1 | 7 条：`a1-F001`, `a1-F002`, `a2-F001`, `a2-F002`, `a3-F001`, `a3-F002`, `a3-F003` | `c37ec947a`（repair-r1） | `repair-r1.md` §1–§6、§9（7/7 confirmed HIGH + 2 MEDIUM 已关闭）；`repair-r1-gates.txt` 全门 rc=0 | 2 MEDIUM：`a3-F005`（变异演练目标）、`a3-F006`（close-out 身份语义） |
| R2 | 4 条：`r2-a2-F001`, `r2-a2-F002`, `r2-a2-F003`, `r2-a3-F001` | `e10a1cd01`（repair-r2） | `repair-r2.md` §7 关闭矩阵（4/4 confirmed HIGH Closed）；`repair-r2-gates.txt` 全门 rc=0 | 1 MEDIUM：`r2-a3-F002`（`[blockedBy:]` 传递闭包，61/61 reachable from T061） |
| R3 | 5 条：`r3-a2-F001`…`r3-a2-F005` | `adb5afccc`（repair-r3） | `repair-r3.md` §2、§3（5/5 confirmed HIGH + 1 downgraded MEDIUM 已关闭；自洽扫描 0 残留）；`repair-r3-gates.txt` 全门 rc=0 | 1 downgraded MEDIUM：`r3-a3-F001`（verify-r3 downgrade） |
| R4 | 2 条：`r4-a2-F001`, `r4-a2-F002` | `53c726b74`（repair-r4） | `repair-r4.md` §1–§2（2/2 confirmed HIGH + 2 sibling 已关闭；三项自洽扫描清零）；`repair-r4-gates.txt` 全门 rc=0 | 2 sibling：E-06/C-10/C-20 hash 动作面、E-04 resolve 失败形状 |
| **合计** | **18 条 confirmed HIGH** | 4 个 repair 提交 | **18/18 闭合**（0 unresolved / 0 partial） | 4 项额外关闭 / sibling |

### 3.2 关键修复（贯穿四轮的核心一致性修复）

1. **R1 — 单一真源与术语/协议收敛（`repair-r1`，`c37ec947a`）**：关闭值域副本冲突（引擎“最小发射条件表”改为每次动作前经 `declaration_reader.py` 读取声明事实所得的单一真源，代码不得硬编码第二份对外值域副本）；关闭全角括号术语（首选术语统一半角 `文件时空坐标(File Space-Time Coordinate)`，全链重钉）；修复 last-`@` 切分下文本 reflog 拒绝失效（hash 合法性追加禁用 `{`/`}`）；补齐 E2 baseline 槽位任务、RS `joint_acceptance` 字段与 close-out 顺序（candidate tree C → close-out tree B）。
2. **R2 — 分层事实校验（A1/A2/B）与 Sweep 覆盖（`repair-r2`，`e10a1cd01`）**：确立三层声明事实校验 —— **层 A1** CLI 用法/选项矩阵（fact 加载前，`--action` 合法选项域可硬编码）、**层 A2** schema/键集/类型 + 协议标量常量（`file://`/`@`/0/1/2 必须校验）、**层 B** 运行时发射/分类词表仅来自该次 fact 读取且禁止硬编码并行成员表或集合相等断言；同步修复 `format` 不可达前缀分支（前缀级拒绝归 `parse`/`resolve`/`check`，`format` 仅结构化拒绝面）。
3. **R3 — 整体一致性（`repair-r3`，`adb5afccc`）**：全局确立四个关键区分 —— ① **文本形态（三部分）vs 结构化形态（两键 `{filepath, hash}`）**；② **各动作结构化输入面权限**（`parse`/`check` 仅文本禁 `--structured`、`format` 仅结构化、`resolve` 文本或结构化）；③ **CLI 用法层 vs 运行时发射层**（A1/A2 vs B 三分层）；④ **错误消息 taxonomy**（`missing scheme prefix 'file://'` / `selector is not part of a file coordinate` / `unsupported temporal expression` / `unsafe-path` / schema 级 exit 2 分工）；同时把 **Fact Impact Sweep 扩至 F-12**（旧错误消息模板组，raw 56、未命中 F-1…F-11 37 行；纳入唯一新增节点 `test_pin_audit_compatibility_unchanged`），完成全局自洽扫描 0 残留。
4. **R4 — 成功/失败形状、小写范围与 hash 动作面（`repair-r4`，`53c726b74`）**：data-model E-04 明确 resolve/check 成功记录 `result` 固定为 `resolved`、失败走独立失败记录形状并带 `message`（无 success-only 字段）；C-32「小写」限定于 Git 对象标识（`commit`/`blob`），`filepath`/`locator`/`hash` 按 C-03/C-09 原样保真、不做大小写折叠；E-06/C-10/C-20 按动作面拆分 hash 校验（`format` 完整小写 40/64 位 `[0-9a-f]`；`resolve` 施 E-03/C-05 词法三类，大写/混合 hex 属 `mutable-ref`）；补 E-04 resolve 定位符失败/环境失败形状。

## 4. 最终门判定（Gate verdict）

- **判据**：最终轮 R5 新增经确认 CRITICAL/HIGH = 0，且先前全部 confirmed HIGH 均已修复闭合。
- **读数**：
  - **R5 raw C/H = 0**（r5-a1: 0/0；r5-a2: 0/0；r5-a3: 0/0），无新增 CRITICAL/HIGH 需要验证器确认 → **R5 new confirmed C/H = 0**；
  - **先前 confirmed HIGH = 18**（R1 7 + R2 4 + R3 5 + R4 2），经 4 个 repair 提交全部关闭（`repair-r1.md`: 7/7、`repair-r2.md`: 4/4、`repair-r3.md`: 5/5、`repair-r4.md`: 2/2）；
  - 4 个 repair 确定性门（`repair-r{1..4}-gates.txt`）全部 rc=0；R5 三个 worker 独立复核确认 repair-r4 的 2 HIGH + 2 sibling 已闭合。
- **附加验证**：R5 worker 独立复算 52 条款连续（16/21/15）、9 类结果闭集、fact 6 键 + `canonical_form_tokens` 2 键、`contract.yaml` 122 行、EAS 27 成员与 `list_sha256=a7e29a69f…`、任务依赖闭包 61/61、overlap 35 条逐条裁决、135/136 只读与不载体改动、`**Input**` 195 字符 / 423 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898` 不变。
- **判定**：**analyze 门 PASS**。开放 M/L residue（83 条）不阻断门，全部 `deferred` 转 implement 关注（analyze 门仅 CRITICAL/HIGH 阻挡）。

## 5. 开放 MEDIUM/LOW residue 清单（转 implement 关注）

**终态开放 M/L = 83 条（MEDIUM 44 / LOW 39）** = `repair-r4.md` §4 carried **70**（MEDIUM 36 / LOW 34）+ R5 新未闭合 **13**（MEDIUM 8 / LOW 5）。**全部 `disposition = deferred`**（理由：analyze 门仅统计 CRITICAL/HIGH；R5 新增经确认 C/H = 0 且 18 条 confirmed HIGH 全闭合，M/L 不阻断门，转 implement 关注）；**无 `rejected`**；已 `fixed` 项不重复计入。

> **计数边界注**：`repair-r1.md` §9 另行记录 R1 residue 22 条（MEDIUM 13 / LOW 9），未在 `repair-r2.md` §7 的 24 条基线中叠加（R2 为 repair-r1 后全量复跑，重判/重报 R1 residue 同型缺陷并采用 R2 基线；`repair-r3.md` §5 与 `repair-r4.md` §4 的累计链为 24 → 51 → 70）。本报告终态采用 repair 链 + R5 = 83，避免与 R2 重报 id 重复计数；R1 原始 residue 22 条仍以 `repair-r1.md` §9 逐项清单与 `analyze/a{1,2,3}-findings.md` 为详表指针（若按各轮 raw M/L 不重叠口径另行累加则为 105 条，属口径差异已披露，不改变任何 disposition）。

### 5.1 逐轮 residue 计数（复算）

| 轮次 | 新增 findings（C/H/M/L） | 本轮关闭（非 HIGH） | 本轮新增未闭合 M/L | repair 文件累计 residue |
|---|---|---|---|---|
| R1 | 31（0/7/15/9） | 2 MEDIUM（`a3-F005`, `a3-F006`） | 22（13 M / 9 L） | 22（R1 单列，见上注） |
| R2 | 29（0/4/11/14） | 1 MEDIUM（`r2-a3-F002`） | 24（10 M / 14 L） | 24（R2 基线） |
| R3 | 33（0/6/19/8） | 1 downgraded MEDIUM（`r3-a3-F001`） | 27（19 M / 8 L） | 51（29 M / 22 L） |
| R4 | 21（0/2/7/12） | 0（2 confirmed HIGH + 2 sibling） | 19（7 M / 12 L） | 70（36 M / 34 L） |
| R5 | 13（0/0/8/5） | 0 | 13（8 M / 5 L） | **83（44 M / 39 L）** |

### 5.2 R5 新开放 MEDIUM/LOW（13 条，`disposition=deferred`）

| finding_id | severity | 主题（一句话，不复制全文） |
|---|---|---|
| `r5-a1-F002` | MEDIUM | `requirements.md:193` FR-004 括注对已存在但非普通文件（树/符号链接/gitlink）写 `path-absent`，与 FR-011/C-13 的 `not-a-file` 分类字面不一致 |
| `r5-a1-F003` | MEDIUM | `plan.md:236` Fact Impact Sweep 节缺 16 接线源实测指针，`plan.md:395` EP-007 误引 `F-4/F-5`（实际在 `fact-impact-sweep.txt` § Additional 16 wiring-source measurement） |
| `r5-a2-F001` | MEDIUM | `data-model.md:77-79,186` E-04/V-15 缺 `check` 环境失败信封形状（C-24 已定义），且失败 `result` 允许集合未区分定位符级/环境级 |
| `r5-a2-F002` | MEDIUM | C-08/C-10/C-20/C-25 对 `format` 遇 C-05 非法 hash token（如 `HEAD@{1}`、`a:b`）的消息模板归属未钉死（`unsupported temporal expression` vs `non-canonical temporal component`） |
| `r5-a2-F003` | MEDIUM | `plan.md:378` 将 `a/%2e%2e/b` 零转义字面重钉与 `..` 路径安全 `unsafe-path` 断言混在同一句，未拆分两输入（与 C-03 冲突） |
| `r5-a3-F001` | MEDIUM | `tasks.md:86` Allowed-delta note 称 `.specify/glossary.md` 非 EAS 成员且不在 33 行映射内，与 plan EAS 第 19 行、快照、tasks 第 19 行矛盾（实际由 T016 认领） |
| `r5-a3-F002` | MEDIUM | `feature-ref.md:107` 归属结论称「除 135 外无其他 spec 对共享交付根主张 same-path」，与同段 20 条 framework-map same-path（其中 19 条非 135）自相矛盾 |
| `r5-a3-F003` | MEDIUM | 两载体仍记 repair-r1 前 tasks 读数（60 任务 / Setup 3 / task=60 / files=11），与当前 61 任务（Setup 4 / task=61 / files=12）不一致；本归并 analyze 注记已校正新读数（旧记录不改写） |
| `r5-a1-F001` | LOW | `plan.md:85` T-001 `escape_leader` 应为 `escape_lead`，「owner/fact/act」截断应为 `owner/fact/engine` |
| `r5-a2-F004` | LOW | C-06/C-37 的 selector 泛化措辞缺 `<hash>` 位置限定（与 C-03/C-05 字面张力） |
| `r5-a2-F005` | LOW | `plan.md:57,236,449` 把「3 声明消费者守卫无需重钉」归为 brief 预判不符（brief 实际预告既有消费者不被破坏） |
| `r5-a2-F006` | LOW | `data-model.md:28,139,143` E-02 漏 `{`/`}` 字面列举；E-09 两行触发清单漏「ref 不存在」/「非目录」 |
| `r5-a3-F004` | LOW | `plan.md:395` EP-007 与 `feature-ref.md:12` 引用 16 接线源实测指向 `F-4/F-5`，实际在 `fact-impact-sweep.txt` 附加节 |

### 5.3 Carried residue（70 条，代表性 id / 主题；明细见各轮 findings 与 `repair-r{1..4}.md`）

- **R4 carried（19 条：7 M / 12 L）**：`r4-a1-F001`/`F002`（FR-002 owner 旧章节名「变体」措辞 / FR-002/FR-014 Feature 编号措辞 vs C-43 client-neutral）；`r4-a2-F003`（`format` 词法非法 hash 的消息优先级，与 `r5-a2-F002` 同主题）、`r4-a2-F004`（C-42 首选术语规范 vs C-47 零改动接线源 `implement.md` 旧术语 bullet）；`r4-a3-F001`（glossary EAS 附注，与 `r5-a3-F001` 同主题）、`r4-a3-F002`（feature-ref overlap 结论句，与 `r5-a3-F002` 同主题）、`r4-a3-F003`（T058 smoke 命令形态）；其余 LOW 涉及 E-02/E-09 摘要清单、resolve 零输入消息模板、finding 集一致措辞、glossary/overlap 归类等（见 `analyze/r4-a{1,2,3}-findings.md`）。
- **R3 carried（27 条：19 M / 8 L）**：以消息模板/形状摘要、文档说明陈旧、glossary/overlap 措辞、T055 范围闭合时点、任务调用标志、事实/登记措辞边界等为主（`analyze/r3-a{1,2,3}-findings.md`）；`r3-a3-F001` 已在 repair-r3 关闭，不计入。
- **R2 carried（24 条：10 M / 14 L）**：`r2-a1-F001`/`F002`（requirements 与 plan 的措辞/边界）、`r2-a1-F003`–`F005`；`r2-a2-F004`–`F007` / `F008`–`F014`；`r2-a3-F003`–`F006` / `F007`–`F010`（blockedBy 闭包 `r2-a3-F002` 已关闭）；主题集中在 Scope-closure 最终树复测、调用标志一致性、README/文档摘要与事实键集措辞（见 `analyze/r2-a{1,2,3}-findings.md`）。
- **R1 carried（22 条：13 M / 9 L，`repair-r1.md` §9 单列）**：`a1-F003`–`F005`（措辞/语义边界）、`a2-F003`–`F008`（协议语义边界/测试调用标志/时点漂移）、`a3-F004`/`F007`/`F008`/`F009`（依赖闭包已由 R2 重报并关闭；SC-010 时点口径、`--serial`/`--workers 4` 标志、最终树 scope-closure 复测）及对应 LOW（见 `repair-r1.md` §9）。

**disposition**：以上 83 条终态开放 M/L 全部 `deferred`（转 implement 关注）；建议在 implement 前顺手修正 `r5-a3-F001`（glossary EAS note）、`r5-a3-F002`（overlap 结论句）、`r5-a2-F003`（`%2e%2e` 夹具拆分）、`r5-a1-F002`（FR-004 分类措辞）等说明层歧义，避免误导范围闭合/消息模板断言。

## 6. 报告面：Coverage / Feature Linkage / Constitution / Metrics

### 6.1 Coverage Summary

| 维度 | 读数（复算） | 判定 |
|---|---|---|
| **FR 覆盖** | **22/22**（FR-001…FR-022 连续；`account-clause-coverage` FR claimed 22 / uncovered 0） | 100% |
| **SC 覆盖** | **10/10**（SC-001…SC-005 `final`、SC-006…SC-010 `supporting`；plan 验收覆盖表 10/10 场景单元解析到 US 标题） | 100% |
| **契约条款** | **52/52**（C-01…C-52 连续无缺号/无重复：`coordinate-grammar` 16 / `engine-interface` 21 / `declaration-and-wiring` 15；`[green:]` 认领 52 唯一、每契约行序严格递增） | 一致 |
| **Tasks / 覆盖行** | **61 任务**（T001…T061；repair-r1 后 60→61：Setup 4 / Foundational 9 / US1 5 / US2 5 / US3 5 / US4 10 / US5 14 / US6 4 / Polish 5）；Tests Mode ON（宪法 IV）；Plan-Derived Coverage 33 行 = 27 EAS + 6 affected pinned-test 文件；`[blockedBy:]` 无环且 61/61 reachable from T061 | 通过 |
| **EAS 成员** | **27 成员** = 10 standard-spec-stage + 9 feature-delivery + 6 pinned-test + 2 lifecycle-target；冻结快照 `test-evidence/eas-snapshot-a7e29a69f.txt`（`member_count: 27`，`list_sha256: a7e29a69f1e571a14f943d6ed210be3eb6c6a65479d0c18dc664c44702e66bc1`）未改写 | 一致 |
| **coverage-baseline** | **787 行**（2 header + 785 names；base-sha `0cf004931008`）；`account-clause-coverage.py` status ok（claimed 52 / FR 22/22 / uncovered-beyond-baseline 0；1 warning 为全语料 `clause-unparsable` 107 基线项） | 通过 |
| **Fact Impact Sweep** | F-1…F-12 齐备；F-12 原始命中 56（grammar 31 / engine 25），未命中 F-1…F-11 共 37（grammar 22 / engine 15），唯一新增节点 `test_pin_audit_compatibility_unchanged` 已纳入；affected pinned-test 6 文件；3 个声明消费者守卫实测 coincidental 不修改；16 接线源实测纯指针零改动（C-47） | 一致 |
| **确定性校验器（repair-r4 gates）** | `validate-requirements.py` 0 error / 0 warning（407 行）；`validate-decision-tensions.py` status ok（5 records）；`clause_extract` 16/21/15=52；`validate-tasks.py` PASS 0/0（61 tasks）；`account-clause-coverage` ok；`decomposition-check --mode tasks` proceed（fr=22 / task=61）；`pre-analyze-check --stage tasks/plan` decision=pass（0 error / 10 advisory）；`sync-mirrors --check` rc 0；`validate-checklist` 0/0（104 行 / 40 items）；`git diff --check` rc 0；repair-r4 自洽扫描三项均 0 | 通过 |
| **analyze.jsonl** | **6 行**：5 行 `row_type=verifier-dispatch`（`verify-h1`/`verify-h2`/`verify-r2`/`verify-r3`/`verify-r4`；`requested_wall_clock_s=720`、`result=verdict`、`cause=na`、`fallback_line=na`、`evidence_ptr` 指向 `test-evidence/analyze/verify-*.md`）+ 1 行 E3 `row_type=stage-status`（`stage=analyze`、`status=not-run-docs-only`、`evidence_ptr=test-evidence/analyze/merged-report.md`） | 通过 |
| **零发现声明边界（R5 new confirmed C/H）** | **R5 new confirmed CRITICAL/HIGH = 0**：R5 三 worker 全量复跑 3/3 域（R5 raw C/H = 0，无需验证器），且 18/18 先前 confirmed HIGH 已闭合（4 个 repair 提交 + gates 全绿）；该声明**仅**针对 R5 new confirmed C/H，不等于整套制品无 finding（全轮 raw 127 条；开放 M/L 83 条）；R5 新 finding 13 条全为 MEDIUM/LOW | 成立 |

### 6.2 Feature Linkage Summary

| 核对项 | 读数 | 判定 |
|---|---|---|
| Feature ID / Name | **137** / **File Space-Time Coordinate（文件时空坐标）**；`requirements.md`、`.specify/features.md:146` 137 行、`.specify/features/137-file-spacetime-coordinate.md:4-5` 一致 | 一致 |
| 两注册载体 | `.specify/features.md:146`：Status **Planned**、Feature Details `.specify/features/137-file-spacetime-coordinate.md`、Spec Path `.specify/specs/137-file-spacetime-coordinate/requirements.md`；详情文件 `**Status**: Planned`（line 6），`**Last Updated**`（line 8）与 `features.md` 137 行（line 146）均追加 analyze 注记 | 一致（analyze 注记已建） |
| 注册表计数 | `.specify/features.md:7` **Total Features: 130**；数据行 130；137 行唯一；135/136 保持 `Ready for Review` 未动 | 无漂移 |
| 生命周期 | analyze 不发起状态迁移；两载体保持 `Planned`（总计 130 不变）；r5-a3-F003 指出的历史 tasks 读数漂移（60/Setup3/files=11）已在 analyze 注记中按当前实测校正为 61/Setup4/files=12，旧记录不改写 | 一致 |
| **Feature Linkage %** | in-domain 100%：ID/Name/Status/路径/绑定一致；FR 22/22→条款、SC 10/10→证据路径、工具链 52/52 条款覆盖 | **100%**（in-domain） |

### 6.3 Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| **终态开放 CRITICAL 宪法冲突** | **0 条**（全轮无 CRITICAL 宪法冲突；无开放原则违背级 finding） |
| 全原则扫描（26 条全扫） | `.specify/constitution.md` v1.23.0 共 **26 原则 I–XXVI**；R1→R5 全量/复跑扫描 **0 confirmed conflicts**；plan Constitution Check **26/26 Pass**、无 Fail；honored 读数覆盖 IV（Tests Mode ON；T005–T010 重写守卫→T011 红跑→T012/T013→T014 起实现）、IX（零新运行时/依赖）、XIV（单一 owner/fact/engine；分层校验）、XVI（fast-fail 条款随派发注入）、XXI（脚本接口契约）、XXV（Input 保真）、XXVI（gitignore 纪律）等 |
| Decision Tensions / 决策行为 | T-001…T-005 六字段完整（antithesis 含更优条件、双极约束、二值判据、`expected_sacrifice` 绑定 SC Source、`revision_trigger`），`validate-decision-tensions.py` status ok（5 records，0/0）；B-04/B-05/B-07 行为面在分析中均以记录可查 |
| 结论 | **Constitution Alignment Issues（开放）= 0 条** |

### 6.4 Unmapped Tasks

- **Unmapped Tasks = 0**：61/61 任务行均有相位归属与验收锚；22/22 FR 与 10/10 SC 出现在任务承载行；52/52 条款各被唯一 `[green:]` 任务认领；`[blockedBy:]` 无悬空/无环，T061 传递闭包 61/61；R5 a3 复核未发现关键覆盖缺口（仅 `r5-a3-F001` 的 note 文字失实，已列 residue）。

## 7. Metrics（含 rerun delta）

- **需求结构（当前制品）**：`requirements.md` 406 行；22 FR + 10 SC（5 final / 5 supporting）；6 US / 13 Edge Cases / 18 Assumptions (A-01…A-18) / 7 RS / 7 EP / 2 Q / 10 Clarifications / 8 Shared Strings；`**Input**` 195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`。
- **Tasks**：61 行（T001…T061，9 相位：Setup 4 / Foundational 9 / US1 5 / US2 5 / US3 5 / US4 10 / US5 14 / US6 4 / Polish 5）；Tests Mode ON；52 `[green:]`；Plan-Derived Coverage 33 行（27 EAS + 6 affected pinned-test）；`[blockedBy:]` closure 61/61。
- **Coverage %**：clauses 52/52（100%）；FR 22/22（100%）；SC 10/10（100%）；EAS 27；coverage-baseline 787 行；affected pinned-test 6 文件。
- **Finding 总量（R1–R5 raw 新增）**：**127 条** = C0 / H19 / M60 / L48（R1 31 / R2 29 / R3 33 / R4 21 / R5 13）。
- **经确认 C/H 与闭合**：**18 条经确认 HIGH**（R1 7 / R2 4 / R3 5 / R4 2）；**18/18 已闭合**（4 个 repair 提交）；**R5 新增经确认 C/H = 0**；无 CRITICAL。
- **验证波**：sent 19 / confirm 18 / downgrade 1 / reject 0（downgrade 率 1/19 ≈ 5.3%，reject 率 0%）；5 次验证器子派发（verify-h1、verify-h2、verify-r2、verify-r3、verify-r4）均无判死/回退。
- **Rerun delta 摘要**：
  - R1 → R2：Resolved 7 confirmed HIGH + 2 MEDIUM（repair-r1）；New 29（C0/H4/M11/L14；4 confirmed HIGH → repair-r2 关闭）；
  - R2 → R3：Resolved 4 HIGH + 1 MEDIUM（repair-r2）；New 33（C0/H6/M19/L8；5 confirmed HIGH + 1 downgraded MEDIUM → repair-r3 关闭）；
  - R3 → R4：Resolved 5 HIGH + 1 downgraded MEDIUM（repair-r3）；New 21（C0/H2/M7/L12；2 confirmed HIGH + 2 sibling → repair-r4 关闭）；
  - R4 → R5：Resolved 2 HIGH + 2 sibling（repair-r4）；New 13（C0/H0/M8/L5；无需验证波，0 confirmed C/H）；
  - **终态开放 M/L residue**：**83 条（MEDIUM 44 / LOW 39）**，全部 `deferred`。
- **门读数**：R5 新增经确认 C/H = 0；前轮 18 条 confirmed HIGH unresolved/partial = 0 → **门判定 PASS**。

## 8. 输入边界和自检

### 8.1 确定性归并、计数复算方式与零发现声明边界

- **确定性归并顺序**：R1（a1 → a2 → a3）→ R2 → R3 → R4 → R5；各节内 finding id 字典序；**不使用文件 mtime 或返回时刻排序**；跨轮重复 id = 0（15 个 worker 包共 127 个 finding id 全量唯一）。
- **计数复算方式**（只读，可重放）：
  1. **findings 计数**：对 15 份 `test-evidence/analyze/*-findings.md` 以 `^### (<id>)` 块解析 + 读取块内 `**Severity**:`，汇总结果与各文件末尾汇总表逐项比对一致（R1 31 = 11+10+10；R2 29 = 5+14+10；R3 33 = 11+11+11；R4 21 = 5+9+7；R5 13 = 3+6+4；合计 127 = C0/H19/M60/L48）。
  2. **验证波统计**：读取 `verify-h1.md` / `verify-h2.md` / `verify-r2.md` / `verify-r3.md` / `verify-r4.md` 的汇总表与各 finding `Verdict` 字段 → 5 次派发 sent 19 / confirm 18 / downgrade 1（`r3-a3-F001` → MEDIUM）/ reject 0；与各文件汇总行一致。
  3. **repair 关闭数**：读取 `repair-r1.md` §9、`repair-r2.md` §7、`repair-r3.md` §5、`repair-r4.md` §4 的关闭矩阵与 residue 行 → R1 7H+2M、R2 4H+1M、R3 5H+1M(downgraded)、R4 2H+2sibling；18/18 confirmed HIGH 闭合；residue 链 22（R1 单列）→ 24 → 51 → 70 → +R5 13 = 83（44M/39L）。
  4. **派发边界读数**：从 `.specify/.tmp/sdd-loop/tmp/137-file-spacetime-coordinate/raw-137-file-spacetime-coordinate-verify-*.ts.jsonl` 取首/末 `at` 得 `wall_clock_start` 与 `elapsed_s`（116 / 120 / 233 / 191 / 217），从对应 raw `.jsonl` 行数得 `events_since_last_verdict`（83 / 103 / 119 / 106 / 78）；全部 < 720s 且 > 0，`result=verdict`/`cause=na`/`fallback_line=na`。
  5. **结构读数**：`test-evidence/coverage-accounting.txt`（claimed 52 / FR 22/22 / uncovered-beyond-baseline 0 / status ok）、`test-evidence/plan-derived-coverage.txt`（eas_members=27 / coverage_table_rows=33 / affected_pinned=6）、`test-evidence/eas-snapshot-a7e29a69f.txt`（27 成员 / list_sha256）、`test-evidence/repair-r{1..4}-gates.txt`（validate/account/decomposition/pre-analyze 全门读数）。
  6. **门判据复算**：R5 raw H = 0 → confirmed C/H = 0；前轮 confirmed HIGH 18 − closed 18 = 0 unresolved/partial → PASS。
- **零发现声明边界**：本报告的零发现声明**只针对 R5 new confirmed C/H = 0**（证据：R5 三 worker 全量复跑 3/3 域且 raw C/H = 0；18/18 前轮 confirmed HIGH 全闭合 + 4 个 repair gates 全绿）；它不是“全轮无 finding”的声明（全轮 raw 127 条；开放 M/L 83 条）。R5 新增 13 条全部为 MEDIUM/LOW。
- **输入完整性**：本归并**未改写 / 未删除 / 未重排**任何输入 findings、verdict、repair 记录与 gate 读数；`analyze.jsonl` 为新建（5 行 verifier-dispatch + 1 行 E3 stage-status）；`analyze/` 下未跟踪的 findings/verify 文件按原内容一并纳入本次提交。

### 8.2 只读声明、写入面与限制

- **写入面**：`test-evidence/analyze/merged-report.md`（本报告）；`test-evidence/analyze.jsonl`；两载体 `Last Updated` 的 analyze 注记（`.specify/features/137-file-spacetime-coordinate.md`、`.specify/features.md` 137 行；Status 保持 `Planned`，Total 130 不变）；Wrap-up 记录（Run Determination `.specify/session/…`、Exec Quant `.specify/exec-quant/records/…`、Feedback `.specify/feedback/…`、close-out receipt `.specify/retention/closeout/…`）；以及 `test-evidence/analyze/` 下既有未跟踪输入入库。未修改任何规格制品（requirements / plan / contracts / tasks / data-model / research / quickstart / feature-ref / checklists 零触碰）；未写状态脊；未派发子代理；未加载驱动技能；未切分支；未 push；未运行 pytest（docs-only 阶段）。
- **限制**：
  - R1 的 22 条 residue 与 R2 起累计链存在记录口径差（`repair-r1.md` §9 单列 vs `repair-r2.md` §7 的 24 基线）；本报告以 repair 链 + R5 = 83 作为终态并披露 22 条单列项（若按 raw M/L 不重叠口径为 105，差异不影响 C/H 门判定）。
  - M/L 按技能规则不做独立验证；终态开放 M/L 以 R2–R5 findings 与 repair 记录为准，修复落地归 implement 阶段。
  - 实现行为当前不可观察（引擎/守卫/测试尚未实现）；本报告基于 analyze 阶段可读的规格制品与验证/修复记录文本。
  - 验证器 verdict 与严重级（含 1 处 downgrade）原样引用，未在归并层重判。

---

_归并完成：2026-12-23 · analyze-integrate · 输入：findings 15 份（127 findings）/ verify 5 份（19 checks）/ repair 4 份 + gates 4 份 · 写面：merged-report.md + analyze.jsonl（6 行）+ 两载体 Last Updated 注记 + Wrap-up 记录 · 门判定 **PASS**（R5 new confirmed C/H = 0；18/18 confirmed HIGH 闭合；release: analyze 门通过）_
