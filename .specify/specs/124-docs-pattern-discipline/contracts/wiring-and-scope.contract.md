# Contract: 落位、接线、两顶帽子与范围（wiring-and-scope）

**Feature**: 124-docs-pattern-discipline → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**FR 覆盖**: FR-017, FR-018, FR-019, FR-022, FR-023

本契约规定规范正文的唯一落位、命令/技能的增补式接线、两顶帽子、范围纪律与基线诚实。它不规定 R1/R2 的规则内容（归前两份契约与 owner 页）。

## 条款

- **C-17** (single normative home): R1 与 R2 的**规范正文** MUST 只落在 `docs/concepts/documentation-model.md`（或其明确声明的子 owner），全仓规范正文计数 = 1；`templates/commands/docs.md`、create-docs / improve-docs 与其余位置 MUST 按「仓库路径 + 节锚点」指针引用（`docs/concepts/documentation-model.md#<anchor>`），MUST NOT 复述规范正文。落位形态 MUST 为增量节：R1 内容纪律节 + R2 导航与索引纪律节；**既有节字节级保持不变**（另按 C-23 补 Readers/Purpose 两行）——其**判定形态**（analyze 修复，2026-12-11）：referent = `BASELINE` 提交中的该文件；比较单位 = 既有六节（各 `##` 节）正文字节串；判据 = `git diff BASELINE..HEAD -- docs/concepts/documentation-model.md` 在既有节区域零删除/零修改行，新增行仅限 (α) 首个 `##` 前的两行声明（插入锚点固定：标题引文块之后）与 (β) 文件末尾的两个新 `##` 节；**(α)(β) 插入点处由 Markdown 分节所需的空行视为该增量的一部分，不另计新增行**。owner 页自身作为 R1/R2 的 owner 文档受边界 ① 豁免，但新增节 MUST NOT 重列其他 owner 的枚举/值（自指纪律）——**「重列」的操作判定**：只允许纯指针句（owner 路径 + 锚点 + 角色名）；MUST NOT 以列表/枚举/表格成组出现其他 owner 枚举的两个及以上成员名，MUST NOT 写出阈值/计数的具体数值；**「存量重复不被扩大」的比较单位** = 基线枚举成员名集合；**「命中」的作用域（analyze 回环 2 修复，2026-12-11）**：命中判定只针对**枚举成员名的复制**——(a) 以列表/枚举/表格成组（≥2 成员）重述他 owner 的枚举；(b) 以某个成员名作为其所属枚举的代表复列。**规则句自身的必需指称不计入命中**：R2 索引纪律句为定义源集 / 可达性 / 根入口角色而指称根入口与索引文件名（`README.md`、`index.md`）是规则的构成要件（C-13 的源集定义与 C-15 的裁决句正需要该指称），不是对他 owner 枚举的重述；判据 = 新增节对基线枚举成员名的命中（按上述作用域）为空。**指针目标按 owner 归属**：保留文件名 → **宪法 X**（按指针；`docs/decisions/` 的 ADR-0002 亦为其来源记录）；六类目录 / notes 生命周期 / 根条目登记表 → create-docs Desired-State Baseline（按指针）；reader 窗口阈值 → 既有 reader 引擎（按指针，不重列数值）。(FR-017)
- **C-18** (additive wiring): `templates/commands/docs.md` 与 create-docs / improve-docs 的既有流程结构 MUST NOT 被重写；本线只在其加入对 R1/R2 owner 正文的指针，以及 reconcile 的索引维护 / 检查义务（C-16）。具体落点：命令模板只在 `## Outline` 内以 `###` 子节增量（MUST NOT 新增 `##` 顶层章节、MUST NOT 写入 `R0 需求解析` 字样）；create-docs 的索引义务落 Desired-State Baseline 的非编号段落与 Reconcile Loop 的 R2/R6，MUST NOT 改变 baseline 的恰五个编号条目；**该非编号段落是义务指针**（duty 句 + 指向 owner 正文的路径锚点），不是规范正文、不得重述 R2 规则（C-17），也不构成「索引规则 owner」的第二声明（规则 owner 唯一为 owner 页 R2 节，C-15；analyze 修复）；improve-docs 的 R1/R2 检查落证据段与验证步骤，不改变其单文档边界与 never-create/move 约束。可复算判据：既有节与流程步骤保留；diff 为指针与义务增量。(FR-018)
- **C-19** (two hats): 命令模板改动 MUST 经 `scripts/python/regen-command-copies.py` 再生成 per-tool 副本（四份 docs 副本）；技能源编辑 MUST 在 `skills/external/`，`.specify/skills/` 镜像 MUST 经 `scripts/python/sync-mirrors.py` 生成；MUST NOT 只手改副本或镜像。可复算判据：`regen-command-copies.py --check` 对 docs 副本零漂移；`sync-mirrors.py --check` 的失败对集合与编辑前冻结基线逐对相同（SC-007）。(FR-019)
- **C-20** (closed range — two-level containment, evidence sink included): 变更集 MUST ⊆ plan 的 Expected Artifact Set **∪ 证据落点类**，且该并集 MUST ⊆ requirements 的允许差异集 ①–⑩。**证据落点类** := 本 spec 子树内的证据落点——`test-evidence/` 与 `notes/` 子树，加 spec 根 `coverage-baseline.txt`——**族类，不逐件枚举**，不构成 EAS 的第三套成员枚举（analyze 修复：27 成员投影之外的实际证据写面因此获得包含判定）。本 spec 根的驱动槽位名单文件（`baseline-failed*.txt` / `final-failed*.txt`；拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs，按指针，不重述）亦属**证据落点类**（analyze 回环 4 修复）。MUST NOT 修改 `.specify/constitution.md` 与范围外的命令/技能；MUST NOT 新增功能性脚本（本线零新脚本；守卫是 pytest 模块，不属脚本接口契约必需集）。**可复算判据（三合取）**：① 变更集 −（EAS ∪ 证据落点类）= 空（逐路径归类：EAS 成员 / 证据落点 / 违规）；②（EAS ∪ 证据落点类）− 允许集 ①–⑩ = 空；③ 变更集 − 允许集 ①–⑩ = 空；集合内结构不变量逐项成立（SC-008）。(FR-022)
- **C-21** (frozen baseline, zero-new): 读数 MUST 采用**相对基线**：既有语料的 R2 违规（无声明 / 孤儿）与镜像、测试的既有失败 MUST 在编辑前一次性冻结为基线并记录于 `test-evidence/`（本线镜像与 reader 面编辑前读数落 `test-evidence/pre-change-measurements.md`，与 T001 的写面一致；analyze 修复：基线位置唯一）；比较用名称 / 集合级差，MUST NOT 以条数相等或「全绿」代替；MUST NOT 通过缩小主体集或跳过检查制造假绿。**比较方向**：所有集合差单向 `current − baseline`（差为空即零新增）；基线条目转合规（如 owner 页补声明使基线内「无声明」条目转合规）属改善、不计回归；对称差不作判据（analyze 修复）。冻结基线文件即存量缺口的**记账载体**（具名列项：孤儿清单、无声明清单、既有 broken-link 清单；名称级）；本线 MUST NOT 修复存量、MUST NOT 另建 TODO/parked-idea 工件；收敛由后续 `/speckit.docs` 运行按 C-16 的 desired state 执行。可复算判据：基线文件存在、比较读数可复算、零新增违规。(FR-023)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-17 | FR-017 | owner 节差分（`git diff` 既有节零删除/零修改 + 顶部两行 + 末尾两个新节）；SC-001/SC-002 计数检索记录 |
| C-18 | FR-018 | 命令模板章节序列钉值（六章不变）+ outline 子节定位；create-docs baseline 五编号条目守恒；improve-docs 边界字面守恒 |
| C-19 | FR-019 | `regen-command-copies.py --check` rc 0；`sync-mirrors.py --check --only …` 与冻结基线比较 |
| C-20 | FR-022 | 变更集清单与逐文件归类记录（SC-008；三合取：变更集 ⊆ EAS ∪ 证据落点类、并集 ⊆ ①–⑩、变更集 ⊆ ①–⑩） |
| C-21 | FR-023 | 冻结基线文件 + 名称级集合差读数（SC-004/SC-010） |

## 守卫义务

- C-17/C-18 的形态由既有契约测试（`test_docs_command_template.py`、`test_docs_command_scenarios.py`）继续守卫，本线守卫 MUST NOT 削弱它们（`test_docs_pattern_discipline.py` 独立成文件，断言只增不减）。
- C-19 的判定是**相对**读数的复核与记录，MUST NOT 由守卫模块复跑 git 范围或镜像范围检查（那会形成第二个范围判定器）。
- C-20/C-21 在 review / verification 阶段按 SC-008 / SC-010 的度量口径执行并留痕。
