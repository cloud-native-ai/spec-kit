# analyze-r6-a3 findings — line 127-deterministic-checklist-gate

- line: `127-deterministic-checklist-gate`
- run: `r20261216T075306Z-127a` / package: `analyze-r6-a3`
- read domain: 5 contracts (`contracts/*.md`) + `tasks.md` + `.specify/constitution.md`（完整重读，不继承前轮结论）
- concurrency: `requested=24` / `effective=1` / `effective_reason=single-unit`
- 模式: 只读分析（唯一写面为本文件）；域外仅作 `cross-domain` 提及，未作判定依据

## 机械核对（通过项，供复算）

- 条款闭合：5 份契约共 42 条，`C-01…C-42` 唯一、连续、无缺号；每份头 `**FR 覆盖**` = 该文件条款级 FR 并集。
- 任务行：48 行 `T001…T048` 唯一、无缺行；`[green:]` 认领共 42 条，每条恰 1 次、文件匹配、同契约内条款序与任务序均单调递增（无 `green-cross-phase`）。
- 依赖：`[blockedBy]` 全部指向已存在任务号，无环，无指向更大任务号；仅 `T001–T005` 无前置；所有编辑/实现任务经 blockedBy 链回溯到 `T006`。
- 承载：28 个 FR（FR-001…FR-028）与 9 个 SC（SC-001…SC-009）均在 tasks 的 `承载` 句中至少出现一次；48/48 任务行均含 `承载`。
- EAS 算术自洽：13 (rows #1–#13) + 267 (rows #14–#37；17 单列 + 26+58+108+58 闭包 = 267) + 10 (rows #38–#47) + 2 (rows #48–#49) = 292；#50 注明非 EAS 成员。
- 轮次重点的 `C/H` 类：未发现新的宪法冲突或阻断级缺口；以下为 M/L 级残留/修复引入的不一致。

## Findings

### r6-a3-F001
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/tasks.md:8`; `:37`; `:85`; `:92`
- **statement**: `Fact Impact Sweep` 记账自相矛盾：头部两处称 affected 为「7 test files / 7 fact entries」，行 92 的受影响清单只列 5 个 F 编号（F5/F6/F7/F8/F10）且完全漏掉 F12 的处置，而 row #45 的注（行 85）把 F12 作为 affected 编号与 F10 并列。任何读法都无法得到 7 个 fact entries。
- **evidence**:
  - `grep -n 'Fact Impact Sweep' tasks.md` → 行 8/37：`affected 7 test files / 7 fact entries`。
  - 行 92：`F1–F4 / F9 / F11 / F13 全部 coincidental；F5 / F6 / F7 / F8 / F10 的 affected 条目已全部映射到 T005 + T038`（coincidental 7 个 + affected 5 个，共 12 个编号；F12 未出现）。
  - 行 85（row #45）：`F10/F12：...`；对 tasks.md 全文正则 `F\d{1,2}` 取并集 = {F1..F13}=13 个，其中表格侧出现的 affected 编号去重 = {F5,F6,F7,F8,F10,F12} = 6 个（F7 重复 2 行、F5 重复 2 行，行后注见行 81–87）。
  - 数字对账：行 92 的 7+5=12 ≠ 全文 13；affected 枚举 5 ≠ 表格注 6 ≠ 头部声明 7（`cross-domain`：权威 F 条目表在 plan.md `## Fact Impact Sweep`，域外，未作判定依据）。
- **propagation_surface**: `tasks.md` 的 Fact Impact Sweep 覆盖记账 → implement 侧 T005/T038/T042 的覆盖复核

### r6-a3-F002
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/tasks.md:54`（row #14）; `:90`（row #50）; `:194`; `:214`; `:247`; `:280`; `:281`; `:307`; `:308`
- **statement**: Plan-Derived Coverage 表的 `Owning task(s)` 列与任务正文不一致：
  (a) row #14（`scripts/python/validate-checklist.py`）漏列 T008 与 T017 —— 两任务正文均明确写该文件（报告组装、`--lint` 选择模式）；
  (b) row #50（evidence-sink class）漏列 T028、T039、T040（三者正文均写 `test-evidence/` 下文件），却列入 T046、T047（正文只写 `verification.md`，T046 仅核验 test-evidence 文件存在）。
- **evidence**:
  - row #14（行 54）Owning = `T007, T009, T010, T011, T012, T013, T014, T015, T018, T019, T020`；T008（行 194）`Implement report assembly in scripts/python/validate-checklist.py`，T017（行 214）`Implement the --lint <RULES> selection mode in scripts/python/validate-checklist.py`；两号不在 row #14 列表。
  - row #50（行 90）Owning = `T001, T002, T006, T016, T021, T022, T024, T027, T030, T032, T033, T036, T037, T041, T042, T043, T044, T045, T046, T047`。
  - 对 48 条任务行筛 `test-evidence/` 写入目标：T028（`test-evidence/checklist-validator-<checklist-stem>.json`，行 247）、T039（`test-evidence/init-distribution.txt`，行 280）、T040（`test-evidence/mirror-parity.txt`，行 281）缺失于 row #50 列表。
  - T046（行 307）/T047（行 308）写入对象为 `.specify/specs/127-deterministic-checklist-gate/verification.md`（EAS row #12），非 evidence-sink 目录。
- **propagation_surface**: `tasks.md` 的 EAS 覆盖记账 → implement/scope-closure 审计（T042）

### r6-a3-F003
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/tasks.md:65`（row #25）; `:72`（row #32）; `:73`–`:76`（rows #33–#36）; `:63`（row #23）; `:248`; `:250`
- **statement**: 扇出闭包行的 Owning task(s) 归属不一致：
  (a) rows #34–#36（`.github/prompts` / `.opencode/command` / `.qoder/commands` 的 27 副本）只列 T031，而 T029 正文明确 `regen-command-copies.py` 覆盖全部四个工具目录；只有同类的 row #33（`.claude/commands`）同时列了 `T029, T031`；
  (b) row #25（`skills/internal/sanitize-materials/SKILL.md`）只列 T034，但 row #32 把 sanitize-materials 归为 60 个编译技能面之一（「余 58 个…见 #23 / #25」），T031 的 compile-embeds 重编译全部 60 技能并渲染 `--feature <FEATURE>`；同类的 row #23（create-checklist）已注明「编译面…由 T031 重编译」。
- **evidence**:
  - 行 73–76：`| 33 | ... | T029, T031 |`，`| 34/35/36 | ... | T031 |`；T029（行 248）`regenerate all per-tool command copies ... across the four existing tool directories (.claude/commands, .github/prompts, .opencode/command, .qoder/commands)`。
  - 行 65 Owning=`T034`；行 72 `skills/**/SKILL.md（余 58 个编译技能面…；create-checklist / sanitize-materials 见 #23 / #25）`；行 63 row #23 注 `编译面 --feature <FEATURE> 由 T031 重编译`；T031（行 250）`recompiles 87 compiled units rendering --feature <FEATURE>`。
- **propagation_surface**: `tasks.md` 的 EAS 覆盖记账 → scope-closure 审计（T042）

### r6-a3-F004
- **severity**: LOW
- **category**: inconsistency（宪法引用偏差）
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/tasks.md:10`; `.specify/constitution.md:281`–`:289`; `:322`
- **statement**: Tests Mode 行把 `NON-NEGOTIABLE` 归到 Principle IV（「宪法 Principle IV…（…v1.23.0，NON-NEGOTIABLE：Write or update tests BEFORE implementing new behavior）」），但宪法中 `NON-NEGOTIABLE` 只标注在 Principle VII 的 Workflow Gates（行 322）；Principle IV 正文（行 281–289）只有 `MUST`，无 `NON-NEGOTIABLE` 字样。
- **evidence**: `grep -n 'NON-NEGOTIABLE' .specify/constitution.md` → 唯一命中 `322:- **Workflow Gates (NON-NEGOTIABLE)**:`；`sed -n '281,289p'` Principle IV 无该词；引文 `Write or update tests BEFORE implementing new behavior` 确在行 283（不含 `NON-NEGOTIABLE`）。
- **propagation_surface**: none（叙述性引用偏差，不改写任何实现/测试契约；IV 本身仍为 MUST）

### r6-a3-F005
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:12`（C-11）; `.specify/specs/127-deterministic-checklist-gate/tasks.md:197`（T011）; `:180`（T003）
- **statement**: C-11 的「以问句（如 `Are …`）起首的项判绿」既未给出可判定谓词（以何判定「问句」：句首助动词？句尾 `?`？C-17 的 `QUESTION_AUXILIARIES` 未被引用），又与同句「MUST NOT 命中闭合禁用起首词表…命中报 error finding」在同一对象上冲突：若问句项以禁用词起首（如 `Verify whether …?`），两条规则给出相反结论（判绿 vs error finding）。
- **evidence**: C-11（行 12）全文并置两句：`MUST NOT 命中闭合禁用起首词表 FORBIDDEN_LEADING = {Verify, Test, Confirm, Check}...；...以问句（如 Are …）起首的项判绿；命中报 error finding 并点名行号`；T011（行 197）重复 `question-form items (Are ...) pass without false positives`；T003（行 180）同断言。闭集助动词仅定义在 `contracts/lint-rules.contract.md:9`（C-17 `QUESTION_AUXILIARIES`），C-11 未引用。
- **propagation_surface**: 引擎 `forbidden-leading` 实现（T011）与 `tests/unit/test_validate_checklist.py` 红/绿 fixture（T003）

### r6-a3-F006
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:10`（C-09）; `:11`（C-10）; `.specify/specs/127-deterministic-checklist-gate/tasks.md:196`（T010）
- **statement**: `traceability` 的契约锚 `C-nnn`（C-09 认可为有效追溯元素）的解析语料未定义：C-10 只规定「`requirements.md` 可解析时，被引用的 FR/SC/§/US/Edge Case/契约锚 MUST 解析到需求定义或章节」，但契约条款定义在 `contracts/*.md`，并未指定 `C-nnn` 应在 requirements.md 内解析还是对 `contracts/*.md` 解析（若按字面只查 requirements.md，则一切 `C-nnn` 锚都会按悬空 error 报告）。
- **evidence**: C-09（行 10）列出 `契约条款锚 C-nnn`；C-10（行 11）将 `契约锚` 与 FR/SC/§/US/Edge Case 并列要求 `解析到需求定义或章节`（未给出解析文档/定位方式）；T010（行 196）同文 `every referenced FR/SC/§/US/Edge Case/contract anchor MUST resolve to a definition or section`。5 份契约条款本体位于 `.specify/specs/127-deterministic-checklist-gate/contracts/*.md`（域内）；`cross-domain`：requirements.md 是否另载 C-nnn 锚/章节不在本读域，未读取、未作判定依据。
- **propagation_surface**: 引擎 `traceability` 解析实现（T010）与 `tests/unit/test_validate_checklist.py` 悬空锚 fixture（T003）

### r6-a3-F007
- **severity**: LOW
- **category**: ambiguity（占位符/路径漂移）
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:14`（C-30）; `:12`（C-28）; `.specify/specs/127-deterministic-checklist-gate/tasks.md:20`（DoD-3）; `:247`（T028）
- **statement**: 同一阶段证据文件在 C-30 与 DoD-3 写作 `test-evidence/checklist-validator-<stem>.json`（缺 `<spec-dir>/` 前缀、占位名 `<stem>`），在 C-28 与 T028 写作 `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`；两套写法（前缀与占位符名）并存，若按仓库根相对读会落到 `<repo>/test-evidence/...`，与规范的 spec-dir 下落点不同。
- **evidence**: C-28（行 12）`<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`；C-30（行 14）`test-evidence/checklist-validator-<stem>.json`；T028（行 247）同 C-28；DoD-3（行 20）同 C-30。
- **propagation_surface**: `create-checklist` 技能与守卫测试的证据落点（T028/T005）

### r6-a3-F008
- **severity**: LOW
- **category**: inconsistency（条款范围引用）
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md:19`（C-07）; `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:15`（C-14）; `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:11`（C-27）; `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:14`（C-13）
- **statement**: 三处把四项结构检查的条款范围写作 `C-08…C-12`，遗漏同属 `file-line` 结构检查的 C-13（file-line-degraded）；且 `C-08…C-12` 为 5 条条款对应 4 个检查（C-09/C-10 同属 `traceability`），范围写法不能逐条映射其列举的四标签。字面读者会认为 C-13 不属于结构检查层（C-14 的「不豁免 C-08…C-12 结构检查」、C-27 的方法指引承载范围均如此）。
- **evidence**: C-07（engine-interface:19）`四项结构检查（C-08…C-12：chk-contiguous、traceability、forbidden-leading、file-line）`；C-14（check-rules:15）`不豁免 C-08…C-12 结构检查与 lint 的 error finding`；C-27（template:11）`MUST 承载四项结构检查（C-08…C-12）`；C-13（check-rules:14）标题即 `(file-line-degraded)` 且 `(FR-008)`，是 `file-line` 检查行为的组成部分（C-12 在 check-rules:13 只定义语法与 error）。
- **propagation_surface**: none（条款范围引用精度；不影响实现契约本体，C-13 仍被 T012 认领）

### r6-a3-F009
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/tasks.md:169`–`:182`（`[P]` 标记）; `:170`（T002）; `:231`（T023）; `:233`（T025）; `:339`; `:341`; `:375`; `:381`
- **statement**: `Parallel Opportunities` 声明 Phase 1 的 T001 与 T002 可并行、Phase 5 的 T023 与 T025 可并行（行 339/341），且行 375 称「标记 `[P]` 的行…可并行执行（Phase 1 证据文件、Phase 2 三个测试模块、Phase 5 模板与方法指引）」；但按行 381 的 `[P]` 判据（不同写目标、无未完成依赖），只有 T001/T003/T004/T005 带 `[P]`，T002、T023、T025 均无 `[P]`（Phase 5 无任何 `[P]` 行）。
- **evidence**: `grep -n '\[P\]' tasks.md` → 仅行 169(T001)、180(T003)、181(T004)、182(T005) 及 318/375/381 叙述；行 170 T002、231 T023、233 T025 行首格式无 `[P]`；行 339 `T001 与 T002 写不同证据文件，可并行`；行 341 `T023（模板）与 T025（方法指引）写不同文件，可并行推进（按 blockedBy 均为 T006）`；行 381 `[P] 任务 = 不同写目标、无未完成依赖`。
- **propagation_surface**: `tasks.md` 任务并行执行标记（执行编排）

### r6-a3-F010
- **severity**: LOW
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:11`–`:13`（C-19/C-20/C-21）; `:10`（C-18）; `:14`（C-22）; `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md:18`（C-06）
- **statement**: 三条 lint 规则中只有 C-18 明写 finding 严重级为 `error finding`；C-19（modal 缺失/变体/档位不一致）、C-20（悬空锚）、C-21（配对缺失/冲突）只写「报 finding」，未声明 `severity=error` 还是 `warning`。其 error 级只能经 C-22（红 fixture 退出码 1）+ C-06（退出码 1 = 至少一个 error finding）间接推得；按字面实现为 warning 会与 C-22 的退出 1 断言冲突。
- **evidence**: C-18（行 10）`报告 label=scope-predicate-drift 的 error finding`；C-19（行 11）`...报 finding；...报 finding；...时报 finding 并点名双方行号`；C-20（行 12）`悬空报 finding`；C-21（行 13）`单向缺失报 finding...报冲突 finding...所有 finding 以 label=... 发出`；C-22（行 14）`红 fixture 产生对应规则名 label 的 finding 且以退出码 1 收束`；C-06（engine:18）`1 = 至少一个 error finding`。
- **propagation_surface**: 引擎三条 lint 实现（T019/T020）与红/绿 fixture 断言（T003/T021）

## Cross-domain 标注

- plan.md / requirements.md / research.md / data-model.md / quickstart.md / feature-ref.md 及仓库源码与测试文件均在本包读域之外，未读取作判定依据；凡涉及（F 条目权威表、final-path SC 集合、STR-NNN 占位定义、EAS 逐文件成员名、镜像既有基线读数）均已在对应 finding 中标注 `cross-domain`。
- 域外引用未发现域内可证的自相矛盾；不据此产生 finding。

## 结论

- 严重级计数：C=0 / H=0 / M=4（F001, F002, F005, F006）/ L=6（F003, F004, F007, F008, F009, F010），共 10 条。
- 未发现新的 CRITICAL/HIGH（宪法冲突或阻断级）问题；机械闭合面（42 条款 / 48 任务 / green 一一对应 / 28 FR / 9 SC 承载 / DAG / EAS 算术）全部通过。
