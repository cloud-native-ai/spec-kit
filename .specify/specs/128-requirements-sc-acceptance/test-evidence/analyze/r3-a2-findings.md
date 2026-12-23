# Analyze a2 findings — 128-requirements-sc-acceptance (round 3, full re-run)

- line: `128-requirements-sc-acceptance` / run: `r20261216T075252Z-128a` / package: `analyze-r3-a2`
- date: 2026-12-16
- read domain: `plan.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `research.md`, `test-evidence/analyze/r2-a2-findings.md`（仅作 Round-2 residue 对照）
- round mode: full re-run（repair-r2 触碰 3/3 域 > 半数 → 强制全量重跑）；全量严重级 C/H/M/L 重审
- repair-r2 in-domain scope: commit `e35d7e71f` 仅改 `plan.md:35`（Technical Context · Testing）与 `plan.md:414`（EP-006 Evidence）；已重点复核（见 Consistency notes）
- 异常行: 未发现异常（只读分析，无就地修复）

## Findings summary

| Severity | Count |
|----------|-------|
| CRITICAL (C) | 0 |
| HIGH (H) | 0 |
| MEDIUM (M) | 3 |
| LOW (L) | 4 |

## Round-2 residue disposition

口径：`fixed` = repair-r2 已修复且不复现；`deferred` = 未修复、当前树仍复现（作为 carried finding 复列）；`rejected` = 不成立。

| Round-2 id | severity | disposition | reason / reproduction |
|------------|----------|-------------|------------------------|
| `r2-a2-F001` | MEDIUM | deferred | repair-r2 未改 quickstart；`quickstart.md:84-88` 仍只有四条 `--write --only`（无 scripts），`grep -n -- '--only scripts'` 五域文件仍 0 命中 → carried as `r3-a2-F001` |
| `r2-a2-F002` | MEDIUM | deferred | `plan.md:269` Verify 仍为「同上」继承 `plan.md:268` 的 `--only skills/external`；plan/quickstart 仍无 `--only scripts` → carried as `r3-a2-F002` |
| `r2-a2-F003` | LOW | deferred | `quickstart.md:107` Teardown 原文未改，Scenario 4 step 1 仍含 `sync-mirrors.py --write` 原地写镜像 → carried as `r3-a2-F003` |
| `r2-a2-F004` | LOW | deferred | `quickstart.md:94` 命令仍只列 4 个新契约模块，缺 4 个 pinned-test 受影响模块 → carried as `r3-a2-F004` |
| `r2-a2-F005` | LOW | deferred | `plan.md:39` 与 `data-model.md:132`（I-9）仍写既有 `.specify/specs/`「MUST NOT 改写 / never rewritten」而未加「本特性目录之外」限定 → carried as `r3-a2-F005` |
| `r2-a2-F006` | MEDIUM | deferred | `plan.md:481` SC-009 行仍为无条件「既有 owner 正文零改写断言」，与 `feature-ref.md:44` 的 C-205 行改写例外不一致 → carried as `r3-a2-F006` |
| `r2-a2-F007` | LOW | deferred | `plan.md:17` 仍只列「未覆盖 SC、未定义 SC 引用、空场景/空证据单元」；`grep -n 'locator\|invalid scenario' plan.md` → 0 命中，缺 failure class (5) → carried as `r3-a2-F007` |

Residue counts: fixed = 0 / deferred = 7 / rejected = 0

## Findings

### r3-a2-F001

- **id**: `r3-a2-F001`
- **severity**: MEDIUM
- **category**: inconsistency (F)
- **carried_from**: `r2-a2-F001` (`a2-F001`)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/quickstart.md:81-89`（Scenario 4 step 1；cross-ref `plan.md:203-204`, `plan.md:269`, `data-model.md:130`）
- **statement**: Scenario 4 的镜像重生成命令序列缺 `--write --only scripts`，而本特性修改 `scripts/python/validate-requirements.py`，其镜像对 `scripts → .specify/scripts`（strict）是 Expected Artifact Set 成员并受逐字节一致义务约束；按该步骤执行后紧接着的全量 `sync-mirrors.py --check` 会在 scripts 对看到未刷新镜像，step 1 的镜像复现路径不自洽。
- **evidence**:
  - `quickstart.md:84-88` 仅四条写命令（`--write --only templates` / `shared` / `skills/internal` / `skills/external`）后接一条 `sync-mirrors.py --check`；无 `scripts`。
  - 可复算：`grep -n -- '--only scripts' plan.md quickstart.md data-model.md feature-ref.md research.md` → 0 命中。
  - `plan.md:203-204` EAS 同时登记源与镜像 `.specify/scripts/python/validate-requirements.py`（feature-delivery, modify）；`plan.md:269` Mirror Obligations 登记 pair `scripts → .specify/scripts`（strict）；`data-model.md:130` I-7 要求镜像经 `sync-mirrors.py` 逐字节一致。
- **propagation_surface**: plan → implementation / verification（SC-005 镜像零漂移证据路径；按 quickstart 复跑会漏 scripts 对镜像刷新）

### r3-a2-F002

- **id**: `r3-a2-F002`
- **severity**: MEDIUM
- **category**: inconsistency (F)
- **carried_from**: `r2-a2-F002` (`a2-F002`)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/plan.md:269`（Mirror Obligations 表 scripts 行 Verify 列；对照 `plan.md:268`）
- **statement**: scripts 行 Verify 单元格写「同上」，按行位置继承上一行 skills/external 的验证命令（`--write --only skills/external` 后 `--check --only skills/external`），对 `scripts → .specify/scripts` 对不成立；plan.md 与 quickstart.md 全文均未给出 scripts 对的 `--write --only scripts` / `--check --only scripts` 命令，跨对「同上」引用失效。
- **evidence**:
  - `plan.md:268` Verify：`--write --only skills/external` 后 `--check --only skills/external` 无新增漂移；`cmp` 一致。
  - `plan.md:269` Verify：「同上；strict 不允许镜像侧多余文件」（该行 Source/Mirror 为 `scripts/python/validate-requirements.py` / `.specify/scripts/python/validate-requirements.py`，pair `scripts → .specify/scripts`，strict）。
  - 可复算：`grep -n -- '--only scripts'` 在 `plan.md` / `quickstart.md` 0 命中；与 `r3-a2-F001` 同根。
- **propagation_surface**: plan → tasks / implementation（镜像验证步骤与 strict 对漂移判定的执行依据）

### r3-a2-F003

- **id**: `r3-a2-F003`
- **severity**: LOW
- **category**: inconsistency (F)
- **carried_from**: `r2-a2-F003` (`a2-F003`)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/quickstart.md:107`（Teardown；对照 `quickstart.md:84-88`）
- **statement**: Teardown 断言 "Scenarios 0–5 are read-only or operate on temporary fixture copies"，但 Scenario 4 step 1 的 `sync-mirrors.py --write` 系列命令原地改写仓库内框架镜像制品（既非只读，也非临时 fixture 副本）；同句后半「no command creates state outside the declared expected artifact set or the evidence directory」成立，前半分类表述与 Scenario 4 实际行为不符。
- **evidence**:
  - `quickstart.md:107` 原文："Scenarios 0–5 are read-only or operate on temporary fixture copies; no command creates state outside the declared expected artifact set or the evidence directory."
  - `quickstart.md:84-88` 含四条 `sync-mirrors.py --write --only ...` 命令。
  - `plan.md:186-206` EAS 将对应镜像列为仓库内 feature-delivery 成员（非临时副本）。
- **propagation_surface**: none（叙述性 teardown 描述；按 surface=none 上限 ≤ MEDIUM）

### r3-a2-F004

- **id**: `r3-a2-F004`
- **severity**: LOW
- **category**: coverage-gap (E) / underspecification (C)
- **carried_from**: `r2-a2-F004` (`a2-F004`)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/quickstart.md:91-95`（Scenario 4 step 2；对照 `plan.md:244-247`, `plan.md:403`, `plan.md:35`）
- **statement**: Scenario 4 step 2 自称运行 "the affected contract suites"，但给出的命令只列 4 个新契约模块，遗漏 plan.md 登记为 pinned-test modify 的 4 个重钉测试模块（`test_expected_artifact_set_contract.py`、`test_requirements_checker.py`、`test_checker_form.py`、`test_expression_gate_wiring.py`）；照该命令复跑无法覆盖受钉测试重钉与受影响套件，SC-001 / SC-005 的「受影响套件」复验路径不完整。
- **evidence**:
  - `quickstart.md:94` 命令仅含 `test_requirements_sections_contract.py`、`test_sc_acceptance_gate_contract.py`、`test_tech_agnostic_exception_contract.py`、`test_requirements_sc_scope_contract.py` 四个新模块。
  - `plan.md:244-247` pinned-test 4 行即上述 4 个受影响既有模块；`plan.md:403` Affected entries 同列这 4 个文件；`plan.md:35` Testing：「implement 阶段以红先/绿后跑 4 个新契约模块与受影响套件」。
- **propagation_surface**: quickstart → verification evidence（SC-001 / SC-005 的受钉测试复验路径）

### r3-a2-F005

- **id**: `r3-a2-F005`
- **severity**: LOW
- **category**: ambiguity (B)
- **carried_from**: `r2-a2-F005` (`a2-F005`)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/plan.md:39`（Constraints）与 `.specify/specs/128-requirements-sc-acceptance/data-model.md:132`（I-9）；对照 `plan.md:173`, `plan.md:185`
- **statement**: Constraints 与 I-9 写「既有 `.specify/specs/` 目录 … MUST NOT 改写 / existing `.specify/specs/` directories are never rewritten」，未限定为「本特性目录之外的既有 spec 目录」，字面上与本特性 EAS 将 `.specify/specs/128-requirements-sc-acceptance/requirements.md`（modify）与 `checklists/requirements.md`（modify）列为变更集成员相冲突；意图可由 EAS 消歧，但约束文本本身欠限定。
- **evidence**:
  - `plan.md:39`："既有 `.specify/specs/` 目录与仓内既有脏文件 MUST NOT 改写"。
  - `data-model.md:132` I-9："existing `.specify/specs/` directories are never rewritten"。
  - `plan.md:173` EAS：`.specify/specs/128-requirements-sc-acceptance/requirements.md`，standard-spec-stage，**modify**；`plan.md:185` EAS：`checklists/requirements.md`，**modify**。
- **propagation_surface**: plan → tasks / implementation（SC-007 变更集归类与范围闭合判定）

### r3-a2-F006

- **id**: `r3-a2-F006`
- **severity**: MEDIUM
- **category**: inconsistency (F)
- **carried_from**: `r2-a2-F006`
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/plan.md:481`（`## Success Criteria Acceptance Coverage` SC-009 行 Verification path / evidence 列）；对照 `.specify/specs/128-requirements-sc-acceptance/feature-ref.md:44`
- **statement**: repair-r1 把 C-205 指定的消费面行改写例外同步进 `feature-ref.md:44` 的 SC-009 证据摘要，但 plan.md 自身的 SC 覆盖表 SC-009 行仍写无条件的「既有 owner 正文零改写断言」；同一 SC-009 证据在两个域内摘要间冲突（一个有例外、一个无例外），plan 的验收证据单元格与 feature-ref 更新后的事实不一致。
- **evidence**:
  - `plan.md:481`：`SC-009 | 指针-非复制与 owner 边界（US4 场景 2、US6 场景 3） | 定义点检索 + 指针解析 + 既有 owner 正文零改写断言`。
  - `feature-ref.md:44`：`definition-point counts (=1) + pointer resolution + existing owner body untouched assertions (except designated added sections/pointers and the C-205 consumer-surface line rewrites)`。
  - 修复提交 `bb8678642` 修改了 `feature-ref.md` 的 SC-009 行，未同步 `plan.md`（`git log --stat bb8678642` 的路径清单中无 `plan.md`）；repair-r2（`e35d7e71f`）亦未改 `plan.md:481`。
  - 可复算：`grep -n '零改写\|untouched'` 于域内两文件命中上述两行。
- **propagation_surface**: plan → implementation / verification（SC-009 验收证据路径；按 plan 行实现会漏掉被允许的 C-205 消费面行改写）

### r3-a2-F007

- **id**: `r3-a2-F007`
- **severity**: LOW
- **category**: inconsistency (F)
- **carried_from**: `r2-a2-F007`
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/plan.md:17`（Summary 交付面 3 的 blocking 失败单元枚举）；对照 `data-model.md:59,69`, `research.md:27`, `quickstart.md:75`, `feature-ref.md:38`
- **statement**: repair-r1 在 data-model / research / quickstart / feature-ref 同步了新增的「非空 scenario 单元格无有效验收场景定位器（invalid scenario locator）」失败类（E-6 item (5)），但 plan.md Summary 的 blocking 失败单元枚举仍只有「未覆盖 SC、未定义 SC 引用、空场景/空证据单元」四项且未提行有效性判定；plan.md 全文无 invalid-locator 表述，Summary 对门禁行为的描述不完整。
- **evidence**:
  - `plan.md:17`："未覆盖 SC、未定义 SC 引用、空场景/空证据单元均 blocking 并点名 SC ID"；`grep -n 'locator\|invalid scenario' plan.md` → 0 命中。
  - `data-model.md:69` E-6 failure classes 第 (5) 项："non-empty scenario cell not pointing to a valid acceptance scenario (invalid scenario locator)"；`data-model.md:59` E-5、`research.md:27` D-4 定义可判定定位器谓词；`quickstart.md:75` 与 `feature-ref.md:38` 已列该用例。
  - `data-model.md:62` 行有效性：同一 SC 任一行无效即失败（非空但无有效 locator 的单元格也判失败），Summary 未覆盖该情形。
- **propagation_surface**: plan → review / implementation（Summary 门禁行为描述；判定语义 owner 已同步，影响限于摘要表述）

## Consistency notes (no finding)

- **repair-r2 修复点复核**：commit `e35d7e71f` 在本域仅改两行；`plan.md:35`（Testing）与 `plan.md:414`（EP-006 Evidence）均把冻结基线参照物绑定为 `baseline-failed.txt`、owner 均指向 `.specify/skills/internal/implement-feature/SKILL.md` § Test runs、均锚定 requirements FR-019——两处逐字一致，且与 `plan.md:477`（SC-005 定向套件失败名差）、`feature-ref.md:40`（failure-name diff `comm -13` empty）无矛盾（后两者为摘要，不复述参照物）。`plan.md:39` / `data-model.md:97` 的「基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`」属 SC-007 变更集包含性参照物（E-9），与测试失败基线是不同对象且均带限定，不构成冲突。owner 路径存在性经目录元数据核对：`skills/internal/implement-feature/SKILL.md` 与 `.specify/skills/internal/implement-feature/SKILL.md` 均在（36071 字节同尺寸）；§ Test runs 标题解析属域外，未判定（见 cross-domain）。
- **Decision Tensions 机械校验**：`python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/128-requirements-sc-acceptance --json` → `status=ok`、6 个标签（dtr-anchor / dtr-section-missing / dtr-record-incomplete / dtr-tension-id / dtr-rejected-form / expected-sacrifice-unmapped）全 pass、`errors=0`、`warnings=0`、`records=4`、`high=0`、`scanned.lines=482`；`## Decision Tensions`（81）位于 `## Constitution Check`（42）与 `## Project Structure`（129）之间；T-001…T-004 唯一递增。
- **Constitution Check**：26 行 I–XXVI 连续、无缺失/重复，26/26 `Pass`；`Re-check after Phase 1` 存在（79）。
- **Expected Artifact Set**：逐行解析 77 行 = standard-spec-stage 13 / feature-delivery 58 / pinned-test 4 / lifecycle-target 2，与 `plan.md:40` 声明一致；无重复成员路径；Lifecycle target 行存在（251）；证据落点类另列（252）。
- **Fact Impact Sweep**：F1…F10（含 F5b/F7b/F9b）均含 pattern / scope / command / hits 四要素；行/文件算术核对：F9 43 行 / 9 文件，F9b 36 行 / 36 文件，F10 19 行 / 15 文件；Affected entries（403）与 EAS pinned-test 4 行（244-247）及 7 个既有 fixture 更新（237-243）一致。
- **章节树 / 文档结构**：plan.md 共 11 个 H2（Summary / Technical Context / Constitution Check / Decision Tensions / Project Structure / Fact Impact Sweep / Execution Premises / Inherited Blockers / Complexity Tracking / Phase 1 / Success Criteria Acceptance Coverage）；`## Success Criteria Acceptance Coverage`（469）为 `## Phase 1: Design Artifacts Summary`（455）之后的末位 H2；相邻性 `Constitution Check(42) → Decision Tensions(81) → Project Structure(129) → Fact Impact Sweep(272)` 完整；`contracts/` 目录实际 4 文件与 Documentation 树计数一致。
- **计数一致**：plan 40 行（4 契约 34 条款；10 实体 / 5 规则 / 9 不变量；6 场景 0–5 + teardown；77 成员；4 新测试模块 + 26 新 fixture + 7 既有 fixture 更新）；research M-1…M-12 / D-1…D-8 / R-1…R-3；data-model E-1…E-10 / V-1…V-5 / I-1…I-9。无 TODO/TKTK/??? 占位符。
- **覆盖计数**：`feature-ref.md` FR 22 行 / SC 10 行；FR 映射条款并集 = 34/34（C-101…C-109、C-201…C-206、C-301…C-309、C-401…C-410），无未映射条款；Counts 节（49-51）与各表一致。
- **plan 自身 `## Success Criteria Acceptance Coverage` 表**：10 行 SC-001…SC-010 无重复；10/10 的 Acceptance scenario 单元格均匹配 E-5 定位器正则 `US(\d+)\s*场景\s*\d+`（捕获 US1…US6），Verification path / evidence 列均非空。`US<n>` 是否解析到 requirements.md 既有 `### User Story <n>` 标题属域外，本包未判定（见 cross-domain）。
- **quickstart 结构**：Scenario 0–5 + Teardown 齐备；Scenario 0 读数与 plan/research 一致（32 definition rows = 22 FR + 10 SC、3 shared strings、366 行、6 标签输出 / 0 error / 0 warning、30 blocking / 0 violations、flow_class=execution/source=declaration、shared mirror 140 files）；Scenarios 1–5 各带 Premises 与 pinned test 指名。
- **证据文件存在性（目录元数据核对）**：plan/research/feature-ref 引用的 `test-evidence/plan-baseline.txt`、`plan-sweep-readings.txt`、`plan-gates.txt`、`plan.jsonl`、`plan-audit.md`、`verbatim-check.txt` 均存在；内容未作判定。
- **Closed-Set Claims**：E-9（baseline_referent / comparison_unit / allowed_delta / 补集逐字节一致 + 结构不变量 / undefined_aggregates 清零）、`plan.md:39`（变更集 ⊆ EAS ∪ 证据落点类 + feature base 提交 + C-409）与 feature-ref SC-007 / SC-010 均具备基线参照物、比较单元与可机械导出的允许差异集；无新增 void 声明。

## Cross-domain references（未作域外判定）

- `requirements.md`（含 FR-019 的冻结基线绑定正文、FR/SC 定义与 `### User Story <n>` 标题、SC 引用可解析性）；`contracts/*.md` 条款正文（C-101…C-410，含 repair-r2 修改的 `scope-and-containment.contract.md`）；`tasks.md`；`.specify/features/128-requirements-sc-acceptance.md` 与 `.specify/features.md`；`test-evidence/*` 读数正文；`tests/**` 行号与 pin 文本；`.specify/skills/internal/implement-feature/SKILL.md` § Test runs 标题及内容；`shared/` owner 页与 `templates/plan-template.md` 的 `PLAN_H2_SEQUENCE` 列表 —— 均属域外文件，本包未读取、未以其作判定依据。
