# Research: 129-docs-evidence-gate — Phase 0（现状实测与设计输入）

**Date**: 2026-12-16 · **Branch**: `129-docs-evidence-gate` · **Stage base**: `68bea8a33`（feature base `3152eaa21`）
所有命令以仓库根（本 worktree）为相对基准、可复算；读数均为 2026-12-16 本仓实测，原始读数落
`test-evidence/research-measurements.txt`（M-01…M-08）。本文件只提供设计输入，不是运行时规则正文：
证据语法与 as-of 的唯一 owner 是 `shared/workflow/expression-gates.md`（C-17…C-19），evidence 面机械判定归
`scripts/python/doc-consistency-check.py`，validate 引擎与基线存储形态归 `skills/external/create-docs/scripts/docs-utils.py`
（及 `skills/external/create-docs/references/engine-invocations.md` § Validate），镜像由 `scripts/python/sync-mirrors.py` 生成。

## Q1 — `doc-consistency-check.py` 的 evidence 面现状与三处缺陷是什么？

- **M-01 / M-08**：`scripts/python/doc-consistency-check.py` 1756 行；`FACES = ("reader", "evidence", "duplicate", "count")`；
  `GRADE_MARKERS = ("证据：", "证据:")`；`iter_lines`（L300–316）逐行追踪围栏代码块并产出 `in_fence`；
  `check_evidence`（L464–553）在 L480 以 `any(m in raw for m in GRADE_MARKERS)` 判定注记行并对 `raw` 调
  `parse_annotation`（L442–461），**未剥离行内代码**；`parse_annotation` 在 `raw` 上找首个标记候选并取
  `rest = raw[index+len(marker):]` 解析 grade / `as-of` / `source`；`last_commit_date`（L406–439）以
  `git -C <parent> log -1 --format=%cs -- <name>` 取日期，空输出返回 `no commit history for <name>`，
  `check_evidence` L520–530 将 `commit is None` 记 `not-evaluated` 降级，L531–541 以 `as_of < commit` 报 `as-of-stale`。
- **缺陷 1（行内代码误判，FR-002）**：仅行内代码 span 中出现 `证据：` / `证据:` 的行也被当成注记行。
- **缺陷 2（untracked 降级，FR-004/FR-005）**：git 工作树内无提交历史的路径返回 `commit is None` → `not-evaluated`（阻断退出 1）。
- **缺陷 3（pointer-only 重置基线，FR-006/FR-007）**：基线直接取该文件最后一次提交日期，指针/引用改动也推进基线。
- **既有降级边界（A-15）**：非 git 上下文（`git log` rc 128）→ 显式 `not-evaluated` + 退出 1；`--allow-degraded` 是唯一显式放宽（`main` 尾部）。
- **实测 git 语义（M-04）**：有提交的仓库里对未跟踪文件运行 `git log --format=... -- <path>` → rc 0、空输出；
  `git log -1 --format=%cs HEAD` → 有效日期。unborn 仓库（`git init` 无提交）两者均 rc 128（`fatal: your current branch ... does not have any commits yet` / `ambiguous argument 'HEAD'`）。
  非 git 目录 `git log` rc 128（`not a git repository`）。因此「无历史」与「无 HEAD」都必须先查 git 上下文并保留显式降级（C-04）。

## Q2 — 两个引擎与 owner 的 CLI / JSON 契约与既有守卫钉值是什么？

- **doc-consistency-check.py（FR-006/FR-018）**：`--action verify|structure`，faces 四面；verify JSON 顶层
  `action` / `checked_at` / `scope` / `faces` / `findings` / `count_check` / `degradations`；五条 evidence 规则名
  `grade-asof-unpaired` / `grade-invalid` / `as-of-malformed` / `as-of-stale` / `source-missing`；退出码 0/1/2；
  `--help`/`--version`/未声明选项由 `script_interface_cli.guard_argv` 守卫（`_SIG_DECLARED` 已含全部现有选项）。
  本线不改其 CLI 旗标与 JSON 字段（C-06/C-27）。
- **docs-utils.py（FR-008…FR-011/FR-018）**：`--action` 当前取值
  `scan`/`expire`/`clean`/`archive-check`/`stats`/`validate`/`fix-links`/`audit`/`obligation`；`cmd_validate(root, extra_special)`
  产 `{"violations": [...]}`，非空退出 1、空退出 0（M-01/M-06：本仓 `--action validate --root .` 实测
  `{"violations": []}` rc 0）；`--allow-special` 仅扩展保留名注册表；`main()` 目前对 validate 无基线输入。
  脚本尾部 `# script-interface:86` 块的 `_SIG_DECLARED` / `_SIG_HELP` 是声明选项词表与帮助体（历史提交 `d21dc8906`
  显示新增选项（`--record`/`--only`/`--json`）须同趟更新这两处并镜像）。新增 `--baseline`、`--note` 与动作
  `update-baseline` 必须同步该块（C-15）。
- **既有守卫计数（M-01）**：`tests/contract/test_doc_consistency_checker.py` 704 行 / 28 个 `def test_`；
  `tests/contract/test_docs_utils_cli.py` 210 / 11；`tests/unit/test_doc_consistency_rules.py` 323 / 14；
  `tests/contract/test_expression_gates_doc.py` 793 / 21；`tests/contract/test_expression_gate_wiring.py` 618 / 16；
  `tests/integration/test_expression_line_pilot.py` 601 / 12。`test_docs_utils_cli.py::test_c1` 断言现有 action
  名出现在源码字面量中并拒绝未知 action——新增 action 不触碰既有断言（动态集合为子集断言）。

## Q3 — `expression-gates.md` 拥有什么、被哪些守卫钉住？

- **M-01**：`shared/workflow/expression-gates.md` 190 行；`## 证据分级与 as-of`（L75–87）承载标记/等级/as-of/source 语法与
  `as-of-stale`（L85 写作「早于该文件最后一次提交日期」）；`## 阶段算子表`（L42–59）的
  `G-plan-structure`（L49）与 `G-implement-structure`（L56）判据写作「零新增违规」，未点名基线调用形态；
  `## 结构/链接/构建只是必要条件`（L89–93）保留 2026-10-24 快照 `violations = 3`（`broken-link` 2 + `note-frontmatter` 1）。
- **既有守卫（`test_expression_gates_doc.py`）**：`test_c05` 钉住 `实测/推断/引用`、`YYYY-MM-DD`、`封闭三值`、
  `source-missing`、`三件套`、`evidence-step.md`、`single-run-evidence.md`；`test_c06` 钉住 `零新增`、`not-applicable`、
  `必要条件`、`MUST NOT … 正确性`、`broken-link`、`note-frontmatter`、`violations = 3`；`test_c15` 解析算子表每行
  反引号命令，要求脚本存在且每个 `--flag` 出现在该脚本 `--help` 中（动态，新行在 `--help` 补齐后通过）；
  `test_c16` 只对命名 `validate-requirements.py` 的行计数；`test_c02` 要求 8 阶段覆盖、列数一致、face id 与阻断级别合法。
- **分派结论**：四条新增规则句与算子行接线只落在本 owner 文件；`test_c05`/`test_c06` 所需字面量全部保留（C-17…C-22）。

## Q4 — 双身份与镜像现状（M-02 / M-03）？

- `sync-mirrors.py --check` 基线 rc 0：`templates` 23、`skills/external` 540（扁平投影到 `.specify/skills`）、
  `skills/internal` 163、`agents` 20、`scripts` 140（strict）、`shared` 140 全部 byte-identical；六条 projection 检查 ok。
- `MIRROR_PAIRS`（L93–101）含 `scripts → .specify/scripts`（strict）、`skills/external → .specify/skills`（flat，排除 `site`/`internal`）、
  `shared → .specify/shared`；`PROJECTED_FILES` 只含 6 个版本桥/投影文件，**不含**本线四个触达文件 → 镜像必须
  byte-identical，由 `sync-mirrors.py --write` 生成，不得手改（C-23/C-24）。
- 触达对子：`scripts/python/doc-consistency-check.py` ↔ `.specify/scripts/python/doc-consistency-check.py`；
  `skills/external/create-docs/scripts/docs-utils.py` ↔ `.specify/skills/create-docs/scripts/docs-utils.py`；
  `shared/workflow/expression-gates.md` ↔ `.specify/shared/workflow/expression-gates.md`；
  `skills/external/create-docs/references/engine-invocations.md` ↔ `.specify/skills/create-docs/references/engine-invocations.md`。

## Q5 — 既有测试是否钉住缺陷行为（A-15 复核）？

- **M-04 / Fact Impact Sweep F-1…F-2**：`grep -rn 'no commit history' tests/ --include='*.py'` 零命中；
  `grep -rn '早于该文件最后一次提交日期' tests/` 零命中；`grep -rn 'update-baseline'`、`validate-baseline` 零命中；
  `pointer-only` 的既有命中均为无关特性的「pointer-only duty」措辞（F-3，全部 coincidental）。
- **仍成立的边界断言**：`test_c04_evidence_asof_stale_not_evaluated_outside_git`、`test_c08_not_evaluated_is_never_a_pass`、
  `test_asof_staleness_outside_git_is_not_evaluated_with_reason` 钉住非 git 降级（修订后仍成立，不改）；
  `test_c04_evidence_*_against_last_commit` 的 fixture 都是单次内容提交且 `as-of` 等于提交日期 → 基线语义不变。
- **结论**：**无须更新任何既有测试断言**（affected 0）；新增守卫落一个新模块即可（C-25/C-26）。

## Q6 — docs 机器区与基线文件现状（M-06）？

- `docs/.speckit/` 已存在（`audit/`、`plans/`、`runs/`、`target-structure.md`），`docs/.speckit/validate-baseline.json`
  当前不存在且未被 git 忽略（`git check-ignore` rc 1）。它是**消费项目声明文件**（schema 归 docs-utils），
  本仓不在 plan/implement 中伪造一份；默认 validate 不自动加载它，故本仓读数保持 `{"violations": []}` rc 0。

## Q7 — 四项关键设计裁决（与 requirements Clarifications Q1–Q5 一致，仅细化实现落点）

- **D-1 行内代码剥离 = 等长掩码（blanking）**：`prose_view(raw)` 按 CommonMark 反引号串规则把每个代码 span
  （开始 N 个反引号，止于下一个恰为 N 个反引号的串）替换为等长空格；未闭合反引号串保持字面；围栏代码块继续由
  `iter_lines` 整段跳过。标记判定在 `prose_view(raw)` 上做（取 `证据：`/`证据:` 两标记中最早出现位置）；
  `parse_annotation(raw, prose)` 从该偏移在**原始行**上解析 grade / as-of / source，从而不破坏 `source:` 内的行内代码
  （如 `` `pytest -q` exit 0 ``）。索引一致，不产生位置漂移。
- **D-2 基线解析统一入口**：`evidence_baseline(path)` 依次：`git -C <parent> log --format=%H%x00%cs -- <name>`
  （rc≠0：探测 `rev-parse --is-inside-work-tree` 区分 unborn/git 不可用，均返回显式 reason → `not-evaluated`；
  输出非空：按提交新→旧逐一分类，首个内容提交的 `%cs` 即基线；输出为空：`git -C <parent> log -1 --format=%cs HEAD`
  成功则用 `HEAD` 日期作为 untracked/暂存/显式忽略路径的基线，失败则 `not-evaluated`）。路径参数用 argv 列表 + `--`
  避免空格/非 ASCII 分词；`show <rev>:<repo-rel>` 的 repo-rel 由 `git rev-parse --show-toplevel` 推导。
- **D-3 pointer-only 机械判据**：`split_pointer_tokens(text)` 先提取指针 token（Markdown 链接/图片 target、URL、
  含 `/` 且至少一段含 ASCII 字母的路径引用 token（可带 `#anchor`、可带前导 `./`/`../`），纯数字段日期形态 `2026/10/24`
  不计入），再从剩余文本按 token 正则切分（ASCII 词含内部 `-`/`_`/`'`、CJK 连续段、`->`、其余单字符标点）并丢弃
  封闭框架词（`owner`/`pointer`/`see`/`reference`/`ref`/`path`（ASCII 不分大小写）与 `指针`/`路径`/`路径引用`/`见`/`链接`（精确））
  与封闭指针框架标点（`` ` ``、`:`、`：`、`→`、`->`）。`pointer-only` 当且仅当 `old_content == new_content` 且
  `old_pointers != new_pointers`；首提交/无首父/父版本缺失/`old==new`/内容差异/空白或标点改动（指针未变）→ 内容提交。
  不读提交信息措辞。
- **D-4 validate 基线机制**：存储 `docs/.speckit/validate-baseline.json`（顶层唯一键 `entries`；每条恰含
  `kind`/`path`/`detail`/`note`，前三非空字符串、`note` 字符串）；身份键 `(kind, path, detail)` 精确多重集一对一匹配；
  `--baseline` 只读、缺省不加载；输出保留 `violations` 并增量 `baseline {path, known, new, stale, counts}`；
  带基线退出码 = `new` 非空 1 / 空 0；缺失/不可读/畸形 → stderr + exit 2；`update-baseline` 显式冻结/更新
  （缺省路径 `<root>/docs/.speckit/validate-baseline.json`；输出 `added`/`removed`/`retained`；保留留存条目 `note`；
  新增条目取 `--note` 或 `""`；幂等；只写该文件）。
- **D-5 owner 接线**：`expression-gates.md` § 证据分级与 as-of 增补四条规则句；§ 结构/链接/构建只是必要条件保留
  dated 快照并对齐零新增机制句（只按路径引用 docs-utils 基线，不复述 schema）；`G-plan-structure` /
  `G-implement-structure` 行命令改为 `python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root . --baseline docs/.speckit/validate-baseline.json`；
  引用文档 `engine-invocations.md` § Validate 承载存储形态与调用说明；`expression-gates.md` 只按路径引用。
- **D-6 守卫与预算**：新增单一守卫模块 `tests/contract/test_docs_evidence_gate.py`（红/绿 fixture 覆盖 SC-001…SC-008、
  SC-010）；plan 阶段为文档型阶段，E3 记 `not-run-docs-only`；不削弱、不重钉既有断言（见 Q5）。

## Q8 — 边界确认（FR-015 / FR-019）

- 不改：证据等级封闭三值、注记语法（除标记判定外）、六面封闭集、算子 id、阶段集合、确认门控判据、
  `structure-baseline.txt` 机制、`evidence-step.md` 七态、`single-run-evidence.md` 值域、既有 spec 目录、无关 owner 页。
- 不新增：守护进程/服务/linter 服务/第二分类数据文件/新 `/speckit.*` 命令/网络依赖；不批量重写既有证据标注；
  不自动暂存/提交（validate 与 evidence 面只读；`--json-out` 是既有显式写点）。
- 双身份：框架源先行，`.specify/` 镜像经 `sync-mirrors.py --write` 生成；源与镜像 byte-identical，二者行为一致。

## Q9 — 独立 Explore 扫描补充的实现约束（2026-12-16）

对 `tests/` 全量的独立只读扫描补充了 implement 阶段必须遵守的既有守卫约束（均无需重钉，但新增代码/文字必须绕开）：

- **docs-utils.py 源码禁词**：`tests/contract/test_docs_utils_cli.py::test_c10_engine_does_not_touch_feedback_machinery`
  对源码 lower 后断言不含 `feedback` 子串——新增代码注释/标识符 MUST NOT 出现该词。
- **只读块边界**：`tests/unit/test_docs_utils_obligation.py::test_c002_open_for_write_never_seen` 禁止在
  `# --action obligation` … `# End of the read-only obligation block`（L362–791）之间出现任何写入调用——
  新写入动作 `cmd_update_baseline` MUST 位于该块之外（如 `cmd_audit` 一侧，L791 之后）。
- **动作注册表字面量**：同文件 `test_c015_validate_action_intact` 以正则 `choices\s*=\s*\[([^\]]*)\]` 解析
  `--action` 选择集并断言 `validate` 与 `obligation` 仍在；新增 `update-baseline` 可加入，但 MUST 保持该
  `choices=[...]` 字面量形态与单引号小写短横线命名；`cmd_validate` 函数体内 MUST NOT 出现 `obligation`。
- **缺省 validate 字节稳定**：`tests/integration/test_docs_command_scenarios.py` 断言两次缺省 `validate`
  输出 `first == second`——缺省路径不得加入时间戳或变化字段；基线分类只在 `--baseline` 分支输出。
- **`broken_links(root)` 签名**：`tests/unit/test_sanitize_checks_refs.py` 导入并调用 `broken_links(root)`；
  保持 `cmd_validate(root)` 缺省返回 `{"violations": [...]}` 与 `broken_links` 签名兼容。
- **OWNER_PATHS 冻结**：`tests/contract/test_expression_faces.py` 断言 `len(module.OWNER_PATHS) == 9`；
  不改 `doc-consistency-check.py` 的 `OWNER_PATHS`。
- **expression-gates.md 词汇守卫**：`tests/contract/test_expression_compatibility.py::test_stage_skip_claims_only_appear_as_rejection`
  对 owner 中含 `跳过`/`缩短`/`改判`/`skip`/`exempt` 或（含 `豁免` 且邻 `阶段`/`门禁`/`gate`/`stage`）的行要求否定标记；
  新增规则/机制句 MUST 避开这些词（用「已知项」等），或同句含否定标记；不触碰 `## 阶段不变量` 的唯一拒绝句。
- **声明层指针保留**：`tests/contract/test_harness_triple_structure.py` 依赖 `expression-gates.md` 的两条
  `shared/declarations/facts/…#/statement` 指针（L26–27），编辑时 MUST 保留。
- **算子列禁代码型算子**：`tests/contract/test_isomorphism_map.py` C-11 禁止执行算子列出现 `pytest`/`--cov`/
  `coverage` 等代码型算子——新增/修改的 `G-plan-structure` / `G-implement-structure` 行不含这些 token。
- **expression-gates-doc 既有字面量**：`test_c05` / `test_c06` / `test_c08` 要求的字面量（封闭三值、`YYYY-MM-DD`、
  `三件套`、`source-missing`、`evidence-step.md`、`single-run-evidence.md`、`零新增`、`not-applicable`、`必要条件`、
  `broken-link`、`note-frontmatter`、`violations = 3`、`24`/`0.90`/`40`）在编辑后 MUST 保留。
- **哈希/清单**：069a 冻结 manifest（74 条）不含本线四个源；`sync-mirrors.py --check` 与
  `test_expression_compatibility.py` 的镜像 byte-identical 断言覆盖四个触达文件的源↔镜像对。
