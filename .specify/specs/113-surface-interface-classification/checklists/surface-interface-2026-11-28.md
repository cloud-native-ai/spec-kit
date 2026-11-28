# Requirements Quality Checklist: Surface Interface Classification — 人读自然语言接口与机读程序化接口

**Purpose**: 需求写作质量的“单元测试”——校验 `requirements.md`（What）的完整性、清晰性、一致性、可测量性与边界覆盖；`plan.md` / `tasks.md` / `contracts/` / `quickstart.md` 仅作缺口探针，不评分。
**Created**: 2026-11-28
**Feature (Requirement Scope)**: Feature 113 — [feature detail](../../../features/113-surface-interface-classification.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: [plan.md](../plan.md) · [tasks.md](../tasks.md) · [contracts/](../contracts/) · [quickstart.md](../quickstart.md)

**Note**: 本清单由 `/speckit.checklist`（技能 `create-checklist`）生成，测的是需求文本，不是实现行为。条目为问句；`[x]` = 依需求正文判定成立，`[ ]` = 仍有缺口/含糊/冲突，逐条附一句判定与证据锚点，交由 `/speckit.analyze` 或需求修订处理。
**Depth**: Standard · **Audience**: Reviewer · **Focus**: 前两个相关簇——① 分类治理与机器可校验（单一所有者、封闭词汇、检查器确定性、迁移）；② 人读/机读回应契约（触发集、事实锚定、诚实边界、fail-closed）。无人值守自裁决（不访谈）。

## Requirement Completeness

- [x] CHK001 Is the owner-page boundary decidable — does the spec define what textual shape counts as “复述规则” versus a permitted pointer? [Clarity, Req §FR-001] — 成立：FR-001 同时给出正形态（只含路径指针）与禁止形态（MUST NOT 复述），与既有 One Source of Truth 纪律同读可判。
- [ ] CHK002 Does the spec specify how “面向使用者的文档 MUST 呈现该分类” is presented (which documents, what line form), is every surface covered (`status` / `measure` absent), and is the obligation measured by any SC? [Gap, Req §FR-015/§SC-006] — 缺口：呈现形态与漂移校验由 design 新增（C-111）；31 份既有命令文档不含 `status`/`measure`（PA9）；SC-006 不覆盖文档呈现。
- [ ] CHK003 Is the checker's finding vocabulary closed at the requirement level — are `dangling-classification` (with its scan roots and exclusions), `inventory-truncated` and `copy-disagreement` authorized by an FR, and is “重复分类” defined (two markers vs conflicting values)? [Gap, Req §FR-004/§FR-018] — 缺口：FR-004 只列缺失/重复/冲突；FR-018 授权悬空但无范围；截断与副本分歧来自 design（C-203/C-208）；重复形态由 C-103 收口。
- [ ] CHK004 Is the checker's own failure state specified separately from findings — what MUST an unreadable or undetectable tree do, and are the exit-code semantics (0/1/2) and the error-versus-finding boundary for missing roots required anywhere? [Gap, Req §FR-004] — 缺口：需求层无错误态与退出码条款；design 以 `owner-unavailable`（exit 2）与 `inventory-truncated`（exit 1）新增（C-106/C-204），“错误不得转绿”无需求级义务。
- [ ] CHK005 Is `unclassified` a presentation literal or a vocabulary value — does the spec reconcile Edge Case “显式列为 unclassified” with FR-002's closed binary, and who owns its appearance and removal? [Conflict, Req §FR-002 + §Edge Cases] — 冲突：FR-002 封闭二值；Edge Cases 写“显式列为 `unclassified`”；design 取“展示态、非标记值”（C-101/C-205），该区分与生命周期未写进需求。
- [ ] CHK006 Does the spec define what counts as “registered as a human entry” (the registration forms a checker must reject)? [Gap, Req §FR-008] — 缺口：FR-008 只说 MUST NOT 被注册；三种注册形态（命令模板体、顶层安装目录、可调用清单）是 design 新增（C-404）。
- [ ] CHK007 Does the spec bound the fail-closed refusal — is `human_entry = none` admissible under FR-008's “MUST 指向对应的人读入口”, and are “fail-closed” and “半程动作” defined as observable shapes? [Gap/Clarity, Req §FR-008] — 缺口：FR-008 未给 `none` 分支，也未定义拒绝的可观察形态；design 以 `human_entry: none` + 零派发/零写/零占位补足（C-403/C-406）。
- [ ] CHK008 Is the downstream / client-install migration path specified — what a refreshed client tree sees, whether a missing token is a finding, and the re-initialization remedy with its documentation owner? [Coverage, Req §FR-003] — 部分覆盖：clarify 裁定镜像与副本继承；客户端刷新后的状态与补救只在 design C-508，且 FR-015 不覆盖该文档。
- [ ] CHK009 Is the rollout partition authorized at the requirement level — do A-07's surface families cover the design's separate foundation unit (B0), must a non-surface family (templates/docs) still carry a runtime inventory, and is per-batch revertibility a requirement? [Completeness, Req §A-07/§FR-011/§FR-012] — 缺口：A-07 只列表面族；design C-601 另设 B0 并称五单元；B4 无表面可盘；回滚性只在 C-609。
- [ ] CHK010 Does an FR own the migration record, and is “脚本豁免集合” defined anywhere in the spec? [Coverage/Dependencies, Req §Edge Cases] — 缺口：Edge Cases 要求“迁移须显式记录”“脚本豁免集合的任何有意变化须逐条登记”，但无 FR 建立记录、无位置/所有者，且“脚本豁免集合”在全文再无定义与出现。
- [ ] CHK011 Do the inventory view fields satisfy FR-003's “（表面、类型、分类、来源）”, with “来源” distinguished from the retired provenance meaning, and does the Surface entity's “契约所有者” appear in the view? [Consistency, Req §FR-003/§FR-002 + §Key Entities] — 需澄清：design 视图以 `layer`/`path` 承载来源、无独立 `source` 或 `contract_owner` 字段；“来源”与已退役的来源语义的区分未在需求中写明。
- [ ] CHK012 Is a per-surface `## Default Response` declaration (three fields per external surface) a stated requirement with a success criterion, rather than a design-only gate? [Gap, Req §FR-005/§FR-007] — 缺口：C-307 把声明块设为 51 个 external 表面的硬门禁并成为完成条件（C-604）；需求与 SC 均未要求该声明产物。
- [x] CHK013 Is the surface population exactly commands and skills, or do machine-facing scripts also count? [Ambiguity, Req §Key Entities/§FR-003] — 成立：Key Entities 定义 Surface = 命令或技能，FR-003 只枚举二者；plan PA3 的“skills and scripts”措辞是 plan 侧待收敛的表述，不是需求缺口。
- [ ] CHK014 Are the 61 existing `classification` values re-validated under the facing meaning, or inherited without re-adjudication? [Assumption, Req §A-01/§FR-002] — 缺口：既有取值按旧的来源/依赖语义赋定；接受为面向声明是 plan PA6 的前提（61 个 0 分歧），需求未要求也未禁止重新裁决。
- [ ] CHK015 Is the completion criterion defined — which finding kinds must be zero, whether declarations/docs/substitutions are part of it, and who runs the checker when? [Completeness, Req §FR-011 + §Edge Cases] — 缺口：Edge Case 用未定义的“完成判据”；design C-604 的复合门禁无 FR 来源；需求未说完成时由谁、在何时运行检查器。
- [ ] CHK016 Are the enforcement carrier, the declared invocation channel (`human-chat` / `programmatic`) and the lookup-before-routing step stated requirements? [Gap, Req §FR-008] — 缺口：FR-008 只描述行为结果；载体（`/speckit.skills` run 意图）、通道字段与先查 `lookup` 的步骤由 design C-407 新增，quickstart S-6 已按设计执行。

## Clarity & Decidability

- [ ] CHK017 Is “无人值守 / 非交互运行” defined — what makes a run unattended, and is its required behavior consistent between FR-013 (stop) and FR-010 (humanize no-arg)? [Ambiguity, Req §FR-013/§A-06/§FR-010] — 含糊：需求仅给“无可对话用户”的举例；无人值守下 humanize 无参是汇总还是停止，由 design 单方裁定。
- [ ] CHK018 Are the trigger and response vocabularies stated once with decidable definitions — is “模糊输入”（Input/US3/SC-002/Key Entities）the same trigger as “无法理解的自然语言输入”（FR-005）, and is FR-005's response list（摘要、现状说明或具体的澄清问题）exhaustive? [Ambiguity/Consistency, Req §FR-005 + §Input/§US3/§SC-002] — 含糊：同一触发两个术语并存；design 收口为三类响应（C-302）但需求未声明闭集。
- [ ] CHK019 Is “事实锚点” defined, and is “当前会话” tied to one observable store so SC-003 traceability is judgeable? [Ambiguity, Req §SC-003/§FR-006/§FR-010] — 含糊：锚点形态（会话轮次 / 路径 / 命令加读数）未定义；“当前会话”未说明是 agent 上下文、`.specify/session/` 还是导出历史。
- [ ] CHK020 Is “裸 usage/flag 矩阵” decidable — what output shapes count, is “有价值的默认回应” (FR-009) bounded, and can a deterministic check observe a chat surface's default output at all? [Ambiguity/Measurability, Req §SC-002/§A-03/§FR-009] — 含糊：A-03 只给语义定义；design 的机械检查读取的是声明文本而非运行时输出，SC-002 按字面不可机械观测。
- [ ] CHK021 Is the programmatic contract's mandatory content closed — FR-008's “退出码或输出 schema” is a disjunction while the design requires four fields (invocation/inputs/outputs/failure)? [Ambiguity, Req §FR-008] — 不一致：需求为“或”关系，design C-402 为四项合取；该宽化未按 FR-012 记为替代。
- [x] CHK022 Is the humanize “five-section 报告形态” resolvable by pointer, and is its live owner distinguished from the dated 080 design record? [Traceability, Req §FR-010] — 成立：FR-010 只要求沿用既有报告面；design 把域与顺序改归 `references/run-mode.md`，dated record 不动（C-311）。
- [ ] CHK023 Does FR-012 define who “批准” an intentional substitution and how approval works when no user is present, and does the FR's machine-contract scope cover a human-facing behavior change (humanize empty-call)? [Ambiguity, Req §FR-012/§SC-005] — 含糊：审批人、载体与无人值守处置未写；humanize 行为变更被登记为 FR-012 替代，但 FR-012 的范围是机器契约。
- [ ] CHK024 Are the humanize no-argument boundaries specified — “无参数” versus options-present-but-empty, the unattended no-arg outcome, and the dispatch constraint as one value (zero dispatch vs no new executor; RS-008 says 零派发, FR-010 says MUST NOT 派发新的执行体)? [Ambiguity, Req §FR-010/§RS-008/§FR-013] — 含糊：三处边界由 design 裁定（run-mode 第五行、no-input 拒绝保留、C-312）；SC-003 不检验派发约束的强度。

## Consistency & Traceability

- [x] CHK025 Do FR-002 (closed binary), FR-017 (declared-not-inferred) and the layer-conflict edge case agree without a silent third state? [Consistency, Req §FR-002/§FR-017 + §Edge Cases] — 成立：目录层只可抬冲突、不可推断；design C-105/C-110 同读。
- [ ] CHK026 Is every SC traceable to at least one FR and every FR to at least one SC or acceptance scenario — notably FR-007, FR-015, FR-016, FR-017 and FR-018 carry no SC tie? [Traceability, Req §Success Criteria/§FR-007…§FR-018] — 缺口：5 条 FR 无 SC 承接（FR-015 亦无验收场景），宪法 IV “验收场景变为自动化测试”无法从 SC 侧派生。
- [ ] CHK027 Is the Shared Strings table complete — is FR-002 listed as a consumer of STR-003/STR-004 — and is the equivalence stated only at its owner rather than restated in Key Entities? [Consistency/Traceability, Req §Shared Strings/§Key Entities/§FR-002] — 缺口：FR-002 正文引用 STR-003/004，但 Consumed by 列未列 FR-002；Key Entities 的“（=[[STR-003]]）”未标注为描述性。
- [x] CHK028 Are all 11 acceptance scenarios traceable to FRs, and does every P1 user story carry an independent test? [Coverage, Req §User Scenarios] — 成立：11 条 Given/When/Then 全部落在 FR-001…FR-013；US1–US5 均有 Independent Test。

## Measurability & Acceptance Quality

- [ ] CHK029 Is SC-002's “抽样验收” quantified — sample size, selection rule and pass rule — and is its cited Source (“检查器对人读面默认路径的断言”) required by any FR? [Measurability, Req §SC-002] — 含糊：抽样口径未定义；FR-004 的检查器只管分类，SC-002 声明的来源无 FR 支撑。
- [ ] CHK030 Is SC-004's “人读入口清单” identifiable as an artifact, and does any FR require a contract “文档” (beyond a declaration block)? [Measurability, Req §SC-004/§FR-008] — 含糊：需求未给清单或文档载体；design 以 `lookup`/inventory 与声明块承担（C-206/C-401），SC-004 的措辞超出 FR-008。
- [ ] CHK031 Is SC-006's “同一规则出现次数” reproducible — how is “同一规则” identified, by which named count method? [Measurability, Req §SC-006] — 含糊：无判定算子与命名检查器，实际只能退化为文本匹配。
- [ ] CHK032 Can SC-005's “差异为 0” be falsified — is the pre-change baseline a named captured artifact, is the diff surface enumerated, and is each contract attribute (退出码/schema) declared applicable per surface kind? [Measurability, Req §SC-005/§FR-012] — 部分：SC-005 括注三类差异面；基线捕获点未规定；命令（聊天入口）无退出码/schema，“每条属性按表面类型适用”未声明。
- [ ] CHK033 Is SC-001's coverage measured against an enumeration source independent of the checker it gates, and is the reading mode (framework-source vs client-install) determined? [Measurability, Req §SC-001/§FR-003] — 含糊：覆盖率由同一个“缺失即失败”的检查器自证，无独立枚举 oracle；SC-001 未点名本仓读数模式。

## Scenario & Edge-Case Coverage

- [ ] CHK034 Are exception/recovery scenario classes covered — checker failure, truncated enumeration, and mid-batch (partially rolled out) states? [Coverage, Req §Edge Cases] — 缺口：8 条边界案例覆盖迁移遗留与人类误触，但无“检查器自身失败”与“批次中途状态”两类。
- [ ] CHK035 Is every dual-use surface required to document its programmatic contract alongside its response declaration — Edge Case 说“另一条路径保留为程序化契约并文档化”，而 design 只给 external 表面回应块、契约块只要求 internal？ [Conflict, Req §Edge Cases + §FR-008/§FR-009] — 冲突：双用途表面的程序路径文档化义务在需求中成立，设计中丢失。

## Dependencies & Assumptions

- [ ] CHK036 Are the non-functional boundaries complete and consistent — “既有零外传边界” named by owner pointer, and is the spec's number discipline self-consistent (Overview “31+/60+” vs FR-011 “数量由程序派生”, FR-016 frozen baselines)? [Non-Functional/Dependencies, Req §FR-016/§FR-011 + §Overview] — 缺口：零外传边界无 owner 指针；Overview 的 31+/60+ 是未标注的时点读法；冻结基线（33/61、94-unit 账本）只在 plan/tasks 层。
- [x] CHK037 Are assumptions A-01…A-08 validated or explicitly resolved by the design? [Assumption, Req §Assumptions] — 成立：A-05 的 owner 页命名由 plan 落定，其余假设在 plan/contracts 均有承接或论证。
- [ ] CHK038 Are all consumers of the old provenance meaning enumerated — beyond `script-interface-check.py`, the shared `EXCEPTION_LIMBS` second definition point (`script_interface_cli.py:139`) and the live documentation pointer (`.specify/glossary.md:146`)? [Dependency, Req §FR-002/§Edge Cases] — 缺口：需求只点名一个机器消费者；另两处活消费者由 tasks 阶段计划外发现（T010/T021 承接），需求未涵盖。
- [ ] CHK039 Are the RS-table Premises (`EP-001…EP-011`) resolvable from the requirements artifact, or must every reader open `plan.md`? [Traceability, Req §Runtime Stack] — 缺口：EP 定义只在 plan §Execution Premises；requirements 单独阅读时 Premises 列不可解析。

## Notes

- **判定口径**：`[x]` 表示按需求正文即可成立（可判、可测或已由 requirement 自身指派给明确 owner）；`[ ]` 表示需求文本仍欠指定，逐条附一句判定。未勾选条目不阻塞本阶段，交 `/speckit.analyze` 或需求修订处置。
- **检测来源**：缺口发现按 `shared/workflow/objective-analysis-gate.md` 委派两个新鲜上下文只读检测器（同作者条件成立：全部工件由本线同日多轮撰写）——A 读 requirements.md + 宪法（19 条，16 采纳 / 3 弃用）；B 读 requirements.md + plan/contracts/tasks/quickstart（18 条，17 采纳 + 1 降级为 plan 侧表述）。作者逐条复核、合并与判级；逐条处置与降级率记录在 `../test-evidence/checklist-stage-2026-11-28.md`。
- **前序清单**：`requirements.md`（requirements/clarify 阶段，2026-11-28）保持原样，本文件为 checklist 阶段新建，不覆盖既有清单。
- **计数**：39 条；2 个相关簇；全部条目带追溯标签（100% ≥ 80% 门槛）；软上限 40 未超；`[x]` 6 条，`[ ]` 33 条。