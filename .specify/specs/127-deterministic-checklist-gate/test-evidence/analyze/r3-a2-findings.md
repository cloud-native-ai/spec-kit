# analyze-r3-a2 — Round 3 全文重读发现（127-deterministic-checklist-gate）

- line: `127-deterministic-checklist-gate`
- run: `r20261216T075306Z-127a`
- package: `analyze-r3-a2`
- read domain: `.specify/specs/127-deterministic-checklist-gate/{plan.md,data-model.md,quickstart.md,feature-ref.md,research.md}`（完整重读，不继承前两轮结论）
- concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- severity totals: C=0 / H=0 / M=4 / L=5（共 9 条）

## Findings

### r3-a2-F001
- id: `r3-a2-F001`
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/research.md:4-5`（并见 `plan.md:100`、`plan.md:169`、`plan.md:719`）
- statement: research.md 头部与 plan 三处声称 Phase 0 读数为 `M-01…M-20`（20 条），但 research.md 实际只承载 19 条 M 记录（M-01…M-18 与 M-20），唯一标识序列缺少 M-19，域内不存在 M-19 的定义或读数锚。
- evidence:
  - `grep -oE "M-[0-9]{2}" research.md | sort -u | wc -l` → 19（M-01…M-18、M-20）。
  - 标题序列从 `M-18`（research.md:153）直接跳到 `M-20`（research.md:158）；`grep -n "M-19"` 在五份域内文件零命中。
  - 声明处：research.md:5、plan.md:100（Constitution Check 行 VIII 证据）、plan.md:169、plan.md:719。
- propagation_surface: `none`

### r3-a2-F002
- id: `r3-a2-F002`
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:680`（并见 `plan.md:679`）
- statement: Execution Premises 的 Evidence 列有两处无法回溯到所引 M 记录：EP-003 引用 `M-01/M-08` 作为 `pre-analyze-check.py --stage` 花名册的测量来源，但 M-01 记录校验器家族形态、M-08 记录 run-determination/probe-utils 生成源，二者均未测量 `pre-analyze-check.py --stage` 的 `STAGES` / `_DECLARED_STAGES` / `driver-gate-roster.yaml`，research.md 亦无该读数；EP-002 将 `READER_MARKERS` L44–46、`READER_WINDOW = 40` L48 归在 `M-04` 名下，而 M-04 未记录这两个行号（仅有模板 44 行 / 1857 字节与 reader fail 读数）。
- evidence:
  - plan.md:680（EP-003 Evidence 列）、plan.md:679（EP-002 Evidence 列）。
  - research.md:11-22（M-01/M-02/M-03 均无 pre-analyze-check 花名册读数）、research.md:66-70（M-08）、research.md:26-29（M-04 无 L44–46 / L48 行号）。
  - `grep -n "STAGES\|_DECLARED_STAGES\|driver-gate-roster" research.md` 零命中；research.md 唯一 `pre-analyze` 命中是 M-20 的 `declared_dependency_files`（research.md:158）。
- propagation_surface: `计划 → 实现 / 审查（Execution Premises 证据核对）`

### r3-a2-F003
- id: `r3-a2-F003`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:108`
- statement: Constitution Check 行 XVI 的 Pass 证据写“陈旧尺寸注释（C-D2）”，但 research.md 的 C-D2 是「manifest 变更的全量扇出」；陈旧尺寸注释的记录在 M-16 / PA8 / F7，不存在名为 C-D2 的对应条目，引用错位。
- evidence:
  - plan.md:108（`陈旧尺寸注释（C-D2）`）。
  - research.md:168-171（C-D2 = manifest 变更的全量扇出）；research.md:133-135（M-16 陈旧尺寸注释）；plan.md:610-611（F7 刷新尺寸注释 re-pin）；plan.md:77（PA8）。
- propagation_surface: `none`

### r3-a2-F004
- id: `r3-a2-F004`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:66`
- statement: Scale/Scope 声称“测试面 3 个新模块 + 6 个受钉测试更新”，但 Source Code 列表、EAS pinned-test 行与 Fact Impact Sweep Reading 均给出 7 个受钉测试文件（7 个 modify 行），计数少 1。
- evidence:
  - plan.md:66（`6 个受钉测试更新`）。
  - plan.md:198-204（7 个 pinned-test 源文件）；plan.md:506-508（3 个 create 行）、plan.md:509-515（7 个 modify 行，共 10 个 pinned-test 成员）。
  - plan.md:545（`affected: 7 test files / 7 fact entries`）。
- propagation_surface: `none`

### r3-a2-F005
- id: `r3-a2-F005`
- severity: `MEDIUM`
- category: `coverage-gap`
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:555-561`
- statement: Fact Impact Sweep F2 标注为“新规则名 / 检查标签 / 闭合常量标识符”的扫描，但其 pattern 只覆盖 PA3 / E-7 声明的 11 个闭合常量中的 7 个，缺 `QUANTIFIERS`、`CONDITION_LEADERS`、`QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`；检查/告警标签也缺 `traceability`、`file-line`、`repo-unresolvable`。其“零命中”读数是相对不完整词表得出的，不能支持“既有钉值未命中全部新标识符”的结论。
- evidence:
  - plan.md:557（F2 pattern，13 个 token）、plan.md:559-561（command 与零命中读数）。
  - plan.md:72（PA3 列 11 个常量，含被漏的 4 个）；data-model.md:51-55（E-7 同 11 个常量）；data-model.md:25-29（E-3 四个结构检查标签 `chk-contiguous`/`traceability`/`forbidden-leading`/`file-line` 与两个告警标签 `soft-cap-overflow-undeclared`/`repo-unresolvable`）。
- propagation_surface: `计划 → 实现（Fact Impact Sweep / 受钉测试更新）`

### r3-a2-F006
- id: `r3-a2-F006`
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/quickstart.md:18`
- statement: Quickstart S-1 将 `--json` 载荷落点写成仓库根相对的 `test-evidence/checklist-validator-<stem>.json`（缺 `<spec-dir>/` 前缀），与 plan 的 `<spec-dir>/test-evidence/checklist-validator-<stem>.json` 以及 E-15 证据落点类（仅覆盖 spec 目录下 `test-evidence/`）不一致；按逐字执行会把证据写到允许集之外。
- evidence:
  - quickstart.md:18（落点写法）与 quickstart.md:4（声明“命令以仓库根（worktree）为相对基准”）。
  - plan.md:32（`<spec-dir>/test-evidence/checklist-validator-<stem>.json`）。
  - data-model.md:103-106（E-15 EvidenceSinkClass 前缀为 `.specify/specs/127-deterministic-checklist-gate/test-evidence/`）；data-model.md:123-125（I-12 允许集）。
- propagation_surface: `计划 → 实现（create-checklist 证据落点）`

### r3-a2-F007
- id: `r3-a2-F007`
- severity: `LOW`
- category: `ambiguity`
- artifact: `.specify/specs/127-deterministic-checklist-gate/data-model.md:131-132`
- statement: `--repo` 的非法输入语义在域内两处措辞不一致：E-12 退出码表写“`--repo` 非目录 → 退出 2”（覆盖存在但非目录的路径），V-03 与 PA4 / T-002 只写“`--repo` 显式非存在目录 → 退出 2”，未覆盖“路径存在但不是目录”的边界。
- evidence:
  - data-model.md:86-87（E-12：`--repo` 非目录 → 退出 2）。
  - data-model.md:131-132（V-03：显式非存在目录 → 退出 2）；plan.md:73（PA4）；plan.md:141（T-002 decision）。
- propagation_surface: `计划 → 实现（--repo 输入校验边界）`

### r3-a2-F008
- id: `r3-a2-F008`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/data-model.md:152-154`
- statement: 镜像/编译判据措辞漂移：V-15 与 feature-ref 核对列写“`compile-embeds --check` 零漂移 / 三条 `--check` 零漂移”（绝对措辞），而 I-11 与 quickstart S-3 规定判据是“相对编辑前基线无新增漂移”，且 quickstart 明写“不使用「全绿」作绝对判据”；同一判据出现绝对/相对两种表述。
- evidence:
  - data-model.md:152-154（V-15）、feature-ref.md:48、plan.md:535。
  - data-model.md:121-122（I-11：相对编辑前基线无新增漂移）；quickstart.md:63-64（S-3 判定口径）；plan.md:525（判据为无 NEW drift）。
- propagation_surface: `none`

### r3-a2-F009
- id: `r3-a2-F009`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:22-24`
- statement: Summary 的“闭合词汇与阈值”清单只列 9 个常量，遗漏 PA3 / E-7 / C-D4 声明的 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`，与 plan 自身 PA3（11 个）及 data-model E-7 不一致（同一“唯一定义点”表述下两份常量清单不等宽）。
- evidence:
  - plan.md:22-24（Summary 9 个常量）。
  - plan.md:72（PA3 列 11 个，含 `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`）；data-model.md:51-55（E-7 同 11 个）；research.md:59-62 与 research.md:175-176（C-D4 将二者定义为引擎模块级常量）。
- propagation_surface: `none`

## 已复算通过的一致性检查（非 findings）

- EAS 逐文件闭包：27 命令模板 + 60 技能源（含 3 个合并行）、108 per-tool 副本（27 stems × 4 目录，全部匹配）、60 技能镜像（与 60 源一一对应）；EAS 分类计数 `feature-delivery` 267 / `standard-spec-stage` 13 / `pinned-test` 10 / `lifecycle-target` 2（程序化解析 plan.md:224-518 重算）。
- feature-ref：FR 映射 28 行连续 FR-001…FR-028、SC 9 行连续 SC-001…SC-009、C-01…C-42 全覆盖，且每条条款归属的契约文件与 plan.md:230-234 / 716 的条款区间一致。
- data-model：E-1…E-15 / I-01…I-12 / V-01…V-15 计数与 plan.md:715 一致。
- Decision Tensions：`## Decision Tensions`（plan.md:124）位于 `## Constitution Check`（83）与 `## Project Structure`（161）之间；T-001…T-003 标识唯一递增，六字段（decision / antithesis / binding_constraints 双极 / discriminating_evidence / expected_sacrifice / revision_trigger）齐备非空。
- Mirror Obligations（plan.md:527-538）与 EAS 镜像面一致（5 非编译源镜像 + 60 技能镜像 = 65）；research.md M-12 与 quickstart.md S-3 六对文件数一致（23 / 540 / 163 / 20 / 140 / 140）。
- Fact Impact Sweep 的 affected 7 个测试文件全部在 EAS 的 pinned-test 行中（plan.md:509-515）。

## Cross-domain notes（域外，非判定依据）

- `cross-domain`: requirements.md 中 SC-001 / SC-002 / SC-004 的 measurement-source 声明未在本域核对（T-001 / T-002 / T-003 的 expected_sacrifice 分别指向 SC-002 / SC-001 / SC-004，域内记录形状完整）。
- `cross-domain`: plan.md:5「clarify 11 条 Clarifications 行已回写」与 plan.md:95「clarify 5 裁决」的对应关系需 requirements.md 核对。
- `cross-domain`: spec 目录存在 `journal.md`（本域 5 文件未提及），不在 EAS 逐文件成员与 EvidenceSinkClass 路径族内；其相对 feature base `3152eaa…` 的变更状态需域外 git 复算。
- `cross-domain`: contracts/ 条款语义、requirements.md 正文、tests/ 实际命中与依赖特性 verification 文件均为域外，本包未以其作判定依据。
