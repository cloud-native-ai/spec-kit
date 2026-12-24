# Analyze r4-a3 Findings — Coverage / Dependency / Scope（repair-r3 复跑）

- **worker**: a3（R4 复跑，只读分析；叶子；不派发、不写状态脊、不修改规格制品）
- **分析时点**: 2026-12-23
- **worktree**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/137-file-spacetime-coordinate`
- **HEAD**: `adb5afccc`（repair-r3 之后）
- **读域**: `.specify/specs/137-file-spacetime-coordinate/` 下 `tasks.md`（实测 61 任务 T001–T061）、`contracts/`（3 文件 52 条款 C-01…C-52）、`requirements.md`（22 FR / 10 SC）、`feature-ref.md`（§4/§5 映射、§7 overlap 裁决）、`plan.md` EAS / Fact Impact Sweep / Reading、`test-evidence/coverage-baseline.txt`、`test-evidence/coverage-accounting.txt`、`test-evidence/fact-impact-sweep.txt`、`test-evidence/plan-derived-coverage.txt`、`test-evidence/overlap-plan.json`、`test-evidence/eas-snapshot-a7e29a69f.txt`；权威参照：宪法、`.specify/shared/guidelines/{one-source-of-truth,closed-set-claims,bilingual-expression,acceptance-hardening}.md`、brief `brief-requirements.md`；生命周期载体仅作相邻核对（`.specify/features/137-file-spacetime-coordinate.md`、`.specify/features.md`）。
- **协议边界**: 已批准 settled 设计决策（分层事实校验三层 A1/A2/B、last-`@` 切分、零转义字面路径、9 类结果闭集、结构化 `{filepath, hash}`、`file://<filepath>@<hash>`、双语半角术语）不再重提；只报告当前制品可复核的真实漂移/不一致。

## 扫描范围与复算摘要

| 检查项 | 读数 | 结果 |
|--------|------|------|
| 任务行与编号 | 61 行 T001–T061（无重复/缺号；brief 的「60 任务」与 T051 为 repair-r1 补入 T001 前的旧编号；当前消费者守卫验证任务为 T052） | 一致 |
| `[green:]` 条款认领 | 52/52 全覆盖、零重复、每条恰在所属契约文件 #C-NN；按契约行序单调（C-01…C-16 / C-17…C-37 / C-38…C-52） | 通过 |
| `[blockedBy:]` DAG | T001 为唯一根、其余 60 行均带合法标签；未知引用 0、环 0、前向引用 0；T061 传递闭包 60/60（missing=[]） | 通过 |
| Tests Mode ON 顺序 | T005–T010 改写 6 守卫 → T011 红跑（pre-implementation）→ T012 → T013 fact → T014 起实现编辑；仅 T001 使用 `--full` | 通过 |
| Plan-Derived Coverage | 33 行 = EAS 27（与 `plan.md` EAS 及 `eas-snapshot-a7e29a69f.txt` 27 成员逐项同序、`list_sha256`=a7e29a69f1e571a14f943d6ed210be3eb6c6a65479d0c18dc664c44702e66bc1 复算一致）+ affected-pinned-test 6 文件 | 表覆盖通过；附注见 r4-a3-F001 |
| Fact Impact Sweep 复算 | 精确执行 plan 记录的 F-1…F-12 命令：F-1 65 / F-2 81 / F-3 11 / F-4 18 / F-5 47 / F-6 38 / F-7 0 / F-8 5 / F-9 7 / F-10 146 / F-11 185 / F-12 56（grammar 31 / engine 25）；F-12 未被 F-1…F-11 命中 37（grammar 22 / engine 15），节点分布与 plan F-12 完全一致（grammar 9 节点含新增 `test_pin_audit_compatibility_unchanged` 1 行；engine 4 节点）；F-10/F-11 并集 engine 215 / grammar 109 / init 2 | 读数一致 |
| 3 声明消费者守卫 | `test_declaration_facts.py`（`POST_135_FACT_KEYS`）、`test_structure_review_declarations.py`（`contract.yaml` 末行/键集）、`test_skill_delegation_surfaces_contract.py`（122 行/末行）实测不读 `path-time-positioning` 的 `statement` 成员；相对 base `2e4bfa60a` 未修改 | 实测不修改裁决成立（由 T052 验证） |
| 契约↔FR/SC↔feature-ref 映射 | 52 条款连续（16+21+15）；每条款内联尾部标签 == 可追溯性表 == feature-ref §4/§5（22 FR / 10 SC 零差异）；每条款至少 1 FR 与 1 SC；FR/SC/STR/C 引用无越界 | 通过 |
| coverage 会计 | 重跑 `account-clause-coverage.py --spec-dir ...`：claimed clauses 52、FR 22/22、uncovered-beyond-baseline 0、status ok；`coverage-baseline.txt` 785 名字（787 行含 2 行 `#` 头） | 通过 |
| overlap | `overlap-plan.json`：decision=overlap、checked_specs=118、current_paths=4、overlaps=35（same-path 23 / nested-path 12；26 个既有 spec）；逐路径 2/4/8/21 与 §7.1 表及 nested 名单一致 | 读数一致；结论句见 r4-a3-F002 |
| 范围闭合/历史只读 | `git diff --name-only 2e4bfa60a -- .specify/specs/135-path-time-positioning .specify/specs/136-sdd-loop-efficiency .specify/features/135-path-time-positioning.md .specify/features/136-sdd-loop-efficiency.md` 空；`features.md` 135/136 `Ready for Review`、137 `Planned`、`Total Features: 130`；`**Input**` 195 字符 / 423 字节 / SHA-256 `08479d9b…0898` 复算一致；`contract.yaml` 122 行、末行登记原样；`sync-mirrors.py --check` rc 0、`regen-command-copies.py --check` rc 0 | 通过 |
| 任务可执行性 | GATE-1 列 24 个测试文件全部存在；任务引用的脚本（account-clause-coverage / closure-acceptance-check / gitignore-gate / sync-mirrors / regen-command-copies / script-interface-check / declaration_reader / pin-audit / doc-consistency-check / run-tests.sh）与 16 接线源路径均存在；任务行引用的测试节点名均存在或为任务显式声明的重命名（`..._14_rows`、`..._nine_categories`）；每行含路径与「承载」与 `[blockedBy]`（T001 除外） | 通过（小项见 r4-a3-F003/F006） |
| R3 五 HIGH 复核 | 两形态混淆清零（`坐标文本语法与结构化模型`=0；`三部分` 8 处均文本形态限定并与结构化两键同句/近邻）；parse/check 收结构化正例=0；`foo[0]` 仅存 selector 消息分类；F-12 37 行与 `test_pin_audit_compatibility_unchanged` 已入 sweep/plan/tasks/research；二分层旧措辞/`分层启动校验`=0，A1/A2/B 三层在 C-18/C-28/C-30/T-005/FR-013/SC-004/RS-002/RS-005/M-04/I-12/V-18/T033 一致且「无第二份硬编码值域副本」均限定层 B；T056→close-out T061 | 5/5 已闭合 |

---

## Findings

### r4-a3-F001

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/tasks.md:86`（`## Plan-Derived Coverage` 的 Allowed-delta note）；对照 `tasks.md:65`（映射表第 19 行）、`plan.md:202`（EAS 行）、`test-evidence/eas-snapshot-a7e29a69f.txt:29`、`requirements.md:344`（SC-009）
- **Evidence**:
  - `tasks.md:86`: "- **Allowed-delta note**: `.specify/glossary.md`（既有 tracked 项目级词汇表）不是 EAS 成员，不在上 33 行映射内；其原地词条更新由 T016 负责，并经 SC-009 的规格子树/生命周期/wrap-up 具名类别与 T055 scope-closure 枚举纳入范围闭合；EAS 快照 27 成员与 `list_sha256` 不变。"
  - 同一文件 `tasks.md:65`（Plan-Derived Coverage 第 19 行）: "| 19 | expected-artifact | ``.specify/glossary.md`` | update | T016 | existing proposed entry updated in place (no second entry) |"
  - `plan.md:202`（Expected Artifact Set 内）: "| `.specify/glossary.md` | feature-delivery | modify | 既有 proposed 词条原地更新为主术语与别名 |"
  - `eas-snapshot-a7e29a69f.txt:29` 列出 `.specify/glossary.md`；复算 27 成员顺序与 plan EAS 完全一致，`list_sha256` = `a7e29a69f1e571a14f943d6ed210be3eb6c6a65479d0c18dc664c44702e66bc1`（与声明一致）。
  - `requirements.md:344`（SC-009 允许差异集）把 glossary 明确列在「plan 声明既有文件原地更新类（owner、fact、engine、glossary、framework-map、6 守卫、实测含旧字面量的接线指针）」，而非「规格子树/生命周期/wrap-up」类。
- **Description**: 该 Allowed-delta note 有三处与当前制品矛盾：(1) `.specify/glossary.md` 是 EAS 27 成员之一；(2) 它就在 33 行映射表的第 19 行（expected-artifact，T016）；(3) 其 SC-009 归类是「plan 声明既有文件原地更新类」，不是 note 所写的「规格子树/生命周期/wrap-up 具名类别」。这是任务生成时遗留的陈旧说明，不产生覆盖缺口（表行与 plan/snapshot 一致，T016/T055 均覆盖 glossary），但同一文件的说明与表格自相矛盾，会误导实现阶段的 SC-009 范围归类。
- **Recommendation**: 改写 `tasks.md:86`：明确 `.specify/glossary.md` 是 EAS 成员（映射表第 19 行，由 T016 原地更新）且同属 SC-009「plan 声明既有文件原地更新类」的允许差异集；删除「不是 EAS 成员 / 不在 33 行映射内 / 经规格子树·生命周期·wrap-up 类别纳入」的错误表述，保留「EAS 快照 27 成员与 `list_sha256` 不变」。

### r4-a3-F002

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/feature-ref.md:107`（§7.1 归属结论）；对照 `feature-ref.md:92`、`:105`、`test-evidence/overlap-plan.json`
- **Evidence**:
  - `feature-ref.md:107`: "- 归属结论：4 个共享交付根均由本特性（作为 135 的原地演进）修改；除 135 外无任何既有 spec 对这些文件主张 same-path 交付——全部 20 条 `framework-map.md` same-path 历史行级声明（含 135 自身）与 12 条 nested-path 目录级声明（含 089 对 framework-map 的 1 条、其余 11 条落在 owner/fact/engine 的目录级声明）均已逐条裁决；135/136 两载体与规格树只读不动。"
  - `overlap-plan.json` 实测：`overlaps=35`；`same-path` 23 条 = `framework-map.md` 20 条（`048/073/078/084/089/095/097/100/105/107/109/110/111/112/113/120/121/132/134/135`）+ owner/fact/engine 各 1 条（均 135）；`nested-path` 12 条 = definitions 1（089）、yaml 3（084/088/093）、engine 7（027/033/056/067/088/089/093）、framework-map 1（089）。
  - `feature-ref.md:92` 已写明「与 135 之外的既有 spec 的 `framework-map.md` 重叠：为共享注册表的既有历史声明重叠；……既有行所有权归各自特性」；`feature-ref.md:105` 表格也列出 `framework-map.md` same-path 20（含 19 个 135 之外的 spec）。
- **Description**: 归属结论第一句「除 135 外无任何既有 spec 对这些文件主张 same-path 交付」与紧随其后的「全部 20 条 `framework-map.md` same-path 历史行级声明（含 135 自身）」直接矛盾（20 − 135 = 19 个既有 spec 主张 same-path，如 048、073 等），也与 JSON/表/`feature-ref.md:92` 矛盾；此外 owner/fact/engine 三路径确有 11 条 nested-path 目录级重叠（结论句已承认并裁决）。逐条裁决本身完整（35 条均落入 §7.1 表与 §7 裁决），缺陷仅在结论句的陈述失实、自相矛盾。
- **Recommendation**: 将结论句限定到路径与重叠类型，例如：「除 135 外无其他既有 spec 对 owner/fact/engine 三路径主张 same-path 文件交付；`framework-map.md` 的 20 条 same-path 历史行级声明（含 135 与另 19 个特性）按行级所有权逐条裁决；12 条 nested-path 均为目录级历史声明。」与 `feature-ref.md:92`/`:105` 及 JSON 保持一致。

### r4-a3-F003

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/tasks.md:299`（T058）；对照 `.specify/templates/verification-log-template.md:30,73`、`.specify/shared/workflow/acceptance-hardening.md:176`、`scripts/bash/run-tests.sh:65`
- **Evidence**:
  - `tasks.md:299`（T058）: "…execute the feature smoke command `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_engine.py`, capture raw output and exit status into `.specify/specs/137-file-spacetime-coordinate/test-evidence/smoke-2026-12-23.txt`, and write exactly one three-key smoke record into `verification.md` (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`; `smoke_command` as one simple command with no leading VAR= assignment)…"
  - `.specify/templates/verification-log-template.md:30`: "`smoke_command` carries ONE simple command and no leading environment assignment: the parser reads `key=value`, so `VAR=x pytest …` would be parsed as the key `VAR`."；同文件 `:73`: "smoke_command — one shell command, verbatim, with no leading `VAR=value` assignment…"。
  - `.specify/shared/workflow/acceptance-hardening.md:176`: "| `smoke_command` | one shell command, verbatim; end-to-end over the feature's main flow, not the whole suite |"。
  - `scripts/bash/run-tests.sh:65`: `for candidate in "${SPECKIT_PYTHON:-}" "$repo_venv" ".venv/bin/python" "python3" "python"; do`（`python3 -m pytest --version` 实测为 pytest 8.4.2，存在可用默认解析）。
- **Description**: T058 给出的「executed smoke command」带前导 `SPECKIT_PYTHON=/usr/bin/python3` 环境赋值，而同句对记录字段的要求与模板均禁止 `smoke_command` 前导 `VAR=`，并要求记录的是「verbatim」执行命令。任务未说明应执行哪一形态并原样记录（是去掉前缀的 `bash scripts/bash/run-tests.sh …`，还是 `env SPECKIT_PYTHON=/usr/bin/python3 bash …`）；若把示例命令直接抄入 `smoke_command=` 即违反任务自述约束与模板规则，若不抄则与「verbatim」有张力。属次要但可能影响 GATE-4 smoke 记录规范性的执行歧义。
- **Recommendation**: 在 T058 明确一个同时满足「verbatim」与「无前导 VAR=」的可执行命令，例如 `bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_engine.py`（`run-tests.sh` 默认解析 `python3`，本环境 pytest 8.4.2 可用）或 `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_engine.py`，并让 capture、执行与 `smoke_command=` 三处使用同一条命令。

### r4-a3-F004

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:191`（FR-002）、`:204`（FR-014）；对照 `contracts/declaration-and-wiring.contract.md:22`（C-43）、`:18`（C-41）、`tasks.md:191`（T014）、`:266`（T045）
- **Evidence**:
  - `requirements.md:191`（FR-002）: "owner 文档 MUST 拥有：……规范形态/**变体**/零转义字面路径/路径安全/往返规则…… owner 文档 MUST 声明本特性（Feature 137）取代 Feature 135 的坐标协议定义，同时保留 135 为历史交付记录。"
  - `requirements.md:204`（FR-014）: "owner 与 137 文档 MUST 声明 137 取代 135 的坐标协议定义，135 作为历史记录保留……"
  - `contracts/declaration-and-wiring.contract.md:22`（C-43）: "owner MUST 声明本坐标协议定义取代历史交付 `135-path-time-positioning` 的坐标协议定义……该声明在 shipped 文本中 MUST 保持 client-neutral（不写字面 `Feature 137` / `Feature 135` / `.specify/specs/137-` / `.specify/features/137` 等模式；Feature 编号与档案只读细节留在本规格与 feature 载体）。"
  - `tasks.md:191`（T014）: "client-neutral supersession declaration that this coordinate protocol definition supersedes the historical delivery `135-path-time-positioning` (never literal `Feature 137`/`.specify/specs/137-`)；`tasks.md:266`（T045）扫描 shipped owner text 的 client-neutrality banned patterns。
  - `contracts/declaration-and-wiring.contract.md:18`（C-41）持有章节名为 `## Canonical Form, Segmentation and Escaping(规范形态、切分与转义)`，内容清单为「规范形态/零转义/路径安全/往返」，无「变体」。
- **Description**: 两点措辞遗留：(1) FR-002 的 owner 内容清单仍写旧章节名衍生的「变体」（135 旧章 `Canonical Form, Variants and Escaping` 已由 137 改为 `Canonical Form, Segmentation and Escaping`）；(2) FR-002/FR-014 以 `Feature 137`/`Feature 135`/`137 取代 135` 描述 owner 声明，而 C-43 与 FR-019 要求 shipped owner 文本严格 client-neutral（不出现字面 `Feature 137`/`Feature 135`，以历史 slug `135-path-time-positioning` 表述）；契约与任务（T014/T045）已给出正确口径，但 requirements 单读可能被误读为要求在 owner 写字面编号。
- **Recommendation**: FR-002 将「变体」改为「切分」或与 C-41 的章节内容清单对齐；FR-002/FR-014 将 owner 声明改写为「以 client-neutral 表述（引用历史交付 `135-path-time-positioning`，不写字面 Feature 编号）声明取代其坐标协议定义」。

### r4-a3-F005

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:131`（US4 Independent Test）；对照 `requirements.md:137`（US4 场景 3）、`:352`（SC-004 Source）、`contracts/engine-interface.contract.md:38`（C-30）、`contracts/declaration-and-wiring.contract.md:14`（C-39）、`scripts/python/declaration_reader.py:400`、`tests/contract/test_path_time_positioning_declarations.py:160,227,279`
- **Evidence**:
  - `requirements.md:131`: "**Independent Test**: 用夹具逐个触发 9 类结果与退出码 0/1/2；只读探针检查零写入；双跑比较输出；**篡改事实/contract 行数确认退出 2**；确认 help/version 与未声明选项语义。"
  - `requirements.md:137`（US4 场景 3）只写 "篡改/缺失/损坏/结构键集失配事实时引擎退出 2"，未把 `contract` 行数作为引擎退出 2 条件。
  - `scripts/python/declaration_reader.py:400-407`：`load_fact` 通过 `load_facts` 遍历 `facts/*.yaml` 按 `fact` 键匹配，不读取 `contract.yaml` 行数；引擎不会因 `contract.yaml` 行数变化而退出 2。
  - `tests/contract/test_path_time_positioning_declarations.py:160,227,279`：`_check_contract_lines` 是守卫侧断言（C-39 的 122 行/末行/既有行不变），不是引擎 exit 2 触发。
  - `requirements.md:352`（SC-004 Source）措辞为 "声明事实/contract 行数与篡改夹具输出"，可视为两类夹具输出的并列表述，但同样未分清触发主体。
- **Description**: US4 Independent Test（及 SC-004 Source）把「篡改事实 → 引擎 exit 2」与「contract 行数钉值 → 守卫断言」压缩成「篡改事实/contract 行数确认退出 2」，易被误读为引擎也需对 contract 行数篡改退出 2（契约 C-30/C-39 与 `declaration_reader` 实现均不支持该读法）。T007/T008 的任务描述已分别正确落位，因此不影响任务可执行性，仅属需求测试措辞歧义。
- **Recommendation**: 拆分表述为「篡改事实（缺失/损坏/结构键集失配/协议标量失配）→ 引擎 exit 2；`contract.yaml` 行数/登记漂移 → `declarations` 守卫 `_check_contract_lines` 断言转红」，同步 `SC-004 Source` 的措辞。

### r4-a3-F006

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/plan.md:357`（F-11 `**command**`）、`:369`（F-12 `**command**`）
- **Evidence**:
  - `plan.md:357`（F-11 command）以字面占位符结尾：`... <6 pinned-test modules>`；直接按记录命令复制执行得到 `bash: -c: line 0: syntax error near unexpected token 'newline'`（实测）。
  - `plan.md:369`（F-12 command）同样以 `<6 pinned-test modules>` 结尾；而 `plan.md:346`（F-10 command）已展开 6 个模块完整路径，`test-evidence/fact-impact-sweep.txt:654`（F-12 块）也给出展开路径的命令；按展开路径复跑恰好得到 F-12 raw 56（grammar 31 / engine 25）与未命中 37（22/15），与 plan 一致。
- **Description**: F-11/F-12 的 `- **command**:` 行含未展开占位符 `<6 pinned-test modules>`，不属可直接复算的命令；scope 行虽写明「同上 6 个 pinned-test 模块」，但证据复算依赖 scoop 文件中的展开命令，降低了 plan 内记录的自包含可复核性。
- **Recommendation**: 将 F-11/F-12 的 command 行展开为 6 个模块完整路径（与 F-10 及 `fact-impact-sweep.txt` 一致），或改为指向 sweep 文件内的完整命令；不改动计数。

### r4-a3-F007

- **Severity**: LOW
- **Location**: `.specify/features/137-file-spacetime-coordinate.md:8`（Last Updated 摘要）与 `:71`（Status Tracking tasks 行）——生命周期载体相邻核对（不在本 worker 的修改面）
- **Evidence**:
  - `:71`: "| 2026-12-23 | tasks | Planned | tasks.md 60 任务落盘（Setup 3 / Foundational 9 / US1 5 / US2 5 / US3 5 / US4 10 / US5 14 / US6 4 / Polish 5）；……decomposition proceed（fr=22 task=60）；pre-analyze --stage tasks pass（0 error / 10 advisory；fr=22 sc=10 tasks=60 clauses=52 files=11）…… |"
  - `:8` 的 tasks 落账摘要同样记录 "tasks.md 60 任务落盘（Setup 3 / …）"、"task=60"、"tasks=60"。
  - 当前 `tasks.md` 实测 61 行 T001–T061：Setup 4（T001–T004，其中 T001 为 repair-r1 提交 `c37ec947a` 补入的 implement-start 全量 baseline 槽位）、Foundational 9（T005–T013）、US1 5、US2 5、US3 5、US4 10、US5 14、US6 4、Polish 5 = 61；`test-evidence/plan-derived-coverage.txt`/`repair-r3.md` 与 validate-tasks 读数亦为 61。
- **Description**: repair-r1 在 tasks 阶段制品上补入 T001 并把原 60 任务顺延为 T002–T061（共 61），但生命周期载体的 Last Updated 摘要与 tasks Status Tracking 行仍保留补入前的「60 任务 / Setup 3 / task=60 / tasks=60」。该行是 dated 阶段记录（写于 tasks 提交 `84bdbe46d`），但摘要也在当前载体上；与当前 tasks.md（61）及 EAS/coverage 读数不一致，可能误导实现/审计对任务规模的复算。
- **Recommendation**: 在下一次载体更新（T056 implement 记录或允许的 carrier 维护）时，将 tasks 阶段摘要中的任务数与分解读数刷新为 61（Setup 4），或注明「tasks 阶段原始 60 任务；repair-r1 补入 T001 后为 61」；不改写 dated 证据文件。

---

## 汇总

- **严重度计数**: CRITICAL `0`；HIGH `0`；MEDIUM `3`（r4-a3-F001、r4-a3-F002、r4-a3-F003）；LOW `4`（r4-a3-F004、r4-a3-F005、r4-a3-F006、r4-a3-F007）。
- **无 CRITICAL / HIGH 发现**: 本读域覆盖/依赖/范围核心面全部通过——52 条款 `[green:]` 零重复全覆盖、61 任务 `[blockedBy]` 传递闭包完整无环、Tests Mode ON 先红后绿顺序正确、Plan-Derived Coverage 表覆盖 EAS 27 成员 + affected pinned-test 6 文件、Fact Impact Sweep F-1…F-12 原始命中与 F-12 37 行分布逐项复算一致、3 声明消费者守卫实测 coincidental 不修改、overlap 35 条均逐条裁决、135/136 规格树与载体未改动、无第二套机制、`**Input**` 与 `contract.yaml` 基线保持。
- **MEDIUM 性质**: 三者为任务/计划说明层的陈述失实或执行歧义（glossary EAS 附注、feature-ref overlap 结论句、T058 smoke 命令形态），不产生契约语义冲突或覆盖缺口；建议在实现前顺手修正以免误导范围归类/smoke 记录。
- **备注**: 本 worker 读域提示中的「60 任务」「T051」对应 repair-r1 之前的编号；当前制品为 61 任务（Setup 4）、消费者守卫验证任务为 T052，任务/契约/覆盖表与证据均按 61 一致。
