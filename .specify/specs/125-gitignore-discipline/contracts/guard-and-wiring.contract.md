# Contract: 守卫模块、接线与范围闭合（guard-and-wiring）

**Feature**: 125-gitignore-discipline → Feature 125 Gitignore Discipline（忽略纪律）
**FR 覆盖**: FR-008, FR-011, FR-013, FR-015, FR-016, FR-017, FR-018, FR-020, FR-021, FR-022, FR-023
**载体**: `tests/contract/test_gitignore_discipline.py`、`shared/workflow/artifact-commit-step.md`、变更集范围

本契约规定确定性守卫的最小用例集、`artifact-commit-step.md` 的单行指针接线、范围闭合与写作合规。

## 条款

- **C-20** (guard module and minimal red/green set): MUST 新建单一守卫模块 `tests/contract/test_gitignore_discipline.py`，经唯一入口 `scripts/bash/run-tests.sh` 运行，确定性、无网络；fixture 在 `tmp_path` 下 `git init` 构造并覆盖 worktree 形态（`.git` 为文件的链接工作树）。模块 MUST 至少含以下判定用例：(a) 暂存未被 `.gitignore` 覆盖且未声明为意图交付物的新路径 → `unignored-undeclared` 拒绝（exit 1）；(b) 暂存被 `.gitignore` 覆盖且无记录强制添加授权的路径 → `ignored` 拒绝（exit 1，经 C-09/C-11 的 `--no-index` 忽略查询判定，覆盖已暂存/已跟踪路径）；(c) 未跟踪、未暂存的已忽略 scratch 不构成提交候选（不产生违规）；(d) 声明为意图交付物的未忽略新文件 → `intended` 放行（exit 0）；(e) 写入前忽略校验对已忽略受制裁根返回 `ignored`、对未覆盖路径返回 `not-ignored`（退出码 0 / 1）。守卫 MUST 以程序判定，不调用模型，不依赖网络。(FR-013)
- **C-21** (guard exception, boundary and structure cases): 守卫 MUST 覆盖：FR-015 五项例外的条件成立放行 / 条件不成立拒绝（原子写临时文件清理后不成候选、残留候选被判违规；库/OS 临时目录与仓外路径不进入候选、绝对或越界路径 exit 2；带日期记录作为意图交付物放行、被忽略且无授权拒绝；有效授权记录放行 / 缺字段或自我授权拒绝；仓外路径不适用 `.gitignore`）；FR-016 已跟踪且命中忽略 pattern 的文件作为 `tracked-ignored` finding 报告且不被 `git rm --cached`/删除；FR-017 非 git 上下文显式降级（`check-ignore` 的 `non-git` 与 `classify` 的 exit 2，不产生假绿）；结构断言——live/template 宪法原则与 instructions 章节存在且标题逐字、owner 页与镜像 byte-identical、owner 定义点计数 = 1（owner `##` 标题不出现于投影面与既有 owner 页）、`artifact-commit-step.md` 指针行在位、既有 owner 正文未被复制改写。守卫 MUST 另断言两次同输入运行输出一致且脚本运行不改动工作树；含空格与非 ASCII 字符的路径经 NUL 安全传递判定正确。(FR-013, FR-015, FR-016, FR-017)
- **C-22** (artifact-commit-step one-line pointer): `shared/workflow/artifact-commit-step.md` 的 `## The step` 内、编号步 1（暂存步）之前 MUST 恰增一行指针，指向 `shared/guidelines/gitignore-discipline.md` 与 `scripts/python/gitignore-gate.py classify` 的暂存前调用；既有步骤文本与标题序列 MUST 保持字节不变；该编辑 MUST 为纯加法且不复述门控判定规则；镜像 `.specify/shared/workflow/artifact-commit-step.md` MUST 由 `sync-mirrors.py --write` 生成并 byte-identical。(FR-008, FR-011)
- **C-23** (scope closure, zero new mechanisms and containment claim): 变更集 MUST ⊆ `plan.md` § Expected Artifact Set **∪ 证据落点类**；**证据落点类** = 本 spec 子树 `.specify/specs/125-gitignore-discipline/test-evidence/` 与 `.specify/specs/125-gitignore-discipline/notes/` 下的全部文件，加 spec 根 `.specify/specs/125-gitignore-discipline/coverage-baseline.txt`（路径族谓词，不逐件枚举）。该并集 MUST ⊆ **允许差异集**；**允许差异集** = `plan.md` § Expected Artifact Set 的 33 个具名成员 ∪ 证据落点类（由 plan 冻结清单与上述路径族谓词机械复算）；`sync-mirrors.py` 与 `generate-instructions.sh` 的依赖映射仅用于校验镜像/投影对子集（`feature-delivery` 的镜像成员与经 `generate-instructions.sh` 的 `.specify/instructions.md`）与各自被编辑源一一对应且 byte-identical，不用于推导其余成员。MUST NOT 新增守护进程、常驻服务、linter 服务、登记系统或第二分类数据文件；MUST NOT 修改 `shared/guidelines/confirmation-gates.md` 判据、`scripts/python/scan-temp-usage.py` 扫描边界/白名单或既有五组相关守卫的断言；MUST NOT 收敛仓内既有未忽略脏文件、MUST NOT 改写既有 spec 目录或既有非流程驱动宽暂存引用。包含性声明按 Closed-Set Claims 五要件书写：基线参照物 = feature base `aaccec31d`；比较单元 = Expected Artifact Set 声明的产物类 + 证据落点类；允许差异集 = `plan.md` § Expected Artifact Set 33 个成员 ∪ 证据落点类（机械复算；依赖映射只覆盖镜像/投影对子集）；允许集之外逐字节一致，允许集之内通过结构不变量（语法、无未展开占位、既有节序列不变、指针可解析）；零未定义聚合词。可复算判据：`git diff --name-only aaccec31d..HEAD` 与 `git status --porcelain` 的并集逐路径归类为 EAS 成员 / 证据落点类 / 违规，违规计数 = 0。(FR-018, FR-021, FR-022)
- **C-24** (self-hosting closure and existing guards): 实现完成时本仓 live `.specify/constitution.md` 与 `.specify/instructions.md` MUST 携带新原则/新流程节且与各源/镜像一致；五组既有守卫（`test_temp_directory_discipline.py`、`test_directory_governance.py`、`test_root_gitignore_anchoring.py`、`test_specify_gitignore_template.py`、`tests/integration/test_specify_gitignore_install.py`）经唯一入口相对冻结基线零新增失败；受影响钉值更新文件 `tests/contract/test_constitution_double_landing.py`、`tests/contract/test_fast_fail_discipline.py`、`tests/contract/test_pinning_distribution.py`、`tests/contract/test_script_interface_contract.py` 的既有断言 MUST NOT 被削弱（只重钉受影响计数/版本/清单）；新增扫描面约束（confirmation-gate 扫描器、双语字面量守卫、schema 列集扫描、fast-fail 标题扫描、closeout 唯一 owner 扫描）MUST 保持零新增违规。(FR-020, FR-023)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-20 | FR-013 | 守卫模块红/绿用例 (a)–(e) 经唯一入口运行 |
| C-21 | FR-013, FR-015, FR-016, FR-017 | 例外/边界/结构 fixture 断言 |
| C-22 | FR-008, FR-011 | `artifact-commit-step.md` 单行指针与既有步字节不变 |
| C-23 | FR-018, FR-021, FR-022 | 变更集 ⊆ 允许集；零新机制；closed-set 五要件 |
| C-24 | FR-020, FR-023 | 既有守卫零新增失败；双落地钉值与投影一致；扫描面零新增违规 |
