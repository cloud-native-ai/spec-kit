# Contract: Routing, Repair Requirements and Re-examination Deliverables（routing-and-deliverables）

**Feature**: `139-efficiency-retrospective` → Feature 139 Efficiency Retrospective（效率回顾）
**范围**：B 段判决与分流记录、C 段处置交付物与交付索引、A→B→C 三段结构与门序。
**取值域 owner**：`disposition`、`feasibility` 与分流谓词/判据的唯一 owner 是 `.specify/specs/139-efficiency-retrospective/requirements.md` § 分类取值与谓词 / § 判定细则（§ 流程再审视可行性结论）；本契约按路径引用，不复述其枚举表。布局、schema 与标签集由 `data-model.md`（E-08…E-12）与 plan 固定。

## 条款

- **C-15** (mechanical routing predicate and prerequisites): 分流 MUST 由 `requirements.md` § 分类取值与谓词 的封闭谓词机械推导（`failure(m)`、`F`、`F_rep`、`F_non` 与三分支互斥穷尽的定义以该节为唯一 owner，本契约与数据模型不复述其公式）；分流 MUST 只在全部机制记录的 `verdict` 与 `repairability` 完整且合法后作出；`not_evaluated` MUST NOT 计入失效集 `F`，但 MUST 进入 `F_not_evaluated` 与缺口清单 (FR-011; SC-005)

- **C-16** (routing record shape and recomputability): B 段分流记录 MUST 落于 `.specify/specs/139-efficiency-retrospective/verdict/routing.json`，含 `schema`（`efficiency-retrospective.routing/v1`）、`as_of`、`disposition`、升序键数组 `F`/`F_rep`/`F_non`/`F_not_evaluated`、`gap_count`、`rules`（含 `predicate_owner` 指针）、`input{record_count, keys_sha256, in_scope_specs}`、`branch_order` 与 `branches{repair, re-examine}`；`input.keys_sha256` MUST 等于 `sha256("\n".join(sorted(keys)))`（无末尾换行）覆盖全部机制记录键；以同一记录全集按 C-15 复算得到的分支、集合、计数 MUST 与记录逐项相等（不一致数 MUST 为 0）；记录不完整时 MUST NOT 存在被接受的 routing 记录 (FR-011, FR-017; SC-005)

- **C-17** (branch status, not-triggered placeholder and branch order): `routing.json` 的 `branches` MUST 逐支给出 `{status, reason}`，`status ∈ {triggered, not-triggered}` 且与 `disposition` 一致（分支触发条件 owner：`requirements.md` § 分类取值与谓词；见 E-08/I-12）；`not-triggered` 支 MUST 有非空 `reason`；未触发分支 MUST 在磁盘上以固定路径的显式占位存在——repair 未触发时 `disposition/repair-requirements/index.md` 为 `status: not-triggered` + 非空 `reason:` 且目录内无条目文件，re-examine 未触发时 `disposition/reexamination-report-2026-12-24.md` 为 `**status**: not-triggered` + 非空 `**reason**:` 且不含报告节——MUST NOT 以缺省缺失代替；两支同时触发（`branch_order` 含两支）时 MUST 先 `repair` 后 `re-examine`（先交付维修需求集再交付再审视报告） (FR-011, FR-013, FR-014; SC-005, SC-006, SC-007)

- **C-18** (verdict summary content and dated record): B 段 MUST 含单份 dated 摘要 `verdict/verdict-summary.md`，汇总判定分布、失配汇总、可维修性汇总、分流结果与证据缺口披露（引用 `retrospective/evidence-gaps.json` 与 `gap_count`）；摘要 MUST 只消费 A 段记录（MUST NOT 引入记录之外的判定），MUST 携带 C 段经 B 段转引所需的 A 段机制记录指针、汇总读数与证据缺口摘要；摘要中的每个汇总数字 MUST 可由 A 段记录复算 (FR-015, FR-017; SC-008)

- **C-19** (repair requirement set 1:1 per-entry with index): 当 `routing.json` 的 `branches.repair.status == "triggered"` 时（触发判定见 C-17 与 `requirements.md` § 分类取值与谓词），维修需求集 MUST 与 `F_rep` 一一对应：每个 `F_rep` 键 MUST 恰有一条 `disposition/repair-requirements/<spec-dir-name>__<mechanism-id>.md`（文件名按稳定键派生），条目数与 `F_rep` 机制数相等，缺失 0、多余 0、无关重构 0；`disposition/repair-requirements/index.md` MUST 存在且 `status: triggered`，列出每个 `F_rep` 键到其派生文件名的映射；未触发时见 C-17 占位形态 (FR-013, FR-017; SC-006)

- **C-20** (repair requirement fields and handoff boundary): 每条维修需求 MUST 含以下固定标签行且值非空：`source_spec`（来源 spec）、`claim_pointer`（声称指针）、`failure_evidence`（失效判定 verdict、失配类型 mismatch_kind 与反证指针）、`target_behavior`（目标行为）、`acceptance_criteria`（可判定验收判据）、`affected_surfaces`（受影响 spec/文件/开关范围）、`handoff`（下游执行入口路径或登记点，供后续实现或下游特性维修消费）；本回顾 MUST NOT 直接实现修复（仅移交需求，不改被回顾 spec 或框架实现） (FR-013; SC-006)

- **C-21** (re-examination report single dated document and feasibility): 当 `routing.json` 的 `branches.re-examine.status == "triggered"` 时（触发判定见 C-17 与 `requirements.md` § 分类取值与谓词），流程再审视报告 MUST 为单份 dated 文档 `disposition/reexamination-report-2026-12-24.md`，含 `**status**: triggered`、`**feasibility**: <取 requirements.md § 流程再审视可行性结论 闭域值之一，字面枚举以该节为唯一 owner>` 及固定五节（按序各一次）：`## (a) 实测成本分布与证据`、`## (b) 合理性评估`、`## (c) 可行性判断`、`## (d) 必要改造路线`、`## 断言—证据映射`；可行性结论 MUST 遵循该节判据；(d) 的每个改造候选项 MUST 含预期收益、风险/权衡、证据状态与验证方式；`feasibility` 为带条件可行值时 MUST 以非空 `**conditions**:` 列出条件项；未触发时见 C-17 占位形态 (FR-014; SC-007)

- **C-22** (assertion-evidence mapping and zero unsupported assertions): `## 断言—证据映射` 下的映射表 MUST 逐条列出断言及其证据：表列 `| assertion | evidence | status |`，每行 `assertion` 非空、`evidence` 非空（实测证据指针、可复算命令或字面 `not_evaluated`）、`status ∈ {supported, not_evaluated}`；`evidence` 为空、`-` 或占位的行数 MUST 为 0（无支撑断言数 0）；`feasibility == not_evaluated` 时 MUST 列出缺口指针；报告只消费 B 段记录（B 段携带的 A 段机制记录指针、汇总与缺口摘要属于 B 段输入），MUST NOT 绕过 B 段直接消费 A 段原始记录，MUST NOT 引入无记录支持的断言 (FR-014, FR-017; SC-007)

- **C-23** (three-segment layout and A→B→C gate order): 交付结构 MUST 固定为三段并落于 `.specify/specs/139-efficiency-retrospective/` 下：A `retrospective/`（范围决策表 + 逐机制记录 + 缺口清单 + 线索复核 + 并发记录）、B `verdict/`（`verdict-summary.md` + `routing.json`）、C `disposition/`（维修需求集与/或再审视报告 + `delivery-index.md`）；门序 MUST 为 A → B → C：C 只能消费 B，B 只能消费 A；B 段记录 MUST 携带 C 段所需的 A 段机制记录指针、汇总读数与缺口摘要以供转引，C 段 MUST NOT 绕过 B 段直接消费 A 段原始记录；MUST NOT 存在绕过机制记录的判决或绕过判决的处置；C 的维修键集合 MUST 等于 B 的 `F_rep`，B 的输入键集合与摘要 MUST 等于 A 的记录全集；证据缺口 MUST 显式随流传递 (FR-015, FR-017; SC-008)

- **C-24** (delivery index content and resolvability): C 段 MUST 含 `disposition/delivery-index.md`，其固定表 `| segment | artifacts | verification evidence |` MUST 恰含 `A`、`B`、`C` 三行且各单元格非空；单元格中反引号包裹的仓内路径 MUST 可解析（文件/目录存在，或属 not-triggered 占位说明）；索引 MUST 与 `routing.json` 的分支状态一致，并显式携带 `evidence-gaps.json` 引用与 `gap_count` (FR-015, FR-017; SC-008)

- **C-25** (closure blocking semantics and persisted evidence): 交付物 MUST 经可判定闭合检查后方可宣告完成；任一闭合检查失败 MUST 阻断交付（MUST NOT 以「看起来差不多」或单步转绿宣称完成）；检查结果 MUST 以证据文件留痕（如 `test-evidence/closure-check.json` 或 `--json-out` 产物）；失败 finding MUST 命名规则/路径/细节；判决未完成或机制记录不完整时 MUST 阻断处置交付物 (FR-017; SC-008)

- **C-26** (non-goals and lifecycle boundary): 本特性 MUST NOT 新增运行时平台、调度器、第二套分类数据文件、数据库、评分系统或自动传输面；MUST NOT 评价 LLM/模型自身性能或用户项目代码；MUST NOT 复制他处 owner 的规则/阈值/枚举（按路径引用）；MUST NOT 顺手修复机制或改写被回顾 spec；既有 Feature 的状态/行/详情 MUST NOT 被改动（含 093 保持 Blocked、136/137/138 保持 Ready for Review）；本 plan 阶段止于 `Planned`（MUST NOT 落 `Implemented`） (FR-022; SC-008, SC-010)

## 可追溯性

| 条款 | FR | SC |
|------|----|----|
| C-15 | FR-011 | SC-005 |
| C-16 | FR-011, FR-017 | SC-005 |
| C-17 | FR-011, FR-013, FR-014 | SC-005, SC-006, SC-007 |
| C-18 | FR-015, FR-017 | SC-008 |
| C-19 | FR-013, FR-017 | SC-006 |
| C-20 | FR-013 | SC-006 |
| C-21 | FR-014 | SC-007 |
| C-22 | FR-014, FR-017 | SC-007 |
| C-23 | FR-015, FR-017 | SC-008 |
| C-24 | FR-015, FR-017 | SC-008 |
| C-25 | FR-017 | SC-008 |
| C-26 | FR-022 | SC-008, SC-010 |
