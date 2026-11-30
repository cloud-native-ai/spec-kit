# Requirements Quality Checklist: Red-Run Evidence as a First-Class Record — 红跑证据一等公民（red-run 三元组）

**Purpose**: 需求写作质量的「单元测试」——校验 `requirements.md`（What）的完整性、清晰性、一致性、可测量性、场景覆盖与边界；`plan.md` / `tasks.md` / `contracts/` / `quickstart.md` 仅作缺口探针，不评分。
**Created**: 2026-11-30
**Feature (Requirement Scope)**: Feature 116 — [feature detail](../../../features/116-red-run-evidence.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: [plan.md](../plan.md) · [tasks.md](../tasks.md) · [contracts/](../contracts/) · [quickstart.md](../quickstart.md) · [data-model.md](../data-model.md) · [feature-ref.md](../feature-ref.md)

**Note**: 本清单由 `/speckit.checklist`（技能 `create-checklist`）生成，测的是需求文本，不是实现行为。条目为问句；`[x]` = 依需求正文判定成立，`[ ]` = 仍有缺口/含糊/冲突，逐条附一句判定与证据锚点，交由 `/speckit.analyze` 或需求修订处理。计数与结构命题来自确定性 checker 与检测器的真实读取（见 `../test-evidence/checklist-stage-2026-11-30.md`），不手写。
**Depth**: Standard · **Audience**: Reviewer · **Focus**: 前两个相关簇——① 记录 schema 与唯一所有者（字段集、有效性与声称规则、基数与标签、指针纪律）；② 证据义务与可核验性（捕获时点、门禁可判定性、声称审计、加法性与分发）。无人值守自裁决（不访谈）。

## Requirement Completeness

- [x] CHK001 Are all mandatory sections present and are the stated counts complete and machine-verified (11 FR / 6 SC / 5 STR / 7 assumptions / 3 user stories / 8 acceptance scenarios / 7 edge cases / 4 key entities / 4 runtime-stack rows / 5 out-of-scope bullets)? [Completeness, Req §Functional Requirements/§Success Criteria] — 成立：180 行全文；定义行计数与 `validate-requirements.py`（0 error / 0 warning）一致；计数单位是行首定义行（naive `FR-` 命中 32 为正文引用陷阱，见 `../test-evidence/checklist-premises.txt`）。
- [ ] CHK002 Does any FR state that the feature's own rendered `verification.md` carries the labeled block and its shape duties (sorted/de-duplicated names, count equality), or does only Assumption A-03 and the template clause FR-005 carry that arrangement? [Completeness, Gap, Req §FR-005/§A-03] — 缺口：FR-005 只约束 `templates/verification-log-template.md`；`verification.md` 作为门禁扫描对象只出现在 A-03（假设）与设计 C-16，需求层无承载句（detector B8/C10）。
- [ ] CHK003 Do FR-005's carrier fields and FR-006's gate completeness set agree on STR-005, and is `red_run_evidence_path` given a validity rule at requirement level? [Consistency, Conflict, Req §FR-005/§FR-006/§SC-006] — 冲突：FR-006 的完整记录集合止于 STR-001…004（requirements.md:110），而 FR-005 要求载体携带 STR-005（:109）；路径存在且非空只是设计 C-03/C-16(D) 的有效性腿（detector A6/B1/C2）。
- [ ] CHK004 Is the "迁移/回归例外" declaration defined by value — who declares a test exempt, in what form, recorded where — given it is the sole switch that turns the whole obligation off? [Completeness, Gap, Req §A-04/§FR-006] — 缺口：该词在 A-04、FR-006 与 Edge Cases（:95）三处被使用，全文无定义；FR-006 的括注也未携带 A-04 的「存在红先行测试」腿（detector A3/B7）。
- [ ] CHK005 Does any FR assign the detection duty for prose claims (review、特性详情、阶段摘要), or is FR-007 only the correction duty after discovery ("凡发现 …")? [Coverage, Gap, Req §FR-007/§FR-004(iv)] — 缺口：FR-007 是条件式修正义务；设计把发现职责收窄到 `review-feature-quality` 的 P0（C-18），特性详情与阶段摘要无被指派的发现面（detector A11/C7）。
- [ ] CHK006 Is the non-claiming feature's observable state specified (zero blocks and no obligation, never an empty block), or only the absence of obligation? [Coverage, Gap, Req §A-04/§Edge Cases] — 缺口：需求只写「不产生记录义务」；「零块、非空块」的形态由设计 C-09 补出（detector C3，降为次级项）。

## Requirement Clarity

- [ ] CHK007 Does the requirement decide the record's cardinality — one record per feature vs one labeled block per red-first observation — and the label grammar that resolves a claim to a block? [Ambiguity, Req §FR-001/§FR-005] — 含糊：FR-001「唯一的 red-run record」与 FR-005「该块恰在…出现」为单数读法；逐观测分块与标签解析由设计 T-001/C-01 引入，需求未决（detector A1/B2/C4）。
- [ ] CHK008 Is "阶段摘要" a locatable artifact among the closed claim surfaces, given the neighboring members (review, feature detail) are real files? [Ambiguity, Req §FR-004(iv)] — 含糊：该名在框架源与本仓均无对应表面；class (iv) 的成员无法全部落位（detector A4）。
- [ ] CHK009 Is "MUST NOT 被读取" scoped to evidence consumption — so a review's first read and `run-determination --red-first-refs`'s readable-file check are compliant? [Ambiguity, Req §FR-002/§Clarifications] — 含糊：FR-002（:106）字面禁读，而 Edge Cases 保留引擎的可读性检查、review 必须先读到声称才能审计；「作为证据读取」与「物理读取」未区分（detector A2/B9）。
- [ ] CHK010 Is the claim-validity predicate's temporal/content residue — "同一特性线、早于实现落盘、覆盖同一测试集合" — stated as part of claim validity, and is the part the machine check cannot judge assigned to a named reading step? [Ambiguity, Req §FR-002/§FR-003/§Edge Cases] — 含糊：这些条件只在 Edge Cases（:97）与设计 C-05/C-16 的 RUN→READ 出现；FR-002 的判据只有三要素完备（detector A9/B6）。

## Requirement Consistency

- [ ] CHK011 Are the record's element sets and their counts consistent across FR-001 (three elements), FR-005 (five fields), Key Entities ("三要素 + 原始捕获路径") and SC-006 ("满足三要素")? [Consistency, Req §FR-001/§FR-005/§Key Entities/§SC-006] — 不一致：三 / 五 / 四 三种计数并存，未有一处声明其映射关系（detector A1+A7+C1）。
- [x] CHK012 Is the schema-ownership split internally consistent — the owner document owns the record schema, the glossary keeps the concept semantics (A-02), and every claim surface reaches the owner by pointer without restating it (FR-004/FR-009)? [Consistency, Req §A-02/§FR-004/§FR-009] — 成立：A-02 明写分工；FR-004 的指针形态（仓库相对路径 + `§ Verification Vocabulary`）与 FR-009 的单点定义一致。
- [x] CHK013 Is the additivity boundary stated consistently across FR-008's MUST-NOT list, §Out of Scope, A-05 and A-07? [Consistency, Req §FR-008/§Out of Scope] — 成立：smoke 三元组、六值状态集、测量阶梯、四条件、`Blocked` 迁移、closure checker 与引擎在各处为同一集合，无一项只在一处出现。
- [x] CHK014 Are the validity rules internally consistent — exit 0 invalid, empty failing list invalid, non-zero with positive count valid, and unreported names not exempting the record? [Consistency, Req §FR-001/§A-01/§Edge Cases] — 成立：FR-001 与 A-01、Edge Cases（运行器不报告失败名、收集错误、非零空清单）同读无矛盾。

## Acceptance Criteria Quality

- [x] CHK015 Does every success criterion name a measurement source and a completion path (final / supporting)? [Measurability, Req §SC-001…§SC-006 + §Measurement Sources] — 成立：6/6 SC 均有 **Path** 与 Source 行；SC-001/SC-002 为 final，其余 supporting。
- [ ] CHK016 Does any SC measure FR-003's capture-at-the-moment duty, or is the duty only asserted as the presence of a sentence? [Measurability, Req §FR-003/§SC-001/§SC-002] — 缺口：无 SC 引用 FR-003；设计侧只断言 owner 句子在场（C-06/C-07 的测试名），时序不能由文本在场证明（detector A10/B5）。
- [ ] CHK017 Is A-06's "两者在记录中必须可区分" given a decidable marking — a token, field or form — so a reader or check can tell a teeth-check record from a red-run record? [Measurability, Req §A-06/§FR-003] — 缺口：「可区分」无形态定义；设计 C-07 只要求 "marked as such"，无可断言的标记词（detector A10 变体）。
- [ ] CHK018 Is SC-003's "三要素重复定义数为 0" decidable — does the requirement define what counts as a 定义 rather than a mention? [Measurability, Req §SC-003] — 缺口：全文未给判据；设计以锚定 `^red_run_[a-z_]+=` 收口（plan M-02：naive `red_run` 命中 5 处均非 schema）（detector A5）。
- [ ] CHK019 Is SC-001's "移除或弱化一条要素" decidable — what counts as a weakening that MUST turn the guard red? [Measurability, Req §SC-001] — 缺口：「弱化」无阈值；可判定实例（移除退出码有效性腿）由任务 T010 提供，需求层未决（detector C5）。
- [ ] CHK020 Does FR-008 / SC-004 enumerate the "被点名既有契约测试" over which zero new failure names is claimed, making the containment claim a closed set? [Measurability, Req §FR-008/§SC-004] — 缺口：需求全文不含测试文件名；集合由设计 C-26 闭合为六个（detector B3/C6）。
- [ ] CHK021 Is the "运行器未报告失败名" representation pinned to a form a reading step can assert — A-01 requires the fact plus its basis, but fixes no literal? [Measurability, Req §A-01/§FR-005] — 缺口：机器断言形态（如固定短语）未定；设计 C-04 也只说 "state that fact together with its basis"（detector B11）。
- [ ] CHK022 Does any SC measure FR-010's forward-only duty (dated notes not retro-rewritten), or is it only a prohibition with no verification surface? [Measurability, Req §FR-010] — 缺口：无 SC 或测量源锚定 FR-010；设计只在 owner 断言句子在场（C-10）（detector C8）。
- [x] CHK023 Are SC-001/SC-002's pass/fail readings falsifiable — "误接受数为 0" and the mutation red→green pair both yield a binary verdict? [Measurability, Req §SC-001/§SC-002] — 成立：夹具逐例拒收 + 误接受计数 + 变异前后两跑，均为二值读数。

## Scenario & Edge-Case Coverage

- [x] CHK024 Are the primary scenario classes covered with Given/When/Then acceptance criteria — definition/reader (US1), capture + gate (US2), audit (US3)? [Coverage, Req §User Scenarios] — 成立：3 条故事共 8 条场景（P1×2 / P2×1）。
- [ ] CHK025 Does SC-002's rejection set authorize the invalid-shape classes the design's block grammar creates — duplicate key, key outside any block, two blocks with one incomplete — and per-observation block counting? [Coverage, Req §SC-002/§FR-005] — 缺口：SC-002 的拒收集合为「逐要素缺失、退出码 0、零失败」三类；`duplicate-key` / `orphan-key` / `two-blocks` 由设计 C-03/C-16 新增（detector B12/C9/A6）。
- [x] CHK026 Are the runner-output edge cases covered — names not reported, collection/import errors, non-zero exit with an empty failing list? [Coverage, Req §Edge Cases + §A-01] — 成立：三条均在 Edge Cases，且 A-01 给出「记录事实 + 依据」的处理。
- [x] CHK027 Is the no-claim case covered — Tests Mode OFF or only migration/regression exception tests produce no obligation? [Coverage, Req §A-04/§Edge Cases] — 成立：A-04 与 Edge Cases（:95）一致声明义务不产生。
- [ ] CHK028 Is the cross-slice reuse condition "只能引用覆盖同一测试集合的记录" decidable — what makes two records cover the same test set (label equality, node-id set equality, selection text)? [Ambiguity/Coverage, Req §Edge Cases/§FR-002] — 缺口：「同一测试集合」无判据；标签语法与同集判定由设计 T-001/C-01 引入，需求未决（detector A9 变体）。

## Non-Functional & Dependencies

- [x] CHK029 Is the runtime stack fully owned with pins and joint acceptance (RS-001…RS-004), with zero new dependencies? [Dependencies, Req §Runtime Stack] — 成立：4 行 RS 均具 owner / pin / contract / joint acceptance；CPython ≥3.8 + pytest + bash 全为本仓既有消费。
- [x] CHK030 Is the boundary with the trigger evidence explicit — Feature 114 cited as rationale rather than consumed as a dependency, its status untouched? [Dependencies, Req §Overview/§Clarifications] — 成立：Overview 锚表与 clarify 裁决明写 114 保持 `Ready for Review`，REC-114-02 是建议而非切片。
- [x] CHK031 Is the no-new-machinery constraint stated (no store, scanner, scheduler, engine action or automatic re-run)? [Non-Functional, Req §A-05/§Out of Scope] — 成立：A-05 与 Out of Scope 同时覆盖，且 FR-008 再次封闭引擎语义。
- [x] CHK032 Is SC-005 written as a per-file containment claim (each changed file byte-identical in both trees) rather than a bare exit code? [Measurability, Req §SC-005] — 成立：SC-005 的对象是「每个改动文件」，判定是两树逐字节一致。
- [ ] CHK033 Does SC-005's distribution scope cover every tree the design distributes — `skills/internal/` changed files are outside its stated "shared/ 与 templates/" scope? [Coverage, Req §SC-005/§FR-009] — 缺口：设计镜像六对含三个 skills 文件（C-24 / Mirror Obligations）；SC-005 的集合窄于改动集（detector B4）。

## Ambiguities & Traceability

- [x] CHK034 Is the identifier scheme consistent and complete — FR / SC / STR / A / RS each defined once, with no competing second scheme? [Traceability, Req §Shared Strings/§Assumptions] — 成立：`validate-requirements.py` 0 error / 0 warning（17 definition rows / 5 shared strings）；STR 消费表与定义一致。
- [x] CHK035 Do the clarifications record the adjudicated readings (failure names A-01, reconstruction A-06, claim surfaces FR-004, feature binding) rather than leaving them to be re-derived? [Traceability, Req §Clarifications] — 成立：2 个 Session 共 4 项自裁决，全部指向正文条目。

## Notes

- Check items off as completed: `[x]` = 需求正文判定成立；`[ ]` = 缺口/含糊/冲突仍开放，交由 `/speckit.analyze` 或需求修订处理。
- **统计**：35 条（CHK001…CHK035）；15 条成立 / 20 条开放；追溯率 35/35 = 100%；soft cap 40 未超；禁止起始模式（Verify/Test/Confirm/Check + 实现行为）0 条。
- **同作者检测**：本清单的缺口检测按 `shared/workflow/objective-analysis-gate.md` 委派三路新上下文只读检测器（A 需求内部 / B 设计交叉 / C 任务交叉）；原始 36 条发现 → 采纳 31（合并为 20 条开放项并支撑 15 条成立项）、弃用 5、降级 0；明细与理由见 `../test-evidence/checklist-stage-2026-11-30.md`。
- **开放项去向**：CHK002–CHK011、CHK016–CHK022、CHK025、CHK028、CHK033 交 `/speckit.analyze` 裁决是否需要需求修订；本阶段只建清单，不改需求或设计。