# Contract: checker-interface（声明分支检查器接口）

**Feature**: 118 | **Spec**: `../requirements.md` | **Data model**: `../data-model.md`
**性质**: 结构契约。检查器的调用面、候选派生、分类台账校验、锚解析、清单写出与退出码。
记录字段与不变量归 `../data-model.md`（DM-002…DM-005）；本文件只固定行为义务，不复述字段表。

## 条款

**C-101** 检查器 MUST 以 `scripts/python/declared-branch-check.py` 为唯一规范源；其安装镜像
`.specify/scripts/python/declared-branch-check.py` MUST 由 `python3 scripts/python/sync-mirrors.py --write`
再生成，MUST NOT 手改镜像；该脚本 MUST NOT 进入 `PROJECTED_FILES`（纯字节副本）。 (FR-001, FR-005, FR-007)

**C-102** 检查器 MUST 满足脚本接口契约：`-h`/`--help` 在动作为空时回答 usage/options/side-effects/exit-codes；
`--version` 输出一行机器可读身份；任一未声明选项 MUST 以非零退出并给出可识别错误，且以上回答 MUST 先于任何
动作、写入或提示。 (FR-005, RS-004)

**C-103** 检查器 MUST 恰有两个动作：`collect`（只读；从入口基线到当前树枚举候选）与 `derive`（校验分类台账、
解析锚存在性、写清单并输出读数摘要）。MUST NOT 引入其它写入动作或第二份清单格式。 (FR-001, FR-003)

**C-104** 候选派生范围 MUST 为「入口基线 → 当前树」的变更文件：`git diff --name-only <baseline>` 的路径
并上 `git ls-files --others --exclude-standard` 的未跟踪路径；MUST 排除非行为面（`tests/**`、`docs/**`、
`.specify/specs/**`、`.specify/session/**`、`.specify/knowledge/**`、`.specify/history/**`、
`.specify/feedback/**`、`.specify/state/**`、`.specify/.tmp/**`、`**/test-evidence/**`、`__pycache__`、二进制）；
两侧同时变更的镜像副本 MUST 按源计一次（镜像路径排除，映射读 `scripts/python/sync-mirrors.py` 的
`MIRROR_PAIRS`，不另立映射）。被跳过的文件（删除的路径、二进制或未声明扩展名）MUST 记入清单
`skipped_files[]`（每项附 `skip_reason`，取值域归 DM-004），MUST NOT 静默丢弃；删除的路径不产生候选——
本读数只覆盖新增分支。 (FR-001, US2-AC3)

**C-105** 候选判定 MUST 由检查器内单一 `BRANCH_PATTERNS` 表决定：差异新增行（`git diff -U0` 的 `+` 行，
未跟踪文件整文件）命中任一模式即为候选；模式族覆盖代码条件（`if`/`elif`/`else`/`match`）、循环退出
（`while`/`until`）、异常处理（`try`/`except`/`catch`/`finally`）、shell `case`/`when`，与文本条件规则
（`when`/`if`/`unless`/`otherwise` 及 `如果`/`若`/`否则`/`除非`）。每条模式 MUST 映射到 DM-002 声明的
`pattern_family` 闭集之一；`surface_class` 的派生规则（按 path 扩展名）归 DM-002。模式表 MAY 过近似；
MUST NOT 存在未记录模式的静默派生。 (FR-001, A-02)

**C-106** 候选 MUST 携带稳定标识（DM-002 / I-4），使同一内容在重推导后得到同一 `candidate_id`；
候选集 MUST 按 `(path, line, candidate_id)` 确定性排序。 (FR-001, SC-003)

**C-107** 运行 MUST 为每个候选作者化一条分类记录，按 `../data-model.md` 的 DM-003 落盘（schema 与字段归
DM-003，本契约不复述）。`derive` MUST 校验：每个候选恰有一条记录、无未知标识、`classification` 取值合法、
`reason` 非空、`new` 行的 `justification` 非空（FR-002 的锚—分支对应理由；`reason` 只承担分类理由）；
`new` 行携带 `anchors` 键（空列表合法——空或全部不可解析即由 C-109 计 untraceable，MUST NOT
因缺少锚而拒绝分类）。违反任一校验即退出 2 并逐条点名。 (FR-001, FR-002)

**C-108** 锚 MUST 只按 `../data-model.md` § Anchor resolution sources 的三种语法（`FR-` / 条款 / `DM-`，语法与
解析来源归该节；条款语法按 owner 的六形态识别，legacy/YAML 形态只读参与、规范书写仍为 canonical）在本特性
正式制品中解析**存在性**；不匹配任一语法或解析不到的锚 MUST 标为 unresolvable 并在
该行具名。任务行、代码注释、提交说明、测试名与跨特性编号 MUST NOT 作为可解析锚。 (FR-002, A-03)

**C-109** `new` 行 MUST 至少有一个可解析锚才计 traced；零个可解析锚计 untraceable 并列出所引不可解析锚。
三计数只在 `new` 行上满足 `declared = traced + untraceable`；`moved`/`excluded` 行单列、不参与计数。 (FR-002, FR-003)

**C-110** `derive` MUST 整份再生成 `<feature-dir>/test-evidence/declared-branches.json`（schema
`declared-branches/1`；排序键 JSON）；同一树两次 derive 的可比投影（除 `generated_at` 外全部字段）
MUST 逐字节一致。 (FR-003, SC-003)

**C-111** 退出码 MUST 为：`0` 读数绿（`untraceable = 0`）；`1` 读数红（`untraceable ≥ 1`，清单仍写出）；
`2` 无法派生（参数错误、基线不可解析、台账缺失或非法、候选未分类、入口基线行缺失或不洁净）。退出码是
检查器自身的判定面，MUST NOT 复用或改写任何既有哨兵/退出码。 (FR-003, FR-004, FR-006)

**C-112** `derive` MUST 先读 `<feature-dir>/verification.md` 的入口基线行：`baseline_commit` 必须等于
`--baseline` 且 `baseline_tree_clean=clean`；行缺失或不洁净即退出 2，并给出具名的 first-capture failure
（位置+原因），MUST NOT 输出零计数或空清单冒充读数。 (FR-001, A-04)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-101 | FR-001, FR-005, FR-007 | `test_cli_surface_and_exit_codes`（源与镜像存在且字节相等） |
| C-102 | FR-005, RS-004 | `test_cli_surface_and_exit_codes`（`-h`/`--version` 零副作用；未声明选项非零） |
| C-103/C-104/C-105/C-106 | FR-001 | `test_candidate_enumeration_and_id_stability` |
| C-107/C-108/C-109 | FR-001, FR-002 | `test_ledger_coverage_and_anchor_resolution` |
| C-110/C-112 | FR-003, SC-003 | `test_inventory_determinism_and_capture_failure` |
| C-111 | FR-003, FR-004, FR-006 | `test_cli_surface_and_exit_codes`, `test_untraceable_named_escalation` |
| C-104（镜像去重） | FR-001, US2-AC3 | `test_mirror_deduplication_counts_source_once` |