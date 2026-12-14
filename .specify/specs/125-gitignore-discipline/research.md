# Research: 125-gitignore-discipline — Phase 0（现状实测与设计输入）

**Date**: 2026-12-14 · **Branch**: `125-gitignore-discipline` · **Stage base**: `388d6ff87`
所有命令以仓库根（本 worktree）为相对基准、可复算；读数均为 2026-12-14 本仓实测，原始读数落
`test-evidence/research-measurements.txt`（M-01…M-11）。本文件只提供设计输入，不是运行时规则正文
（完整规则正文的唯一 owner 是 `shared/guidelines/gitignore-discipline.md`，FR-010）。

## Q1 — 宪法、模板与双落地守卫的现状与钉值是什么？

- **M-01 宪法现状**：`.specify/constitution.md` v1.22.0（`**Version**` 行，Last Amended 2026-12-10），
  live 原则 roster 25 条（`^### [IVXLCDM]+\. `），末条 `XXV. Commission Fidelity (委托保真)`；
  `templates/constitution-template.md` 24 条（末条 `XXIV. Commission Fidelity (委托保真)`）。
  `.specify/templates/constitution-template.md` 为 `templates/` 的运行时镜像（`sync-mirrors.py --check` 一致）。
- **M-02 钉值**：
  - `tests/contract/test_constitution_double_landing.py`：`TEMPLATE_COUNT = 24`（L77）、
    `LIVE_COUNT = 25`（L86）、`COMMAND_COUNT = 17`（L94）、`DOUBLE_LANDING_WATCHLIST` 11 条（L51–62）。
  - `skills/internal/manage-constitution/SKILL.md` 的 `- **MUST include**` 子条目
    （`^  - \*\*<Title>\*\* —`）实测 **17** 条，末条 `Commission Fidelity (委托保真)`。
  - `tests/contract/test_fast_fail_discipline.py`：L1117 live 版本钉值 `"1.22.0"`；
    L1307 watchlist 长度钉值 `len(entries) == 11`；L785–786 顶层 `##` 节计数
    `TPL_EXPECTED = 42` / `LIVE_EXPECTED = 43`；L1357/1367 live 原则行枚举
    `len(rows) == 25` / 去掉 Fast Fail 块后 `len(before) == 24`；test_x13 由三份工件自派生计数对照
    double-landing 的三枚常量；test_x6 与 double-landing test_c12 取 watchlist **末条**并要求其标题前缀
    出现在 live 宪法前 40 行（Sync Impact Report 内）。
  - `tests/contract/test_pinning_distribution.py` L194–195 把 `TPL_EXPECTED`/`LIVE_EXPECTED`
    钉为 `"42"`/`"43"`（mutation 腿 L534–535 同步替换），因此**任何**新增 `##` 节都会同时触碰它。
- **M-10 原则块结构约束**（`test_constitution_double_landing.py::_check_structure`，被 sibling 复用）：
  heading `^### [IVXLC]+\. .+$`；标题与首个 bullet 之间为以冒号结尾的 claim 句；逻辑 bullet 数
  3–6 且**每条**含 `MUST`/`MUST NOT`；块内每行长度 `< 100`；`Rationale:` 前恰一空行且为 1–4 句；
  无 `[UPPER_SNAKE_CASE]` 占位。`templates/constitution-template.md` 还在
  `scan-confirmation-gates.py` 的扫描面内（governance-kept，但仍计入总数），新块 MUST 对
  `BLOCKING_RE` 零命中。
- **约束推论**：新增独立原则落两表表尾（live `XXVI` / template `XXV`，标题逐字
  `Gitignore Discipline (忽略纪律)`，半角括号经 clarify-facts F2 验证）；live 版本 1.22.0 → 1.23.0
  并 prepend Sync Impact Report（须含 `Gitignore Discipline` 前缀）。双落地计数与所有衍生钉值
  （含 M-02 的 fast-fail L785/L786/L1117/L1307/L1357/L1367 与 pinning-distribution L194/L195/L534/L535）
  同趟更新。

## Q2 — instructions 的现状、生成器行为与节计数钉值是什么？

- **M-03**：`.specify/instructions.md` 344 行 / 43 个 `^## ` 节；`templates/instructions-template.md`
  324 行 / 42 个 `^## ` 节；唯一差异是 live 多出项目自有节 `## Recurring Operational Lessons`
  （`diff` 仅 `39a40`）。`## Temporary Directory Discipline` 位于 template L102 / live L114；
  其后紧邻 `## Script Interface Contract`。
- **生成器**（`scripts/bash/generate-instructions.sh`）：对 live 只做**按顶层节的加法 reconcile**——
  template 中缺失的 `##` 节按 template 顺序注入到 live 下一个 template 节之前（`missing`/`later` 逻辑
  L317–331），既有节永不被改写（除已声明 legacy 替换）；`INSTRUCTIONS_BUDGET_BYTES=43008`；当前
  live 41841 B / template 37991 B（live 余量 1167 B）。`test_instructions_section_propagation.py` 的节传播断言
  要求 template 的全部 `## ` 节标题逐字出现在 live。
- **节顺序守卫**（`test_fast_fail_discipline.py` L612–620）：`DISCIPLINE_ORDER` 为 Token Efficiency /
  User-Facing Comprehension / Fast Fail / Dogfooding 四节；`CONTIGUOUS_THREE` 为 Documentation Map /
  Proactive Flow Trigger / Fact, Correctness & Logic Checks。新节插在 `## Temporary Directory Discipline`
  之后、`## Script Interface Contract` 之前，不触碰两者任一集合。
- **约束推论**：新顶层节 `## Gitignore Discipline (忽略纪律)` 落地 template，由生成器注入 live；节正文
  摘要 + 指针（owner 页、`artifact-commit-step.md`、`confirmation-gates.md`、
  `temp-directory-discipline.md`、`directory-governance.md`、`gitignore-gate.py` 与各阶段命令），
  不复述 owner 正文（owner 页的 `##` 标题不得出现在该节），零 `BLOCKING_RE` 命中，长度控制在预算余量内。
  live 与 template 都新增该节后，节计数 42/43 → 43/44（须更新 Q1 所述两处钉值）。

## Q3 — 既有 owner 页与 OSOT 边界现状？

- **M-04**：`shared/guidelines/temp-directory-discipline.md` 59 行（临时目录根/清理/例外）；
  `shared/guidelines/directory-governance.md` 98 行（命名/登记/运行期根）；
  `shared/guidelines/confirmation-gates.md` 149 行（两级判据/清单）；
  `shared/workflow/artifact-commit-step.md` 162 行（`## The step` 编号步 1–5 与 `## Close-out`）；
  `scripts/python/scan-temp-usage.py` 207 行、`scripts/python/scan-confirmation-gates.py` 205 行。
- 既有 owner 各自拥有既有 scope，且各有契约守卫（`test_temp_directory_discipline.py` 11 个测试、
  `test_directory_governance.py` 18 个等）。clarify 已裁定：既有 owner 页既有正文零改写；唯一强制的
  既有 owner 页编辑是 `shared/workflow/artifact-commit-step.md` `## The step` 暂存步前追加一行指针。
- **约束推论**：新 owner 页 `shared/guidelines/gitignore-discipline.md` 为唯一定义点（镜像
  `.specify/shared/guidelines/gitignore-discipline.md` 由 `sync-mirrors.py --write` 生成）；新页以
  `##` 边界节互引既有 owner；既有页与新页的 `##` 标题不得互相复制；`artifact-commit-step.md` 只加一行
  `gitignore-gate.py classify` + owner 页指针，既有步文本与标题序列不变。

## Q4 — 门控脚本的语义、载体与 git 实测是什么？

- **M-05 git 原语实测**（git 2.43.5，fixture 建在受制裁临时根并在同一次操作内清理）：
  - `git check-ignore --stdin -z`（NUL 分隔输入）输出**仅被忽略的路径**（NUL 分隔；含空格/CJK 路径原样
    输出）；混合集合 rc=0，全忽略 rc=0，全不忽略 rc=1。**因此不可只看 git 退出码**——必须解析 NUL 输出
    的成员集合来逐路径判定「ignored / not-ignored」。
  - 否定模式与父目录排除按 git 自身语义（`ignored/` + `!ignored/keep.txt` 时 `keep.txt` 仍输出被忽略）。
  - **已跟踪/已暂存文件**：默认 `check-ignore` 不报告已跟踪路径（rc=1、空输出）；`--no-index` 才报告
    （rc=0、输出路径）。按 C-09/C-11 同一查询语义，候选路径忽略判定用
    `git check-ignore --no-index --stdin -z`（已跟踪/已暂存候选同样按 `.gitignore` 规则报告命中）；
    已跟踪且命中忽略 pattern 的文件另经 `git ls-files -z` 加同一 `--no-index` 查询作为
    `tracked-ignored` finding 单独扫描（只报告）。
  - **非 git 上下文**：`git check-ignore` 返回 rc=128 且 stderr `fatal: not a git repository ...`，可稳定
    观察并映射为显式降级 `non-git`。
  - `git status --porcelain -z` 对未跟踪目录只给目录条目；`git ls-files --others --exclude-standard -z`
    给出逐个未跟踪且未忽略文件（含空格/CJK 全路径），适合「候选集之外的未跟踪未忽略 finding」。
- **M-11 脚本接口契约现状**：`shared/definitions/script-interface-definitions.md` §1.0 规定只读脚本
  basis `optional-read-only`（`-h/--help/--version` 推荐）；全仓 `script-interface-check.py --json
  --skip-probe --root .` 基线 rc=0。新脚本仍提供 `-h/--help/--version`、未知选项 exit 2、`--help`
  四标签（usage/options/side-effects/exit-codes）齐全，按 `scripts/python/` 既有只读脚本形态。
- **约束推论**：`scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`）
  两个动作 `check-ignore` / `classify`，退出码 0/1/2；check-ignore 三值 `ignored`/`not-ignored`/`non-git`；
  classify 四值 `intended`/`ignored-authorized`/`ignored`/`unignored-undeclared`；授权记录封闭四字段
  `path`/`reason`/`authority`/`recorded_at`（`authority` 仅接受 `user:` 引文/指针或 `record:<path>#<ruling>`
  可解析记录，自我授权非法）；单进程、零写盘、无网络、确定性；仅发起 git 只读子命令。

## Q5 — 框架源、镜像、init 与自托管分发现状？

- **M-06 镜像与生成器**：
  - `sync-mirrors.py` `MIRROR_PAIRS` 六对：`templates → .specify/templates`（排除 `commands`）、
    `skills/external → .specify/skills`（排除 site/internal）、`skills/internal → .specify/skills/internal`、
    `agents → .specify/agents/templates`、`scripts → .specify/scripts`（strict）、
    `shared → .specify/shared`。编辑前基线 `python3 scripts/python/sync-mirrors.py --check` rc=0：
    templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 139 / shared 139
    全部 byte-identical，六条 projection 检查 ok。判据为「本 spec 触及的镜像对无 NEW drift」。
  - `src/specify_cli/__init__.py`：`copy_local_templates` 复制 `templates/` 根文件到
    `.specify/templates/`（含 `constitution-template.md` / `instructions-template.md`）、复制
    `templates/gitignore-specify-template` 为 `.specify/.gitignore`、复制 `shared/` 整树到
    `.specify/shared/`（`copy_tree_with_rewrite`，源形引用改写为运行时形）。
  - `templates/gitignore-specify-template` 与 `.specify/.gitignore` 逐字节一致（34 行，`cmp` 相同），
    已含 `.tmp/`、`state/` 等；根 `.gitignore` 75 行。
- **约束推论**：所有框架源编辑（`templates/constitution-template.md`、`templates/instructions-template.md`、
  `shared/guidelines/gitignore-discipline.md`、`shared/workflow/artifact-commit-step.md`、
  `scripts/python/gitignore-gate.py`、`skills/internal/manage-constitution/SKILL.md`）经既有
  generators 生成 `.specify/` 镜像，不手改镜像；live 宪法/instructions 与镜像同趟一致；`.specify/.gitignore`
  与模板本线无需改动（无新运行期目录），只验证既有规则保持。

## Q6 — 既有守卫对将要编辑/新增面的钉值与扫描边界？

- **M-08 实测检索（详见 `plan.md` § Fact Impact Sweep）**：
  - **受影响（须同趟重钉）4 个测试文件**：`test_constitution_double_landing.py`
    （TEMPLATE 24→25、LIVE 25→26、COMMAND 17→18、watchlist +1）、`test_fast_fail_discipline.py`
    （版本 1.22.0→1.23.0；watchlist 11→12；原则行 25→26 / before 24→25；节计数 42/43→43/44）、
    `test_pinning_distribution.py`（节计数字面量 42/43→43/44，断言与 mutation 腿两处）、
    `test_script_interface_contract.py`（`test_c26` MUST-include 计数 `14` 在基线已陈旧——当前 17，
    本趟按新事实重钉为 18）。
  - **零命中事实**：`Gitignore Discipline|忽略纪律`、`gitignore-gate`、`gitignore-discipline`、
    `gitignore_discipline`、`git add -f` 在 `tests/**/*.py` 均零命中。
  - **同形命中（coincidental）**：`git check-ignore` 的 6 个既有使用点（`test_script_interface_contract.py`
    注释、`test_root_gitignore_anchoring.py`、`test_temp_directory_discipline.py`、`test_tools_domain.py`、
    `test_directory_governance.py` 等——只钉既有 oracle/既有文件，不读新脚本）；`recorded_at` 的
    既有命中（`test_sdd_routing_engine.py`、`test_green_point_claim.py`、docs-obligation / sdd_loop /
    nested 夹具——与授权记录四字段不同域）；`Temporary Directory Discipline` 的 3 个测试文件
    （既有节字节不变）。
  - **设计约束（若设计违规会转红但无需改既有断言）**：`test_confirmation_gates_sweep.py` 对
    `templates/instructions-template.md` 等扫描面要求 `BLOCKING_RE` 新增命中为 0；`test_bilingual_expression.py`
    的 `_corpus_files` 对三个字面量做唯一消费点扫描（新文档避免出现其字面量，包括
    `shared/guidelines/bilingual-expression.md` 与两个占位双语形）；`test_acceptance_schema_ownership.py`
    扫 `templates/` 与 `shared/` 的列集（新 owner 页避免重复三张 schema 列集表头）；
    `test_fast_fail_discipline.py::test_a18` 扫 `shared/` 与 `templates/` 的 fast-fail 专有标题/字面量
    （新页标题需避开其 `SECTION_HEADINGS`）；`test_git_closeout_contract.py` 的 negative search
    （新页不得出现 step-shaped `## … Close-out …` 标题）；`test_self_explanatory_constitution.py::test_c7`
    动态读取 watchlist 并断言每个标题在 template 存在（新条目落 template 即满足）；
    `test_expression_compatibility.py` 对 `.specify/instructions.md` 的允许路径检查保留
    `directory-governance.md` 针（既有节不动即满足），manage-constitution 允许条目的 marker
    `Directory Governance (Named, Documented, Ignored When Temporary)` 保持；`test_stateful_skill_surfaces.py`
    的文件计数 122 只覆盖技能文件（本线不新增技能文件）。

## Q7 — 兄弟守卫与结构断言的可复用面？

- 新建守卫 `tests/contract/test_gitignore_discipline.py`（唯一入口 `scripts/bash/run-tests.sh`）：
  fixture 在 `tmp_path` 下 `git init` 构造，覆盖 worktree 形态（`git worktree add` 生成的 `.git` 文件
  工作树）；断言面 = FR-013(a)–(e) 红/绿例 + FR-015 五项例外条件成立/不成立（含原子写残留；
  dated-record 条件按 owner 定义 FR-015(3)/C-15(3)，可判路径 = 证据落点类 C-23 路径族谓词或
  `--intended` / `--intended-file` 声明为意图交付物）+ FR-016
  已跟踪文件只报告不静默移除 + FR-017 非 git 显式降级不假绿 + 结构断言（live/template 原则与
  instructions 章节、指针可解析、owner 定义点计数 = 1、既有 owner 正文不改写/指针行在位）。
- 守卫经脚本路径加载（`importlib.util.spec_from_file_location` 或 `sys.executable` 子进程）调用
  `gitignore-gate.py`；不复制 git 匹配逻辑（以 git 为唯一 oracle）。

## Q8 — 继承阻断与依赖面抽取读数？

- **M-09 依赖声明集**（requirements § Related Feature 候选）：`046` / `083` / `091` / `111` / `124`。
- 按 `shared/workflow/acceptance-hardening.md` § Inherited Blockers 三源抽取：
  - 依赖详情 `## Deferred`：五份详情均无该节 → 0 行。
  - `verification.md` 的 `blocked|deferred|partial` 状态行：`083` → `SC-005_status=partial`
    （L146）；`124` → `SC-008_status=partial`（L311）；`046` 无 spec 目录/无 verification；
    `091` / `111` 无此类状态行 → 合计 **2 行**。
  - 非空 `deferred_tasks=`：`083` / `091` / `111` 的 `deferred_tasks=` 均为空 → 0 行。
- 处置：2 行均 `not-applicable`（各自特性自身验收读数，不构成本特性前提）；另以 `—` 哨兵行记录
  零行读数（`046`/`091`/`111` 详情与 verification 抽取为空）。

## 冲突消歧（C-D）

- **C-D1 — 需求未点名的两处衍生钉值**：requirements FR-002/FR-020 点名了 double-landing 与 fast-fail
  的版本/watchlist 钉值，但实测发现同批事实还会触碰 `test_fast_fail_discipline.py` L785–786/L1357/L1367
  与 `test_pinning_distribution.py` L194–195/L534–535。plan 把它们纳入 `affected` 制品集同趟更新
  （否则新增原则/新增 instructions 节会直接判红）。
- **C-D2 — `test_script_interface_contract.py::test_c26` 的陈旧计数**：其 `assert len(names) == 14`
  在 HEAD 已与实测 17 不符（早于本线即红）；本趟按事实重钉为 18（与 17→18 一致），不弱化断言。
- **C-D3 — 已跟踪文件查询语义**：默认 `git check-ignore` 不列已跟踪文件（实测 rc=1 空输出），
  `--no-index` 才列出（rc=0 路径输出）。按 C-09/C-11 同一查询语义，`classify` 对候选判定用
  `git check-ignore --no-index --stdin -z`（已暂存/已跟踪候选同样按 `.gitignore` 规则匹配）；
  已跟踪且命中忽略 pattern 的文件另由独立的 `git ls-files -z | git check-ignore --no-index --stdin -z`
  扫描作为 `tracked-ignored` finding 呈现（FR-016：只报告、不静默移除）。
- **C-D4 — git 退出码不是逐路径判决**：`git check-ignore --stdin -z` 有任一忽略即 rc=0（混合输入实测
  rc=0）；脚本必须以 NUL 输出成员集合逐路径判定并自行产生 0/1/2 退出码。
- **C-D5 — 空候选集与仓外路径**：`classify` 候选集必须非空且为仓库根相对 POSIX 路径；绝对路径 / `..`
  越界 / 仓外路径按输入错误 exit 2（FR-015(5) 的仓外路径不进入门控）；空候选集 exit 2。
- **C-D6 — 嵌套忽略根 vs `git status` 口径**：`git status --porcelain -z` 对未跟踪目录只列目录名，
  因此候选集外的未跟踪未忽略 finding 用 `git ls-files --others --exclude-standard -z`（逐文件）。

## 设计结论（供 plan 收敛）

1. 宪法：live `XXVI.` / template `XXV.`，标题逐字 `Gitignore Discipline (忽略纪律)`；原则块 6 条
   MUST bullet（权威载体+全层 git 语义、硬禁止+封闭例外限定、两校验点+显式呈现、清理与
   confirmation-gates 指针、owner 页路径指针+不复述、零新机制句）+ Rationale；live 版本 1.23.0 +
   Sync Impact Report；double-landing/fast-fail/pinning-distribution 钉值同趟更新。
2. instructions：template + live 新增 `## Gitignore Discipline (忽略纪律)`（置于
   `## Temporary Directory Discipline` 之后、`## Script Interface Contract` 之前），四阶段摘要 +
   指针，不复述 owner 规则表/枚举，零 `BLOCKING_RE`。
3. owner 页：`shared/guidelines/gitignore-discipline.md`（+ `.specify/shared/` 镜像）承载完整规则正文
   （权威载体/硬约束、四阶段、封闭五项例外、授权记录四字段、违反处置/降级、相邻 owner 边界、
   门控语义）；定义点计数 = 1。
4. 门控脚本：`scripts/python/gitignore-gate.py`（+ `.specify/scripts/` 镜像）——`check-ignore` /
   `classify` 两动作，封闭输出与退出码 0/1/2，确定性、只读、无网络；`artifact-commit-step.md` 暂存步前
   一行指针接入。
5. 守卫：`tests/contract/test_gitignore_discipline.py` 覆盖 FR-013(a)–(e)、FR-015/016/017 例外与边界、
   结构断言；同趟重钉 4 个既有测试文件的 `affected` 钉值。
6. 分发与自托管：镜像由既有 `sync-mirrors.py` 生成、live instructions 由 `generate-instructions.sh`
   注入、fresh init 经既有复制面拿到原则/流程/owner 页/`.specify/.gitignore`；零新机制、零新服务、
   零新顶层目录。
