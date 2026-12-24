# analyze-r2-a1 findings — 134-skill-delegation (round 2 full re-run after repair-r1)

- **Package**: analyze-r2-a1 / line `134-skill-delegation` / run `r20261221T070615Z-134a` / round 2 (full re-run; repair-r1 touched all 3 declared artifact domains → full-rerun mandatory condition met)
- **Read domain (only)**: `.specify/specs/134-skill-delegation/requirements.md` (REQ), `.specify/specs/134-skill-delegation/checklists/requirements.md` (CL1), `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md` (CL2), `.specify/features.md` (IDX, 134 row + Total Features), `.specify/features/134-skill-delegation.md` (DET), `test-evidence/analyze/a1-findings.md`, `test-evidence/repair-r1.md`, `test-evidence/eas-snapshot-896b3f05d.txt`, `test-evidence/dirty-file-baseline.txt`, `test-evidence/verbatim-check.txt`; calibration owner files (`analyze-artifacts` SKILL + its two references, fast-fail guideline) used for format/severity only.
- **Write surface**: this file only (`.specify/specs/134-skill-delegation/test-evidence/analyze/r2-a1-findings.md`). No existing file modified; no commit/push/dispatch/branch change; no journal.md.
- **Concurrency reading**: `requested=24 / effective=1 / effective_reason=single-unit`
- **Counts (round-2 new findings)**: CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 2 / total 2
- **Carried dispositions (round 1, 22)**: `fixed` 5 (a1-F001…F004 + a1-F014) / `deferred` 17 / `rejected` 0
- **Residue rows (round 1 MEDIUM/LOW, 18 listed)**: open residue 17 (`status=open / disposition=deferred`); 1 closed by repair-r1 (a1-F014 `fixed`)
- **Fast-fail**: 未发现异常

## Round-2 new findings

### a1-R2-F001 — CL2 事实同步后仍指向未刷新的 `checklist-gates.txt` 证据文件
- **id**: a1-R2-F001 · **severity**: LOW · **category**: inconsistency · **propagation_surface**: `none`（checklist 证据指针，无下游制品继承）
- **artifact**: `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:6, :94`; `.specify/specs/134-skill-delegation/test-evidence/repair-r1.md:93`
- **statement**: repair-r1 把 CL2:6/:94 的 requirements 行读数由 464 改为 465（与当前 `validate-requirements.py` 实测 `scanned: 465 lines` 一致），但两处“逐字输出见 `../test-evidence/checklist-gates.txt`”指针未同步更新；repair-r1 后的门读数实际落在 `test-evidence/repair-r1-gates.txt`（repair-r1.md §4 明示；commit `9afc0a81b` 仅新增该文件，未触碰 `checklist-gates.txt`，后者仍是 checklist 阶段 464 行时的输出）。
- **evidence**: CL2:6=`本轮机械读数（2026-12-21，validate-requirements.py，逐字输出见 ../test-evidence/checklist-gates.txt）：status: ok，465 行…`；CL2:94=`…逐字输出 ../test-evidence/checklist-gates.txt（确认 requirements 未被破坏）`；旧 CL2:6 为 464 行且同指该文件；`git show --name-only 9be09ff18`/`9afc0a81b` 文件清单无 `checklist-gates.txt`；当前只读复跑 `validate-requirements.py` = `scanned: 465 lines`。
- **recommendation**: 将 CL2:6/:94 的证据指针改指 `test-evidence/repair-r1-gates.txt`（或保留 `checklist-gates.txt` 并追加一条 dated repair-r1 复跑记录），使“本轮机械读数”与被指逐字输出一致。

### a1-R2-F002 — FR-032「严格为」可编辑清单未列 Clarification 454 要求的 `shared/declarations/contract.yaml` append-only 登记
- **id**: a1-R2-F002 · **severity**: LOW · **category**: inconsistency · **propagation_surface**: `plan → tasks / 实现`（可编辑范围清单）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:266 (FR-032), :454 (Clarification), :334 (A-12)`; `test-evidence/eas-snapshot-896b3f05d.txt:26-27`
- **statement**: FR-032 声明其可编辑既有 owner/接入面清单“对齐 …「FR-032 的真实改动落点与排除项清单」裁决”且“严格为”所列路径，但该清单未列 `shared/declarations/contract.yaml`；Clarification 454 明言新事实“经声明层读取时按 131/132 先例在 `shared/declarations/contract.yaml` append-only 登记”，EAS 快照亦含该文件及其镜像。FR-032 仅以“按声明层契约读取/登记”概括，严格清单与裁决清单的非穷尽/一致性表述不完全对齐（不影响 Clarification 454 与 plan 记录的登记落点，故为 LOW）。
- **evidence**: REQ:266 严格清单条目（subagent-definitions / run-agent / framework-map / skills.md 族 / docs/reference/skills/specification.md / skills-template / create-new-skill / create-skills（含 references checklist）/ improve-skills / run-skills / A-11 8 技能）= 无 `contract.yaml`；REQ:454=`…在 shared/declarations/contract.yaml append-only 登记…`；REQ:334=`…按声明层契约读取/登记…`；eas-snapshot:26-27 含 `shared/declarations/contract.yaml` 与 `.specify/shared/declarations/contract.yaml`。
- **recommendation**: 在 FR-032 可编辑清单中补入 `shared/declarations/contract.yaml`（append-only 登记）或显式注明该文件按声明层契约登记属清单的受权例外，使“严格为”与 Clarification 454 完全一致。

## Carried dispositions — round 1 a1 findings (a1-F001…a1-F022)

| id | severity | status | disposition | reason / evidence (post-repair) |
|----|----------|--------|-------------|----------------------------------|
| a1-F001 | HIGH | closed | fixed | REQ:235 FR-001 与 REQ:385 SC-010 ① 统一为唯一窗口（`**Input**` 行 `User description: "` 前缀与行末闭引号 `"` 之间 payload，前缀/闭引号排除）+ canonical 278 字符 / UTF-8 704 字节 / SHA-256 `26290ce8…0ad` + 已提交快照 `verbatim-check.txt`（复算命令实测输出 `278 704 26290ce8…`）；REQ:229 新增第 25 条 Edge Case；REQ:398 SC-010 Source 更新；verbatim-check.txt 记录结构偏移 double-space 56/150/212、embedded quote 216/219 与 PASS。 |
| a1-F002 | HIGH | closed | fixed | REQ:255 FR-021、REQ:259 FR-025、REQ:453 (A-08 Q/A)、REQ:455 (FR-025 Q/A) 全部改为 roster 机器读单一真源 = fact `shared/declarations/facts/skill-delegation.yaml` 的 `driver_loop_targets`（初值仅 `sdd-loop-driver`；owner 页只留含义与指针）；全文无残留“由 [[STR-001]] 声明” roster 语句（FR-021/FR-025 已不再引用 [[STR-001]]；命中 “由 [[STR-001]] 声明” 的 A-04 仅指内联理由码）。 |
| a1-F003 | HIGH | closed | fixed | REQ:266 FR-032 已拆分「可编辑既有 owner/接入面清单」与「只读指针引用 owner 清单（MUST NOT 改写）」；`superagent-definitions.md` 仅在只读清单，131 owner 显式禁改；可编辑清单与 REQ:454 Clarification 落点一致（a1-R2-F002 仅为 contract.yaml 未列的小项）。 |
| a1-F004 | HIGH | closed | fixed | REQ:385 SC-010 ②③④：EAS 快照 `eas-snapshot-896b3f05d.txt` member_count=69，`list_sha256` 复算=`269f456ec8fcc188b615e6a347cdb34673d8984649502a8fef2bed62dfa6dcb0`（awk 复算一致）；比较命令改 `git diff --name-only 8dd79206…`（含工作树）∪ `git ls-files --others --exclude-standard`；dirty-file 基线 `dirty-file-baseline.txt` 在位并指针至 REQ:336 A-14；显式 8 阶段枚举取代“本阶段”；无 push 与推翻条件/复算命令齐备；REQ:398 Source 更新。 |
| a1-F005 | MEDIUM | open | deferred | SC-010 不变量仍只写“未修改 131 owner 文档…”，全文无 `delegation-reuse`/`未落地`，与 REQ:448 Clarification 声称的“SC-010 增加不依赖未落地载体约束”不符。 |
| a1-F006 | MEDIUM | open | deferred | REQ:425 Q-02 仍 `deferred — owner: /speckit.plan`；DET:44-45 记录 plan 已裁定 Q-02（检查器 + 最小事实 5 键）；CL2:6/:95 仍记 deferred。 |
| a1-F007 | MEDIUM | open | deferred | REQ:379 SC-004 仍写“A-11 的 8 个既有技能回填后未声明审计 error 数为 0”，未明示 FR-025/Clarification:455 的 61 个既有技能双层 census 口径。 |
| a1-F008 | MEDIUM | open | deferred | REQ:245 FR-011 仍为“至少包含”+“任一必需字段缺失即阻断派发”，未区分必需/可选字段；快速失败重复列举仍在括号内。 |
| a1-F009 | MEDIUM | open | deferred | REQ:247 FR-013 “返回者身份”未链接 FR-027 身份集，`harness=<解析路径>`/`harness=absent` 无解析算法/owner，必需项记录位置未指明。 |
| a1-F010 | MEDIUM | open | deferred | REQ:243 FR-009 多理由并存优先级未定；FR-006/FR-009/FR-024 要求的 form/reason/delegation 记录字段未进入 FR-013 必需回传项。 |
| a1-F011 | MEDIUM | open | deferred | REQ:239 FR-005、REQ:250 FR-016、REQ:252 FR-018、SC-005 与矩阵仍未定义 `inline-session` 是否计入“委派边”深度/循环计数。 |
| a1-F012 | MEDIUM | open | deferred | REQ:257 FR-023/FR-025 仍无重复 `## Delegation Declaration` H2 节的 finding 码或行为；注释词法、malformed vs 空条件优先级、invocation 语境与 `/name` 规则未入 FR-023。 |
| a1-F013 | MEDIUM | open | deferred | REQ:270-284 边界表仍 11 行（9 否 + 2 是），未补 FR-031 的 131 读数记录 vs 逐单元 Wrap-up 记录类边界行；CL2:95 仍记 plan C03 要求 12 行。 |
| a1-F014 | MEDIUM | closed | fixed | REQ:266 FR-032 可编辑清单已点名 `templates/skills.md` 与 `.specify/skills.md` / `.specify/templates/skills.md`（技能指南指针；源与双写/镜像逐字节一致），配合 SC-007/SC-009 镜像零漂移与两树一致覆盖框架源；FR-026 未改但不再构成唯一指涉。 |
| a1-F015 | MEDIUM | open | deferred | REQ:261 FR-027 仍使用未定义的“合格单元”（“运行时实际执行并到达 wrap-up 的每个载体各为一单元”未命名为定义或指向 owner 节锚）。 |
| a1-F016 | MEDIUM | open | deferred | REQ:264 FR-030 “按同一规则具权的调用者”无定义/节锚，补跑三步“写入指针”的位置/格式未定义。 |
| a1-F017 | LOW | open | deferred | REQ:259 FR-025/REQ:379 SC-004 仍未声明未声明审计扫描面（`SKILL.md` 正文 only，排除 `references/**/*.md`）与仅标准库/无网络/确定性输出义务（DET:47 T-003 仅记于 plan）。 |
| a1-F018 | LOW | open | deferred | REQ:262 FR-028 仍写“并在已登记时传 `--feature-id <ID>`”与 REQ:451/:180 “有特性上下文时传”不一致，“已登记”无指涉，同键重复约束句仍重复一次。 |
| a1-F019 | LOW | open | deferred | REQ:266 FR-032 仍只枚举 3 类 fact 值域（finding 码/声明行文法 token/driver-loop roster），DET:45 记录 5 statement keys（增 `execution_context_verbs`、`audit_exclusion_markers`）；A-12 REQ:334 同 3 类。 |
| a1-F020 | LOW | open | deferred | Citation convention（REQ:420）仍未被正文遵守：表外 `isolated-subagent` 11 处/10 行（9 行无 [[STR- 同现）、`inline-session` 5/5（4 行无 token）、`## Delegation Declaration` 9 处/9 行（1 行无 token）、`no-isolated-carrier` 4 处、`malformed-delegation-declaration` 1 处（部分行有同现 token 但仍复制原文）。 |
| a1-F021 | LOW | open | deferred | Shared Strings `Consumed by` 仍漏 10 处实际 FR/SC 引用：STR-001 漏 SC-001/SC-007（FR-021/FR-025 的旧漏项随修复消失）；STR-002 漏 FR-008/SC-002；STR-003 漏 FR-008/SC-002；STR-004/005/006 各漏 SC-002；STR-007 漏 SC-004。 |
| a1-F022 | LOW | open | deferred | REQ:259 FR-025/SC-004 仍无静态 >2 条委派边的 finding 策略（无码/新码/按 STR-008）与 STR-007 静态 finding/运行时理由双角色声明；REQ:380 SC-005 同。 |

## Residue rows — round 1 MEDIUM/LOW (skill residue contract)

| id | severity | status | disposition | reason / anchor |
|----|----------|--------|-------------|-----------------|
| a1-F005 | MEDIUM | open | deferred | 未修；REQ:385 SC-010 不变量缺“不依赖未落地 delegation-reuse carrier”半句 vs REQ:448。 |
| a1-F006 | MEDIUM | open | deferred | 未修；REQ:425 Q-02 仍 deferred vs DET:44-45 plan 已裁定。 |
| a1-F007 | MEDIUM | open | deferred | 未修；REQ:379 SC-004 只写 8 技能 vs REQ:259/455 61 技能口径。 |
| a1-F008 | MEDIUM | open | deferred | 未修；REQ:245 “至少包含”/必需字段闭集冲突。 |
| a1-F009 | MEDIUM | open | deferred | 未修；REQ:247 返回者身份/harness 解析规则缺口。 |
| a1-F010 | MEDIUM | open | deferred | 未修；REQ:243/REQ:247 多理由与具名记录载体缺口。 |
| a1-F011 | MEDIUM | open | deferred | 未修；inline 是否计入委派边在 FR-005/016/018/SC-005 未定义。 |
| a1-F012 | MEDIUM | open | deferred | 未修；REQ:257 声明文法边界（重复 H2/注释/malformed 优先级/invocation 语境）未闭合。 |
| a1-F013 | MEDIUM | open | deferred | 未修；REQ:270-284 边界表 11 行 vs plan C03 12 行（CL2:95）。 |
| a1-F014 | MEDIUM | closed | fixed | 已由 REQ:266 FR-032 点名 `templates/skills.md` 及镜像/双写一致关闭。 |
| a1-F015 | MEDIUM | open | deferred | 未修；REQ:261 “合格单元”未定义/无 owner 节锚。 |
| a1-F016 | MEDIUM | open | deferred | 未修；REQ:264 “具权调用者”与回填指针位置未定义。 |
| a1-F017 | LOW | open | deferred | 未修；REQ:259/379 审计扫描面与非功能义务仍在 plan（DET:47）。 |
| a1-F018 | LOW | open | deferred | 未修；REQ:262 `--feature-id` 条件/“已登记”/重复子句。 |
| a1-F019 | LOW | open | deferred | 未修；REQ:266/:334 3 类值域 vs DET:45 5 statement keys。 |
| a1-F020 | LOW | open | deferred | 未修；REQ:420 Citation convention vs 正文闭集字面量复制（当前计数见 carried 表）。 |
| a1-F021 | LOW | open | deferred | 未修；Consumed by 列漏 10 处（当前复算，见 carried 表）。 |
| a1-F022 | LOW | open | deferred | 未修；REQ:259/379/380 静态 vs 运行时 finding 边界未声明。 |

## Coverage / verification summary (round-2 recompute)

- **Mechanical counts (read-domain recompute)**: REQ validator exit 0 `status: ok` — `scanned: 465 lines, 44 definition rows, 15 shared strings`, 7 checks pass, 0 error / 0 warning; FR 34 (FR-001…FR-034, all body contains MUST), SC 10 (Path final 6 / supporting 4), STR 15 (STR-001…STR-015), A 16, RS 6, EP 6 (verified 5 / unverified 1〔EP-005〕), Q 4, US 7, 验收场景 28, Edge Cases 25, 边界表 11 行（9 否 + 2 是）, 等价/差异矩阵 8 行, 显式排除 8 条, Key Entities 8 条, Clarifications 11 条 (REQ:447-457), `TODO/TKTK/???` 0, `C-NN` token 0；全部 [[STR-NNN]] 在 REQ 可解析（124 处）；34/34 FR 被 SC 行列出；25 FR 被 RS 行引用 + 9 FR 的不占 RS 行清单 = 34（无重叠/无缺口）；10 条 Measurement Source 齐备（SC-001…SC-010）。
- **FR/SC owner & closure checks**: FR-001/SC-010 委托谓词与 hash 复算一致（`278 704 26290ce8…0ad`；double-space 56/150/212；embedded quote 216/219；行末闭引号）; FR-021/FR-025/REQ:453/455 的 roster 单源均指 fact `driver_loop_targets`；FR-032 可编辑/只读清单与 131/反嵌套边界自洽（除 a1-R2-F002 LOW）；SC-010 ② 允许集/基线/不变量/失败条件/复算命令闭合且 EAS 快照 69 成员、`list_sha256` `269f456e…` 复算一致；dirty-file-baseline 自洽（main repo `.specify/trigger/index.json`、working/head sha、无 push 判据、closure_check）。
- **Checklists self-consistency**: CL2 validator exit 0 `status: ok` — `scanned: 104 lines, 40 items, 40 traceable, ratio 1.0`, 5 checks pass, 0 error / 0 warning; 40 条 CHK001…CHK040 连续/唯一、0 勾选、40/40 带追溯锚与维度标签、FR 34/34 + SC 10/10 引用、44 个不重复 Cnn 引用；`[Gap]` 0 条 ⇒ unchecked+unraised+undispositioned = 0（H 门满足）；CL2:6/:94/:95 与 CL1:18/:22 的计数同步与当前 REQ 一致（465/25/104/40）——但 CL2:6/:94 证据文件指针滞后（a1-R2-F001）；reader 字段 REQ:16-17 / CL2:8-9 位于前 40 非空行内且非空；CL2 dated Open-findings posture 保留为 checklist 阶段记录（repair-r1.md §5），CHK018/CHK027 等前提已由修复后的 REQ 回答，不构成新 finding。
- **Feature 134 binding & registries**: IDX:7 `Total Features`: 127，数据行 127；IDX:143 的 134 行 Status=Planned、Details=`.specify/features/134-skill-delegation.md`、Spec Path=`.specify/specs/134-skill-delegation/requirements.md`，含 requirements/clarify/plan/tasks/checklist 五段 dated 记录；DET:6 Status=Planned、DET:92-96 Status Tracking requirements→clarify→plan→tasks→checklist 一致，Last Updated DET:8 含 checklist 记录；REQ Related Feature（:22-42）候选 12（013/019/027/028/058/060/083/095/096/122/123/131）全“不改绑”，与 A-03/Q-01/Clarification:447 一致；REQ:5 `**Status**: Draft` 由 :6-9 声明为 authoring annotation（非生命周期）。未见特性链接漂移；repair-r1/analyze 记录尚未写入 IDX/DET 阶梯属进行中的 analyze 阶段（不判 finding）。
- **Constitution**: `.specify/constitution.md` 不在读域，未作为判定依据；域内宪章原则/指针之间未见文本冲突，0 constitution-conflict finding。
- **Clarifications 11 条 consistency**: 已逐条对照 FR/SC/Assumptions/Edge Cases/Open Questions/Shared Strings；Q-01/Q-03/Q-04 与 A/SC/Edge Cases 对齐；Q-02 见 a1-F006；残余差异点均在 carried/residue 表（F005/F007/F018/F019/F020/F022 等）。
- **Fast-fail / discipline reading**: 只读分析；唯一写入本文件；既有文件零改动；未提交、未 push、未派发、未创建/切换分支、未写 journal.md；`未发现异常`。
