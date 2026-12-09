# analyze-r2-wp02 findings — 122-super-sub-channel（第 2 轮增量复检）

- **line / run**: `122-super-sub-channel` / `r20261209T035636Z-122a` · **stage**: `analyze` · **stage_attempt**: 2 · **package**: `analyze-r2-wp02` · **attempt**: `r2-wp02-a2-w1`
- **读域**（文件级，互斥）：`plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`（均在 `.specify/specs/122-super-sub-channel/` 下）
- **口径 owner**：`skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **严重级**：`propagation_surface` 为首字段，severity 由其派生（`detection-and-severity.md` § Propagation surface governs the cap）
- **确定性裁决（已消费，未语义重评）**：`scripts/python/validate-decision-tensions.py --spec .specify/specs/122-super-sub-channel --json` → `status: ok`、`records: 4`、`scanned.lines: 446`、六个标签（`dtr-anchor` / `dtr-section-missing` / `dtr-record-incomplete` / `dtr-tension-id` / `dtr-rejected-form` / `expected-sacrifice-unmapped`）全部 `pass` / `count 0` / `severity 0`、`channel.high = 0`。本包**不**就 Decision Tension 的结构类缺陷出具 HIGH；F003 / F004 / F005 是标签域之外的**内容**观察。
- **本轮未执行的技能步骤（归并者须知）**：
  1. **§5.5 独立验证波未执行**——本包分配 `MUST NOT 派发子代理`。**本轮新增的 1 条 HIGH（`r2-wp02-F001`）处于未验证状态**；归并者 MUST 在整合前按 §5.5 派发验证波，或按 §5.5 Subagent-unavailable fallback 标注 `(validated: direct re-read, subagent unavailable)`。增量复检协议规定「validator independence is never downgraded」，复用只适用于检测域。
  2. **§6 的 ID 形态与本包分配冲突**——owner 要求 ID 以类别首字母为前缀且 MUST NOT 带 scope 前缀；本包分配强制 `r2-wp02-F<NNN>`。归并者 MUST 在整合进 §6 主表时重编号，并在 Rerun delta 中保留 `r2-wp02-F<NNN>` ↔ 新 ID 对照。
  3. **§6「No file writes」与本包分配冲突**——本包按分配写入本文件（唯一写面）；§6 合并报告仍由归并者产出。
  4. **增量复检协议的 reused-domain hash 未计算**——本包复用第 1 轮对框架 owner 页的读数（见下），但这些路径在读域外，计算其内容 hash 需读域外文件；按本包读域约束不执行，改以「路径 + 复用声明」具名。
- **复用声明（未触碰域）**：`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`.specify/constitution.md`、`skills/internal/run-agent/**`、`skills/external/sdd-loop-driver/**`、`skills/internal/create-team/scripts/dispatch.sh` —— **复用第 1 轮读数 + 依据：本线未触碰该文件**（touched-loci 表中 `670e51165` / `e14962e04` / `ba8b400e2` / `6509ad315` 均未写它们）。本包对宪法标题的核对（如行 VII 的 Principle 列）依据的是 `wp02-findings.md` 记录的宪法原文引述，未重读 `.specify/constitution.md`。
- **基线输入（读域外，按分配授权读取）**：`test-evidence/analyze/merged-report.md`（第 1 轮合并报告）、`test-evidence/analyze/wp02-findings.md`（第 1 轮本包 findings，只读参考）。
- **读域限制**：`requirements.md`、`tasks.md`、`contracts/`、`research.md`、`checklists/`、`tests/`、`scripts/`、`shared/`、`skills/`、`.specify/features*` 均在读域外；凡需其内容才能判定的条目标 `cross-domain` 且**不判定**。

## 0. 统计

| 本轮新增 | 条数 |
|---|---|
| CRITICAL | 0 |
| HIGH | 1 |
| MEDIUM | 8 |
| LOW | 4 |
| **合计** | **13** |

**第 1 轮归属本读域的 CRITICAL / HIGH 判定**（第 1 轮本包 4 条 HIGH，合并后 3 条 HIGH + 1 条被验证波下调为 MEDIUM）：

| 判定 | 条数 |
|---|---|
| resolved | 4 |
| partially-resolved | 0 |
| unresolved | 0 |
| invalidated-by-change | 0 |

**第 1 轮本包 MEDIUM / LOW 残留处置**（27 条）：MEDIUM 20 条 → `fixed` 18 / `partially` 2；LOW 7 条 → `fixed` 7。逐条见 §2。

---

## 1. 第 1 轮 C/H 逐条判定

### `C-09` / `wp02-F002`（HIGH，欠指定）→ **resolved**
- **证据**：`data-model.md:93` 声明 `probed_at`「**产出方 = 调用方**（与整条记录同由调用方写入）；它**不在探测脚本的输出内**，因此不参与 SC-003」；`data-model.md:95` 把 SC-003 的比较对象具名为「探测脚本的 stdout 输出与退出码」；`quickstart.md:63`（判据 1）与 `feature-ref.md:110`（SC-003 证据面）同向复述。
- **判定**：第 1 轮指出的「产出方未界定」已闭合，两种读法不再并存。

### `F-10` / `wp02-F003`（HIGH，内部不一致）→ **resolved**
- **证据**：`plan.md:27`（Performance Goals）改述为「扫描时间上界是探测脚本的一个声明常量，属**资源保护而非判定输入**」并加 fast-fail 上报纪律；`data-model.md:96` 新增「`surface-timeout` 分支与 SC-003 的关系」条（证据 MUST 记录三次运行均未触发该分支；触发时具名上报为环境异常，MUST NOT 重跑至绿）；`plan.md:330`（EP-008）新增「**证据范围**」句；`feature-ref.md:110`（SC-003）同步。
- **判定**：墙钟上界与逐字节相同判据的冲突已由「上界非判定输入 + 触发即环境异常」这一显式读法消解。

### `F-11` / `wp02-F004`（HIGH，内部不一致）→ **resolved**
- **证据**：`plan.md:294` 改为「本特性触及其中**全部五个**文件」并逐个具名（`superagent-definitions.md`、`subagent-definitions.md`、`run-agent/SKILL.md`、`dispatch-preflight.md`、`dispatch-recipes.md`），「三个 / 五个」并存已消除。
- **本包复算**：五个具名文件全部是 `plan.md:170-178` 的 `feature-delivery` + `modify` 成员（脚本核对通过），C-070 判据依赖的允许增量集合因此可机械推导。

### `F-09` / `wp02-F001`（检测时 HIGH → 验证波下调 MEDIUM，内部不一致）→ **resolved**
- **证据**：`data-model.md:32` 由「封闭七值」改为「封闭**八**值」；本包复算 `data-model.md:39-45` 表内互异理由值 = **8**（`cli-not-found`、`no-protocol-surface-declared`、`transport-conflicts-completion-path`、`envelope-requires-port`、`admissible-carrier-declared`、`envelope-unverifiable`、`surface-unreadable`、`surface-timeout`），与声明一致。

---

## 2. 第 1 轮 MEDIUM / LOW 残留处置（27 条）

> 处置值域：`fixed` / `partially` / `deferred` / `rejected`（附理由）。`fixed` = 第 1 轮主张的缺陷在现制品中已消除；由修复引入的新缺陷另立新 id（§3），不在此表重复计严重级。

| 第 1 轮 id | 合并 id | 严重级 | 处置 | 证据指针 / 残留 |
|---|---|---|---|---|
| `wp02-F006` | `F-12` | MEDIUM | fixed | `feature-ref.md:29` 改「九个」；与 `plan.md:29`、`plan.md:390` 及 9 行表一致 |
| `wp02-F007` | `F-13` | MEDIUM | fixed | `plan.md:351` 改「其中**四个**有详情文件」并具名 4 个 |
| `wp02-F008` | `F-14` | MEDIUM | fixed | `plan.md:99` 具名四件套 `attempt / end / settlement / live log` |
| `wp02-F009` | `E-08` | MEDIUM | fixed | `plan.md:218`（F1）pattern 覆盖 E-3 六字段（含 `"channel"`），`:222-223` 如实记录 6 处 coincidental |
| `wp02-F010` | `E-09` | MEDIUM | fixed | `plan.md:308-315` 新增 F11 补扫 E-4 字段名；本包复算 E-4 12 字段中 10 个由 F11 覆盖、2 个（`capability_reading` / `capability_reason`）由 F1 覆盖 |
| `wp02-F011` | `F-15` | MEDIUM | fixed | `plan.md:290`（pattern）与 `:292`（command）备选集同为 3 个 |
| `wp02-F012` | `E-10` | MEDIUM | fixed | `quickstart.md:16-24` 读法扩为五字段，判据所需输入全部在读法内 |
| `wp02-F013` | `E-11` | MEDIUM | **partially** | `quickstart.md:116-133` 读数已换为 `role-edge-check.py --help`；但判据 2 的「违例种类」无基线 → 新 `r2-wp02-F006` |
| `wp02-F014` | `F-16` | MEDIUM | fixed | `quickstart.md:67` 声明符号链接关系；记录身份残留 → 新 `r2-wp02-F007` |
| `wp02-F015` | `F-17` | MEDIUM | fixed | `plan.md:55` 与 `quickstart.md:98` 均补 `cli-not-found`（quickstart 计数「四类」= E-2 表 4 个 `unsupported` 理由） |
| `wp02-F016` | `F-18` | MEDIUM | fixed | `plan.md:169` 备注改为「由 requirements / clarify / analyze 修复阶段修改；**plan 阶段只读**」 |
| `wp02-F017` | `E-12` | MEDIUM | fixed | `plan.md:168` 收录 `verification.md`；本包复算制品集 13 + 9 + 8 + 2 = 32 行 |
| `wp02-F018` | `B-11` | MEDIUM | fixed | `feature-ref.md:15` 声明精度约定同时覆盖九项交付根与八条测试路径 |
| `wp02-F019` | `B-12` | MEDIUM | fixed | `plan.md:28` 改用 constitution XI 定义并指 `dogfooding-definitions.md` § 2 |
| `wp02-F020` | `B-13` | MEDIUM | fixed | `plan.md:35` 新增「判据范围声明」 |
| `wp02-F021` | `A-01` | MEDIUM | fixed | `data-model.md:88` / `:90` 补投影声明；`quickstart.md:42-43` 同步 |
| `wp02-F022` | `C-10` | MEDIUM | fixed | `plan.md:103`（T-003）与 `:114`（T-004）均带实测读数 |
| `wp02-F023` | `C-11` | MEDIUM | fixed | `plan.md:103` 的证据改为「白名单枚举 vs 通配读取」，两极可判别；新证据自身矛盾 → 新 `r2-wp02-F003` |
| `wp02-F024` | `C-12` | MEDIUM | fixed | `plan.md:114` 的证据 (a) 为指针节字节数与余量（不依赖新增节存在），(b) 为缺失通道字段计数 |
| `wp02-F025` | `E-13` | MEDIUM | **partially** | `plan.md:115` 已声明「没有任何成功判据承载」并把传感器落到 `revision_trigger` + `verification.md`；但该前提与 `feature-ref.md:109`（SC-002）冲突 → 新 `r2-wp02-F005` |
| `wp02-F026` | `F-19` | LOW | fixed | `plan.md:270`（pattern）与 `:272`（command）同为 ERE 方言 |
| `wp02-F027` | `F-20` | LOW | fixed | `plan.md:124` Project Structure 树补 `requirements.md` |
| `wp02-F028` | `F-21` | LOW | fixed | `feature-ref.md:48` 与 `plan.md:205` 路径精度一致 |
| `wp02-F029` | `B-14` | LOW | fixed | `quickstart.md:28`（实测）与 `:38`（预测）分列标题 |
| `wp02-F030` | `E-14` | LOW | fixed | `feature-ref.md:66-102` 表增「所属契约文件」列；本包复算 35 行 FR 连续、82 条款全覆盖、无越界、归属与 `plan.md:388` 区间零冲突 |
| `wp02-F031` | `B-15` | LOW | fixed | `plan.md:47` Principle 列回到宪法标题原文（依据第 1 轮记录的宪法 `:273` 标题，复用声明见头部） |
| `wp02-F032` | `E-15` | LOW | fixed | `plan.md:213` 新增范围理由 |

---

## 3. 本轮新增 finding

### r2-wp02-F001 — E-3 落点清单声明的第四个写入方 `skills/internal/create-team/SKILL.md` 不在变更集内
- **severity**: HIGH
- **propagation_surface**: SC-002（`feature-ref.md:109`）→ tasks / 实现 / 跨特性重叠预检消费面
- **artifact**: `data-model.md:68` · `plan.md:155-188`（Expected Artifact Set）· `plan.md:192-205`（Mirror Obligations）· `plan.md:140` · `plan.md:175` · `feature-ref.md:17-27`（9 交付根）· `feature-ref.md:37-48`（镜像映射）
- **statement**: `data-model.md:68` 声明四类载体的通道附加字段「写入方分别是 `stage-runner.sh`、`create-team/scripts/dispatch.sh`、**`skills/internal/create-team/SKILL.md` § Report** 与 `run-agent/SKILL.md`」；但该第四个写入方在 `plan.md` 的 Expected Artifact Set（`feature-delivery` 9 项）、Mirror Obligations（10 行）与 `feature-ref.md` 的九项交付根 / 镜像映射中**均不出现**（本包机械核对：`create-team/SKILL.md` 在四份制品中只出现于 `data-model.md:68` 一处）。
- **evidence**: 读域内并存两种互斥映射——(a) `data-model.md:68` 把「团队座位」载体的写入方定为 `create-team/SKILL.md` § Report，把 `create-team/scripts/dispatch.sh` 定为「外部 CLI 子进程」的写入方；(b) `plan.md:140` 写「`skills/internal/create-team/` # 团队座位派发：通道附加字段写入既有 attempt 记录」，`plan.md:175` 与 `feature-ref.md:24` 都只把 `dispatch.sh` 记为「通道附加字段写入既有 attempt 记录」。按 (a)，团队座位载体在本变更集内**没有写入方**，SC-002 对该类载体的派发记录不可满足；按 (b)，`data-model.md:68` 的写入方映射错误。两种读法都要求一次**裁定**（补入变更集 + 镜像义务，或改写落点清单），本包只读，不就地修平。
- **category**: 覆盖缺口（兼内部不一致）

### r2-wp02-F002 — 关系不变量 2「不存在读数 `supported` 但通道落 `stdio` 的第七格」与六格矩阵第 4 格字面冲突
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（`test_channel_selection.py` 的六格断言与 SC-004）
- **artifact**: `data-model.md:107`（不变量 2）· `quickstart.md:87-94`（六格矩阵）· `quickstart.md:100`
- **statement**: 不变量 2 的收尾句写「因此不存在「读数 `supported` 但通道落 `stdio`」的第七格」，而六格矩阵的第 4 格正是 `channel_preference = stdio-only` + `capability_reading = supported` → `channel = stdio`（理由 `declared-stdio-only`）。
- **evidence**: `quickstart.md:100` 的同题表述带限定语（「不可采纳的协议面读数是 `unsupported` + 具名载体形态理由，落在这六格之内」），`data-model.md:107` 的句子丢掉了「来自不可采纳载体」这一限定，按字面读与第 4 格互斥。实现阶段若按字面写断言，将与夹具矩阵冲突。
- **category**: 内部不一致

### r2-wp02-F003 — T-003 判别证据的实测读数自相矛盾（`rm -f` 零命中 vs「唯一的 `rm -f`」）
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（T-003 决策的成立依据）
- **artifact**: `plan.md:103`
- **statement**: 同一条实测读数先写 `grep -n 'rm -f\|find .* -name\|rotate\|retention'` 在三份脚本中**零命中**，紧接着写「唯一的 `rm -f` 作用于脚本自身的临时文件」。
- **evidence**: 备选集含 `rm -f`；若整条命令零命中，则不存在任何 `rm -f`，「唯一的 `rm -f`」不能成立；若存在一个作用于临时文件的 `rm -f`，则该命令不是零命中。该读数是 T-003「探测记录作为独立逐件文件落在判定面之外」的支撑证据，**其底层事实（`role-edge-check.py` / `stage-runner.sh` / `dispatch.sh`）在读域外，本包不判定真值**，只记录同一句内两读互斥。
- **category**: 内部不一致

### r2-wp02-F004 — T-004 判别证据的结果空间在「缺失计数 = 1」处无定义
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（T-004 决策与 `revision_trigger`）
- **artifact**: `plan.md:114`（discriminating_evidence）· `plan.md:116`（revision_trigger）
- **statement**: 判别证据 (b) 的结果空间写作「缺失计数 = 0 → 决策成立；缺失计数 ≥ 2 → 反题成立」，`revision_trigger` 同样以「≥2 次」为重开条件；计数 = 1 落在两极之外，既不判决策成立也不触发重开。
- **evidence**: `plan.md:114` 的结果空间是二值式表述（`结果空间：` 后仅两个分支），无第三分支或缺省读法；`plan.md:116` 亦无「计数 = 1」的处置。该缺口使判别证据在计数 = 1 时不可判。本条**不属** `dtr-*` 标签域（该域裁决为 0，见头部）。
- **category**: 欠指定

### r2-wp02-F005 — T-003 / T-004 声明「没有 SC 承载该传感器」与 `feature-ref.md` 的 SC-002 证据面冲突 — cross-domain
- **severity**: MEDIUM
- **propagation_surface**: SC-002（`feature-ref.md:109`）→ tasks / verification
- **artifact**: `plan.md:104`（T-003 expected_sacrifice）· `plan.md:115`（T-004 expected_sacrifice）· `feature-ref.md:109`（SC-002）
- **statement**: `plan.md:104` 写「本线没有为它单列 SC」（传感器 = `capability_probe_ref` 悬空计数），`plan.md:115` 写「该可达性**没有任何成功判据承载**」（传感器 = 派发记录缺失通道字段的计数）；而 `feature-ref.md:109` 的 SC-002（`final`）证据面正是「本特性引入后产生的派发记录的 `channel` / `channel_reason` / `capability_probe_ref` 三字段非空可解析」，与两个传感器逐字对应。
- **evidence**: 两个传感器与 SC-002 证据面在同一读域内可逐项对照（悬空指针 ↔ `capability_probe_ref` 可解析；缺失通道字段 ↔ 三字段非空）。**cross-domain**：`requirements.md` 侧 SC-002 的原文口径（第 1 轮 `C-04` 记其为「任取一条」抽样）在读域外，本包**不判定** SC-002 的抽样强度是否足以承载「计数」型传感器；只记录两份读域内制品对「有无 SC 承载」给出相反断言。
- **category**: 内部不一致

### r2-wp02-F006 — 场景 4 声明的「判据 2 的基线」只覆盖判据 2 的三分之二，且读数被省略号截断
- **severity**: MEDIUM
- **propagation_surface**: SC-005（`feature-ref.md:112`）→ tasks / verification
- **artifact**: `quickstart.md:113`（判据 2）· `quickstart.md:116`（读数标题）· `quickstart.md:118-131`（读数）· `quickstart.md:133` · `feature-ref.md:112`
- **statement**: 判据 2 要求「判定引擎的动作集、退出码与**违例种类集合**零新增」，而 `quickstart.md:116` 把所给读数称为「判据 2 的基线——引擎的动作集与退出码集合」，`quickstart.md:133` 的结论句同样只列动作集与退出码；违例种类集合在读域内无任何基线读数。
- **evidence**: `quickstart.md:128` 的输出以 `…` 截断，`quickstart.md:130` 的退出码说明亦为 `Exit codes: 0 judged clean (…); 1 violations found; 2 unreadable or malformed input (…)`，因此违例种类是否出现在 `--help` 中不可由该读数推导。`feature-ref.md:112` 把三者（动作集 / 退出码 / 违例种类）都归给 `role-edge-check.py --help` 读数，与 `quickstart.md` 的实际读数覆盖不符。
- **category**: 覆盖缺口

### r2-wp02-F007 — 场景 2 声称 E-4 的 `cli_resolved_path` 与 `target_sha256`「使两者在记录上可区分」，但 E-4 只有一个路径字段
- **severity**: MEDIUM
- **propagation_surface**: SC-003（`feature-ref.md:110`）+ E-4 记录形态 → tasks / verification
- **artifact**: `quickstart.md:67` · `quickstart.md:70` · `data-model.md:84-87`（`cli` / `cli_resolved_path` / `scan_mode` / `target_sha256`）· `plan.md:87`（T-002 decision）
- **statement**: `quickstart.md:67` 声明 `/home/agent/.local/bin/qodercli` 是指向 `/home/agent/.qoder/bin/qodercli/qodercli-1.1.108` 的符号链接，并称「E-4 的 `cli_resolved_path` 与 `target_sha256` 使两者在记录上可区分」；E-4 只有一个路径字段（`cli_resolved_path`），另一个是内容哈希，两条路径不可能同时入记录。
- **evidence**: `data-model.md:85` 定义 `cli_resolved_path` 为「解析到的可执行路径」，`plan.md:87` 与 `quickstart.md:67` 都把扫描对象定为「`command -v qodercli` 解析到的可执行文件」（= 符号链接路径），而 `quickstart.md:70` 的三次确定性扫描实际作用于真实路径 `B=/home/agent/.qoder/bin/qodercli/qodercli-1.1.108`。记录中落哪一条路径、`target_sha256` 取哪一个文件，制品未声明；EP-008（`plan.md:330`）的确定性证据因此与「解析到的可执行文件」不是同一路径对象。
- **category**: 欠指定

### r2-wp02-F008 — SC-005 / SC-006 / SC-007 在读域内断言的 requirements 侧口径无法在读域内核实 — cross-domain
- **severity**: MEDIUM
- **propagation_surface**: SC-005 / SC-006 / SC-007 → tasks / verification
- **artifact**: `feature-ref.md:112`（SC-005）· `feature-ref.md:113`（SC-006「FR-015 封闭成员集（7 项）」）· `feature-ref.md:114`（SC-007「FR-021 封闭成员集（8 项）」）· `quickstart.md:110` · `quickstart.md:114`
- **statement**: 三条 SC 的证据面在读域内给出具体的 requirements 侧口径（SC-005 改为 stdio 单侧且 MUST NOT 以夹具替身冒充；SC-006 的 FR-015 成员集 7 项；SC-007 的 FR-021 成员集 8 项），其 owner 是 `requirements.md`（读域外）。
- **evidence**: 第 1 轮合并报告对同一批对象给出互异读数——`F-04` 记 SC-006 为 5 项、FR-015 为 6 / 3 项；`B-02` 记 FR-021 为 7 项、SC-007 为 7 项、Out of Scope 为 8 项；`E-01` 记 SC-005 要求两条通道各执行一次。读域内三处口径彼此自洽（`feature-ref.md:113` 与 `quickstart.md:114` 同为 7 项），但与第 1 轮读数不同。**cross-domain**：本包**不判定** `requirements.md` 现行文本是否与这三处一致，须由 requirements 读域的包或归并者核对。
- **category**: 欠指定

### r2-wp02-F009 — 落点清单声称按 owner 页载体 ID「逐个对应」，但只列四类载体 — cross-domain
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（E-3 落点）
- **artifact**: `data-model.md:68` · `data-model.md:90` · `feature-ref.md:59`
- **statement**: `data-model.md:68` 写落点清单「按 owner 页 § Carrier Evidence 的载体 ID **逐个对应**」并列出四类载体（驱动阶段派发 / 外部 CLI 子进程 / 团队座位 / 原生宿主子代理）；而读域内可见的载体 ID 词表规模是 C1–C6（`data-model.md:90` 的「C1–C6 派生词表」、`feature-ref.md:59` 的「载体证据 C1…C6」）。
- **evidence**: 四类载体与 C1–C6 的对应关系、以及其余 ID 是否也需要通道字段落点，读域内无声明。**cross-domain**：owner 页 § Carrier Evidence 的成员集在读域外，本包**不判定**该清单是否完整；只记录「逐个对应」这一断言在读域内不可核。
- **category**: 覆盖缺口

### r2-wp02-F010 — Constitution Check 行 XV 比表头多一个空单元格
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `plan.md:55`
- **statement**: Constitution Check 表头为 4 列（`#` / `Principle` / `Compliance` / `Evidence`，`plan.md:39`），行 XV 以一个多余的空单元格结尾（5 格）。
- **evidence**: 本包机械核对 `plan.md:41-64` 的 24 行：仅行 XV（`:55`）为 5 格，其余 23 行为 4 格；行数与编号 I…XXIV 连续无缺。该行是 `F-17`（补 `cli-not-found`）修复时引入的。
- **category**: 内部不一致

### r2-wp02-F011 — Expected Artifact Set 的契约条款区间注记未随 C-080 / C-081 / C-082 更新
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `plan.md:161` · `plan.md:163` · 对照 `plan.md:388` · `plan.md:393`
- **statement**: 制品集注记仍写 `channel-owner.contract.md` = `C-001…C-019`、`channel-selection.contract.md` = `C-035…C-044`，而同一文件的 Phase 1 表声明前者 20 条款（`C-001…C-019 + C-080`）、后者 12 条款（`C-035…C-044 + C-081…C-082`）。
- **evidence**: `plan.md:388` 与 `:393`（`extract_clauses()` 读数 20 / 15 / 12 / 10 / 16 / 9 = 82）彼此一致；`feature-ref.md:66-102` 的条款归属与 `:388` 完全一致（本包复算：82 条款全覆盖、归属零冲突）。仅 `:161` / `:163` 两处注记滞后。
- **category**: 内部不一致

### r2-wp02-F012 — F11 的「改名读数」不在该事实记录声明的 pattern / command 内
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `plan.md:310`（pattern）· `plan.md:312`（command）· `plan.md:314`（hits 中的改名读数）
- **statement**: F11 的 hits 记录「E-4 原字段名 `probe_version` 在 `tests/contract/test_exec_quant_channel_boundary.py:130` 命中 1 处」，但该事实的 pattern 与 command 只含 `probe_record_version` 等新字段名，不含 `probe_version`，该命中读数无法由记录复现。
- **evidence**: `plan.md:310` pattern = `probe_record_version|cli_resolved_path|scan_mode|target_sha256|matched_protocol|marker_hits|carrier_shape|probed_at|"label":|"cli":`；`probe_record_version` 不含子串 `probe_version`，故旧名不在扫描面内。同一 record shape 下 F9 已按 `F-15` 修复对齐 pattern 与 command。
- **category**: 内部不一致

### r2-wp02-F013 — `data-model.md` 对 owner 页「表二」的指代精度与同文件其余位置不一致
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `data-model.md:49` · 对照 `data-model.md:88` · `data-model.md:90`
- **statement**: `:49` 以裸「表二」指代 owner 页 C-009 的载体形态判定表，而同文件 `:88` 写作「owner 页通道节 C-009 **表一**」、`:90` 写作「owner 页通道节 C-009 **表二**」。
- **evidence**: `data-model.md` 自身只有一张表（`:37-45` 的读数↔理由对应表），无「表二」；裸指代会把读者引向本文件内不存在的对象。该句由 FR-032 的可采纳性前提新增。
- **category**: 歧义

---

## 4. 已核对且未发现异常

1. **FR → 条款表**：`feature-ref.md:66-102` 共 35 行，`FR-001…FR-035` 连续无缺；被引条款 82 个，覆盖 `C-001…C-082` 全部，**未引用 0、越界 0**；条款所属契约文件与 `plan.md:388` 声明的六段区间（含 `C-080` → channel-owner、`C-081` / `C-082` → channel-selection）**零冲突**；六份契约的引用计数 20 / 15 / 12 / 10 / 16 / 9 与声明一致。
2. **SC 表**：`feature-ref.md:108-120` 共 13 行，`SC-001…SC-013` 连续无缺，`final` 7 / `supporting` 6。
3. **制品集与交付根**：`plan.md` Expected Artifact Set 32 行（13 `standard-spec-stage` + 9 `feature-delivery` + 8 `pinned-test` + 2 `lifecycle-target`）；9 个 `feature-delivery` 成员（1 create + 8 modify）与 `feature-ref.md:19-27` 的 9 行交付根逐路径一致；Mirror Obligations 10 行与 `feature-ref.md:39-48` 逐行一致。
4. **Constitution Check**：24 行（I…XXIV）编号连续、无缺行 / 错号 / 重号；`plan.md:68` 的「24 行全部维持 ✅ Pass」与表行数一致（唯一结构偏差见 `r2-wp02-F010`）。
5. **data-model 结构计数**：`plan.md:387` 声明「4 entities + 6 条关系不变量」与 E-1…E-4 四个实体、`## 关系与不变量` 的 1…6 六条一致（本包机械核对 = 6）。
6. **E-2 封闭理由域**：声明「封闭八值」与表内 8 个互异值一致；`quickstart.md:98` 的「`unsupported` 细分四类」与表内 4 个 `unsupported` 理由一致；`plan.md:55` 的「五种具名情形」= 4 个 `unsupported` 理由 + `undetermined` 一类。
7. **FR-032…FR-035 的设计落点**：`plan.md:374-379` 表逐行与 `data-model.md:49` / `:72` / `:73` / `:107` / `:109` / `:110`、`quickstart.md:100` / `:108` 及 `feature-ref.md:99-102` 的条款映射一致。
8. **Decision Tension 结构**：确定性校验器 `status: ok`、`records: 4`、六标签全 `pass` / `severity 0`（见头部）；四条记录的六个字段标签全部在场且非空。
9. **Fact Impact Sweep 计数**：`plan.md:214` 声明「11 条事实类」与 F1…F11 一致；E-3 六字段与 E-4 十二字段在 F1 + F11 下全覆盖。
10. **F9 的既有漂移披露**：`plan.md:295` 记录的 `GATE_TOTAL = 27` vs 实测 `blocking confirmation gates: 30` 属已记录在案的既有基线漂移，按 `detection-and-severity.md` § DO-NOT-FLAG 不作为发现。
11. **「五处既有目录」未判为发现**：`plan.md:147` 的「五处既有目录」与 Source Code 树的 7 个条目存在计数差，但存在自洽读法（框架源树的 5 个目录：`shared/`、`scripts/python/`、`skills/internal/run-agent/`、`skills/internal/create-team/`、`skills/external/sdd-loop-driver/`，`docs/` 与 `tests/` 另计），本包按噪声下限不报。
12. **传播面上限**：本包 4 条 LOW 的 `propagation_surface` 均为 `none`，1 条 HIGH 与 8 条 MEDIUM 均为非 `none`，无上限违规行。

---

## 5. 本轮须由编排者裁定的项

1. **`r2-wp02-F001`（HIGH）需要裁定而非纠正**：读域内并存两种写入方映射（`data-model.md:68` vs `plan.md:140` / `:175` / `feature-ref.md:24`），任一读法都要求改动一处制品；本包只读，不就地修平。
2. **`r2-wp02-F001` 的验证波**：本包禁止派发子代理，该 HIGH 未经验证波确认；归并者 MUST 按 §5.5 处置。
3. **`r2-wp02-F005` / `F008` / `F009` 的跨域核实**：三条均需读域外文件（`requirements.md` / owner 页 § Carrier Evidence）才能定案，本包只记录读域内的断言冲突。
