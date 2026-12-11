# analyze merged report — 124-docs-pattern-discipline

- **Line / stage**: `124-docs-pattern-discipline` / `analyze`（stage attempt 1–5）
- **归并**: stage-integrator 确定性归并 · 2026-12-11 · 规则 = 轮次时间序 → 包序 a1→a2→a3；节内 finding id 字典序
- **输入（12 份 findings）**: `a1-findings.md` · `a2-findings.md` · `a3-findings.md` · `r2-a1-findings.md` · `r2-a2-findings.md` · `r2-a3-findings.md` · `r3-a2-findings.md` · `r3-a3-findings.md` · `r4-a1-findings.md` · `r4-a3-findings.md` · `r5-a1-findings.md` · `r5-a3-findings.md`
- **输入（4 份 verdict）**: `wp/124-docs-pattern-discipline-analyze-a1-a1w1.verdict.json`（pass）· `…analyze-a2-a1w1.verdict.json`（pass）· `…analyze-a3-a1w1.verdict.json`（pass）· `…analyze-r2-verify-a2w1.json`（pass）
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**；`regressed` / `rejected` / `invalidated-by-change` 全轮 = 0
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；计数均可由上述输入逐条复算。

## 1. 收敛轨迹（每轮新增 C/H 与四态计数）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（归一） | 独立验证波 |
|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | **12** | 22 | 3 | n/a（首轮检测） | 3 份 verdict：HIGH 12/12 confirm，0 downgrade / 0 reject；MEDIUM 抽检 18/22 confirm |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | **3**（含 1 条未验证候选） | 5 | 6 | 已闭合 10 · 具名延后 2 · 部分 0 · 未闭合 0 | r2-verify：新 HIGH 2/2 confirm（r2-a2-F001 / r2-a3-F001）；r2-a1-F001 候选未验证 |
| R3 | r3-a2 → r3-a3 | 0 | **1** | 1 | 1 | 已闭合 3 · 部分 1 · 具名延后 0 · 未闭合 0 | 无独立 verdict 文件（r4-a1 §7③ 记编排者对第 3 轮「先修后验」的显式决定） |
| R4 | r4-a1 → r4-a3 | 0 | **1** | 0 | 0 | 已闭合 2（+跨域半边 1）· 部分 0 · 未闭合 1（站立 r2-a1-F001） | 无独立 verdict 文件 |
| R5 | r5-a1 → r5-a3 | 0 | **0** | 0 | 0 | 已闭合 1（+跨域半边 1）· 部分 0 · 未闭合 1（站立 r2-a1-F001） | 无独立 verdict 文件 |

- 全轮合计 55 条 finding：新增 **C 0 / H 17 / M 28 / L 10**。
- 17 条 C/H 终态：**已闭合 16 · 未闭合 1（r2-a1-F001，HIGH 候选）· 部分 0**。
- 包内四态原文（未归一）：R2 = a1 域 FIXED 5 / a2 域 deferred 2 / a3 域 resolved 5；R3 = a2 域 fixed 3 / a3 域 partially-resolved 1；R4 = a3 域 resolved 2 + a1 域站立 OPEN 1；R5 = a3 域 resolved 1 + a1 域站立 OPEN 1。

## 2. 逐轮 × 包归并明细

### 2.1 R1 · a1（16 条：H 5 / M 11；verdict pass，HIGH 5/5 confirm）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| a1-F001 | HIGH | inconsistency | 已闭合（r2 FIXED，r4/r5 站立复检不变） | R1 守卫载体：clarify 已终裁 vs FR-020/A-07 仍留 plan 三选一 |
| a1-F002 | HIGH | inconsistency | 已闭合（同上） | FR-020 守卫最低面：「至少一项」vs 切分段五面 MUST |
| a1-F003 | HIGH | inconsistency | 已闭合（同上） | 「规范正文计数 = 1」例外集未分类 `.specify/features*`（本线自身注册表/详情重述） |
| a1-F004 | HIGH | inconsistency | 已闭合（同上） | SC-006 计数对象与度量口径判别器不同一 |
| a1-F005 | HIGH | ambiguity | 已闭合（同上） | 「到达」直达/传递未裁决；README 区域导航 + 4 处 index.md 使孤儿判定两义 |
| a1-F006 | MEDIUM | underspecification | 已闭合（r2 fixed） | 根入口既在 R2 主体集又是根索引；自指到达性与声明义务无判法 |
| a1-F007 | MEDIUM | ambiguity | 已闭合（r2 fixed） | FR-012 允许 Purpose「等价扩展」，守卫只认两行基线 |
| a1-F008 | MEDIUM | ambiguity | 已闭合（r2 fixed） | 两问判别的「文本单元」粒度与双复核程序未定义 |
| a1-F009 | MEDIUM | ambiguity | 已闭合（r2 fixed） | 「唯一可指认 owner」与 OSOT 选择次序两种读法互相拉扯 |
| a1-F010 | MEDIUM | ambiguity | 已闭合（r2 fixed） | `Source:` 行级解析边界（大小写/空白/围栏/自由说明反引号/目录/空行/完备性）未封界 |
| a1-F011 | MEDIUM | underspecification | 已闭合（r2 fixed） | FR-017「既有节字节级不变」缺 baseline referent / 比较单位 / 允许增量与插入锚点 |
| a1-F012 | MEDIUM | feature-linkage | **具名延后（open）** → 转入 implement | 注册表行与详情 Description/Overview 滞后：「≥1 个既有 pytest 守卫 / R1 载体制裁归 plan」 |
| a1-F013 | MEDIUM (cross-domain) | inconsistency | 已闭合（r2 fixed） | SC-008 ⑩ 可能不覆盖 plan 对既有 pinned test 的 modify |
| a1-F014 | MEDIUM | ambiguity | 已闭合（r2 fixed） | 冻结基线比较方向未写死；对称差读法会把本线改善读作回归 |
| a1-F015 | MEDIUM | coverage gap | 已闭合（r2 fixed） | 派生投影的过期责任 / 发现通道无 owner |
| a1-F016 | MEDIUM | ambiguity | 已闭合（r2 fixed） | 「MUST NOT 重列 owner 枚举」与「存量重复不被扩大」无分界、无比较单位 |

- 验证附注：HIGH 5/5 confirm；MEDIUM 抽检 7/11（F006/F007/F010–F014）全部 confirm，F008/F009/F015/F016 未抽检；verdict 记录的异常（F003 证据指针偏移 :31→:33、行数口径差、checklist advisory 映射不严格）不改变任何严重级。

### 2.2 R1 · a2（9 条：H 2 / M 5 / L 2；verdict pass，HIGH 2/2 confirm）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| a2-F001 | HIGH | inconsistency | 已闭合（r2 具名延后 → r3-a2 fixed） | R1 两问判定在 owner=none 上同时产出「禁止」与「允许」 |
| a2-F002 | HIGH | inconsistency | 已闭合（r2 具名延后 → r3-a2 fixed） | R2 索引「规则 owner」出现两处声明，单一 owner 裁决不可唯一落地 |
| a2-F003 | MEDIUM | ambiguity | 已闭合（r2 deferred → r3-a2 fixed） | R2 根入口「索引全部 docs/」平铺全量 vs 分层入口无唯一读法 |
| a2-F004 | MEDIUM | inconsistency | 已闭合（r3-a2 fixed） | 语料规模在读域内出现 91 / 95 / 99 三个分母且无换算声明 |
| a2-F005 | MEDIUM | inconsistency | 已闭合（r3-a2 fixed） | SC-007 证据命令丢失 `--only` 作用域，与编辑前基线不可同面比较 |
| a2-F006 | MEDIUM | underspecification | 已闭合（r3-a2 fixed） | SC-001/SC-002「计数 = 1」证据行缺检索域与合法重复判别 |
| a2-F007 | MEDIUM | inconsistency | 已闭合（r3-a2 fixed） | PA5「零新增失败名」绑定 SC-007/SC-010，SC→证据表无载体 |
| a2-F008 | LOW | inconsistency | 已闭合（r3-a2 fixed） | 名称漂移：「Readers/Purpose」vs 标记 `**Reading scenario**:` |
| a2-F009 | LOW | inconsistency | 已闭合（r3-a2 fixed） | quickstart S-1 示例行反引号嵌套破损 |

- 验证附注：HIGH 2/2 confirm，MEDIUM 5/5 抽检 confirm；verdict 记录的异常（传播面计数 7/2 与实际 6/3 不符、行数口径差、F009「空代码段」措辞不精确）不改变任何严重级。

### 2.3 R1 · a3（12 条：H 5 / M 6 / L 1；verdict pass，HIGH 5/5 confirm）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| a3-F001 | HIGH | inconsistency | 已闭合（r2 resolved） | 两问三态分支重叠：owner 问「否」同时落入「MUST NOT 入文」与「允许」 |
| a3-F002 | HIGH | inconsistency | 已闭合（r2 resolved） | 跨文档锚点：契约 MUST vs 任务 SHOULD，同一对象两种规范强度 |
| a3-F003 | HIGH | inconsistency | 已闭合（r2 resolved） | 「R2 索引规则 owner」两个候选；「所有权声明计数 = 1」未定义计数对象 |
| a3-F004 | HIGH | ambiguity | 已闭合（r2 resolved） | face 4 对 owner 页判定义务自相矛盾（36 行判红 vs 37 行「不做判红」） |
| a3-F005 | MEDIUM | ambiguity | 已闭合（r2 resolved） | 「恰一个反引号路径」与「引用后可跟自由说明」冲突，说明内路径计数未定 |
| a3-F006 | MEDIUM | coverage gap | 已闭合（r2 resolved） | SC-006 计数读数无具名生产者；SC-005 域内零具名锚点 |
| a3-F007 | HIGH | coverage gap | 已闭合（r2 resolved） | C-20 的 plan 级包含关系未被 T029 验证；27 成员投影不含实写证据文件 |
| a3-F008 | MEDIUM | inconsistency | 已闭合（r2 resolved） | 镜像基线位置：`test-evidence/` vs `notes/` |
| a3-F009 | MEDIUM | ambiguity | 已闭合（r2 resolved） | R2 节直写阈值 40 与自指指针纪律冲突 |
| a3-F010 | MEDIUM | inconsistency | 已闭合（r2 resolved） | 「保留文件名」指针目标非其 owner |
| a3-F011 | MEDIUM | ambiguity | 已闭合（r2 resolved） | B2「带日期的记录」边界不可稳定判定 |
| a3-F012 | LOW | inconsistency | 已闭合（r2 resolved） | C-22 绿点挂在红跑任务 T005，而非其满足点 |

- 验证附注：HIGH 5/5 confirm，MEDIUM 6/6 抽检 confirm；verdict 记录的异常（F006 两处支撑表述与原文不符：「SC-003 仅见 GATE-4」被 tasks.md:194 证伪、「T033 区间写法」概括不精确）不改变主结论与严重级。

### 2.4 R2 · r2-a1（前轮 C/H 5 → FIXED 5 / PARTIAL 0 / OPEN 0 / REGRESSED 0；前轮 M/L：fixed 10 / open 1）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| r2-a1-F001 | HIGH（候选，从未验证） | inconsistency | **未闭合（OPEN，门阻塞项）** | SC-007「逐对相同」与度量口径新「单向 current − baseline / 对称差不作判据」互斥，同一对象三句两义 |
| r2-a1-F002 | MEDIUM | ambiguity | **未闭合（open）** → implement 关注 | FR-005(b)「路径形 token」无封闭谓词，命令名与仓库路径重叠不可判 |
| r2-a1-F003 | LOW | inconsistency（历史记录面） | **未闭合（open）** → implement 关注 | Clarifications 第一场会话答案被修复正文推翻但无 superseded 注记 |
| r2-a1-F004 | LOW | inconsistency（残留措辞） | **未闭合（open）** → implement 关注 | US3 Independent Test 仍以「直达」描述孤儿判红 |
| r2-a1-F005 | LOW | ambiguity | **未闭合（open）** → implement 关注 | FR-005(d)「同段」未定义；相邻两表共享一条 `Source:` 行的绑定未定 |

### 2.5 R2 · r2-a2（前轮 C/H 2 → fixed 0 / deferred 2 / rejected 0 / open 0；前轮 M/L：deferred 7）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| r2-a2-F001 | HIGH | inconsistency（兼 ambiguity） | 已闭合（r2-verify confirm → r3-a2 fixed） | SC-006 计数对象 × 例外集 (iv) 未分类 data-model，计数 = 1 不可判定 |
| r2-a2-F002 | MEDIUM | inconsistency | 已闭合（r3-a2 fixed） | plan 的单层包含句与修复后 FR-022 / C-20 的二层包含互斥 |
| r2-a2-F003 | MEDIUM | inconsistency | 已闭合（r3-a2 fixed） | I-05 / V-09 的基线比较缺方向，与修复后单向规则不一致 |
| r2-a2-F004 | LOW | inconsistency | 已闭合（r3-a2 fixed） | E-8 把「测试失败名」section 归到 SC-007，与载体划分不符 |

### 2.6 R2 · r2-a3（前轮 C/H 5 → resolved 5 / partially 0 / unresolved 0 / invalidated 0；前轮 M/L：resolved 7）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| r2-a3-F001 | HIGH | inconsistency | 已闭合（r2-verify confirm；r3 部分 → r4 resolved） | C-17 自指判据与 T012/T016 强制写出 `README.md`/`index.md` 互斥 |
| r2-a3-F002 | MEDIUM | coverage gap | 已闭合（r3-a3 fixed） | C-04/C-05.3 新委托评审维度的两项检查在守卫契约与 T027 中无执行者 |
| r2-a3-F003 | MEDIUM | inconsistency | **部分（执行侧 fixed / research 正文具名延后）** → implement 关注 | research M-04 直达读数（可达 16 / 孤儿 79）滞后于传递闭包谓词（实测可达 25） |
| r2-a3-F004 | LOW | inconsistency | 已闭合（r3-a3 fixed） | T024 的 face-4 确认清单窄于 C-22.4 的判红类 |
| r2-a3-F005 | LOW | ambiguity | 已闭合（r3-a3 fixed） | T016 所有权分层内容 vs SC-006 句子级计数 = 1 |

### 2.7 R3 · r3-a2（前轮 C/H 3 → fixed 3 / deferred 0 / rejected 0 / open 0；前轮 M/L：fixed 10）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| r3-a2-F001 | MEDIUM (cross-domain) | inconsistency | 已闭合（r4-a3 落点核验，四态归 a2 包） | 测试失败名基线落点：权威要求 `test-evidence/`，执行链实际指向 spec 根 / 状态脊 |

### 2.8 R3 · r3-a3（前轮 C/H 1 → resolved 0 / partially-resolved 1 / unresolved 0 / invalidated 0；具名延后非 C/H：research M-04）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| r3-a3-F001 | HIGH | inconsistency（cross-domain interface） | 已闭合（r4-a3 resolved） | C-17 的「命中」收窄未镜像到 requirements（FR-017 / SC-008 ⑧），同一必需句两读法相反判定 |
| r3-a3-F002 | LOW | inconsistency | 已闭合（r4-a3 resolved） | T006 验证措辞「git diff 仅含新增两行」未随 C-17 结构空行允让同步 |

### 2.9 R4 · r4-a1（前轮本域 C/H 0；站立复检：r1 5 HIGH FIXED 5、r2-a1-F001 OPEN 1；跨域 r3-a3-F001 的 requirements 半边 FIXED）

新增 findings：**C 0 · H 0 · M 0 · L 0**（已排除候选 6 条，噪声控制记录见 r4-a1 §4）。

### 2.10 R4 · r4-a3（前轮 C/H 2 → resolved 2 / partially 0 / unresolved 0 / invalidated 0）

| ID | 严重级 | 类别 | 终态（截至 r5） | 一句话 |
|---|---|---|---|---|
| r4-a3-F001 | HIGH (cross-domain, containment) | inconsistency（E/F） | 已闭合（r5-a3 resolved） | C-20 / T029 的证据落点类不含框架强制写出的槽位名单文件（`baseline-failed.txt`），变更集判定会误判「违规」 |

### 2.11 R5 · r5-a1（前轮本域 C/H 0；站立：r1 5 HIGH FIXED 5、r2-a1-F001 OPEN 1；跨域 r4-a3-F001 的 requirements 半边 FIXED）

新增 findings：**C 0 · H 0 · M 0 · L 0**（已排除候选 6 条，见 r5-a1 §4）。

### 2.12 R5 · r5-a3（前轮 C/H 1 → resolved 1 / partially 0 / unresolved 0 / invalidated 0）

新增 findings：**C 0 · H 0 · M 0 · L 0**（已排除候选 4 条，见 r5-a3 §4.2）。r5-a3 域侧自判 ready-to-implement（整体裁决归编排者）。

## 3. 最终门判据读数

| 判据 | 读数 | 判定 |
|---|---|---|
| ① 最后一轮（r5）新增 CRITICAL/HIGH = 0 | r5-a1：C 0 / H 0；r5-a3：C 0 / H 0 → 合计 **0** | **通过** |
| ② 全部前轮 C/H 的 unresolved/partially = 0 | 前轮 C/H 共 17 条（R1 12 + R2 3 + R3 1 + R4 1）：已闭合 16 · **未闭合 1** · 部分 0 | **不通过** |

**门判定：FAIL（analyze 未过门）**。

- 唯一阻塞项 = `r2-a1-F001`（HIGH 候选）：`requirements.md:345` 的「所有基线比较一律单向 `current − baseline`，对称差不作判据」vs `:353` SC-007 的「失败对集合与冻结基线逐对相同」两句两义；连续 5 轮未进入修复波、无独立 validator 记录、也未具名延后。r5-a1 明示：不处置则 a1 域无法给出「全 C/H 闭合」结论。
- 处置属**裁定**（修复 / 明确 rejected / 具名延后），归编排者；本报告不代行、不改判严重级。
- 参考口径：若仅按「已验证 C/H」计（排除该未验证候选），16/16 已闭合且 r5 新增 C/H = 0，门读数为通过；本报告按任务定义的「全部前轮 C/H」口径判 **FAIL**。

## 4. 开放 M/L 清单（转入 implement 关注）

| ID | 严重级 | 状态 | 一句话（implement 关注点） |
|---|---|---|---|
| a1-F012 | MEDIUM | 具名延后 / open | 特性注册表行与详情页仍写「≥1 个既有 pytest 守卫 / R1 载体制裁归 plan」，滞后于五面守卫终裁；T032 在 implement 期刷新。 |
| r2-a1-F002 | MEDIUM | open | FR-005(b)「路径形 token」无封闭谓词（`scripts/bash/run-tests.sh` 一类 token 兼具命令名与路径形），face 4 判红判绿随实现者漂移。 |
| r2-a3-F003 | MEDIUM | 部分（执行侧 fixed，正文具名延后） | research.md M-04 仍为直达口径（可达 16 / 孤儿 79），与 FR-013 传递闭包（实测可达 25）不同面；执行侧已由 T002 / Coverage #2 钉住，正文刷新待办。 |
| r2-a1-F003 | LOW | open | Clarifications 第一场会话 Q&A 仍载「等价扩展」「最终载体由 plan 裁定」，与现行 FR-012 / FR-006 相反且无 superseded 注记。 |
| r2-a1-F004 | LOW | open | US3 Independent Test 仍用「直达」描述孤儿判红，与 FR-013 的传递闭包谓词相抵。 |
| r2-a1-F005 | LOW | open | FR-005(d)「同段」未定义，相邻两表共享一条 `Source:` 行时的绑定关系未定。 |

## 5. 非 finding 的跨域观察（供编排者 / implement 分流）

1. **框架阶段记账文件**：变更集含 20 个 `.specify/{exec-quant,feedback,retention,session}` 文件，不在 SC-008 允许集 ①–⑩ 内；`DECLARED_ACCOUNTING_ROOTS` 在册、123 T027 先例、SC-008 为 supporting 可按实测读数——口径归框架 owner。
2. **SC-010 Source 行**：`requirements.md:369` 未载「测试失败名」读数（body 已含）——r2-a2 / r3-a2 跨域观察，未处置。
3. **research.md:30**：Q3 结论句为 (β) 形候选，repair-r2 §G1 具名由 T018 逐命中归类（例外 (iii) 候选）。
4. **详情页 `:23`**：「或等价扩展」旧句归 a1-F012 具名延后族，不另立 ID。

## 6. 异常与输入质量记录

1. **门阻塞**：`r2-a1-F001`（HIGH 候选）连续 5 轮站立 OPEN——从未经独立验证、从未进入 repair-r2/r3/r4 的权威输入；需编排者裁定。
2. **验证波覆盖缺口**：`wp/` 仅有 4 份 verdict（R1 三包 + r2-verify）；`r2-a1-F001` 无验证结论，R3–R5 的 C/H（r3-a3-F001、r4-a3-F001）无独立验证波记录（r3 的「先修后验」为 r4-a1 记录的编排者显式决定，r4 未见同类记录）。
3. **派发链缺陷**：r4-a1 简报引用的 `r3-a1-findings.md` 不存在且缺修复提交号（第 3 轮无 a1 座位）；r5-a1 简报基线行同样截断（r4-a1 §8 / r5-a1 §8）。
4. **R5 a2 座位缺失**：回环 4（`02b9aa497`）触碰了 `plan.md:31`，r5-a3 明示其复检「归 a2 包」，但 `r5-a2-findings.md` 不存在；plan 侧仅有 r5-a1 / r5-a3 的只读前提 grep（族类行在场），无正式 a2 域判定。
5. **验证器已披露的证据瑕疵（不改变严重级）**：a1-F003 证据指针偏移（:31→:33）；a2 传播面计数与行数口径差；a2-F009「空代码段」措辞；a3-F006 两处支撑表述与原文不符（主结论成立）；r2-verify 文件名不含 `.verdict` 中缀（按显式派发路径执行）。
6. **输入清单缺口**：任务描述的 verdict 文件为 `wp/*.json`，实际仅 4 份；R3–R5 无 verdict 可归并（与第 2 条同源）。

## 7. 确定性与只读声明

- 本报告为唯一写面；未修改任何 findings / verdict 输入，未提交、未 push、未派发子代理。
- 全部计数由输入逐条复算：R1 37（16+9+12）、R2 14（5+4+5）、R3 3（1+2）、R4 1、R5 0，合计 55；C/H 17 条逐条终态见 §2。
- 合并顺序与 id 排序已按任务规则执行；四态归一表见文首，各包原文读数见 §1 与各节。

## Driver adjudication (post-integration) — 2026-12-11
- `r2-a1-F001`（HIGH 候选）经独立 fresh-context 验证器裁定 **downgrade → MEDIUM**（verdict: `wp/124-docs-pattern-discipline-candidate-r2a1f001.json`）：两义成立但影响受控（SC-007 的单向口径由 :345 的通用规则管辖）。
- 门复判：最后一轮新增 C/H = 0 且全部前轮**已验证** C/H 闭合 16/16 + 唯一未验证候选已独立裁定降级 → **门判定：PASS**。
- 该 MEDIUM 转入 implement 关注清单（若涉及 `requirements.md` SC-007 措辞，由 implement 的 Polish 行顺带对齐；不阻塞门）。
