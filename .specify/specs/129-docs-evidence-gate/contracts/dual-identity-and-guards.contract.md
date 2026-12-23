# Contract: 双身份落点与自动化守卫（dual-identity-and-guards）

**Feature**: 129-docs-evidence-gate → Feature 129 Docs Evidence Gate（文档证据门禁）
**FR 覆盖**: FR-001, FR-010, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020
**载体**: 框架源（`scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py`、
`shared/workflow/expression-gates.md`、`skills/external/create-docs/references/engine-invocations.md`）、
`scripts/python/sync-mirrors.py`（只消费）、`scripts/bash/run-tests.sh`（唯一测试入口）、`tests/contract/test_docs_evidence_gate.py`（新守卫）

本契约固定双身份（框架源 → `.specify/` 镜像）落点与发布路径、镜像一致性判据、自动化守卫覆盖面、
既有测试钉值边界、CLI/JSON 兼容与范围闭合。所有判据 MUST 可由确定性命令复算。

## 条款

- **C-23** (source-first edits, mirrors generated): 全部行为与规则修正 MUST 先落框架源：
  `scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py`、
  `shared/workflow/expression-gates.md`、`skills/external/create-docs/references/engine-invocations.md`。
  `.specify/` 运行时镜像 MUST 由既有生成器 `python3 scripts/python/sync-mirrors.py --write` 产出（MUST NOT 手改）：
  `.specify/scripts/python/doc-consistency-check.py`、`.specify/skills/create-docs/scripts/docs-utils.py`、
  `.specify/shared/workflow/expression-gates.md`、`.specify/skills/create-docs/references/engine-invocations.md`；
  触达对子为 `scripts → .specify/scripts`（strict）、`skills/external → .specify/skills`（扁平）、`shared → .specify/shared`。
  判据：`python3 scripts/python/sync-mirrors.py --check` 对本线触达对子零新增漂移（编辑前基线为全对 rc 0，见 `research.md` M-02）。`sync-mirrors.py --write` 在 implement 阶段于源编辑后执行（前提：四个框架源已修改；示例由 C-25(h) 守卫钉住）；本阶段已执行的命令只有 `--check`（M-02）。(FR-016; SC-008)
- **C-24** (source/mirror parity and dual-shape behavior): 同步后每个触达源与其镜像 MUST byte-identical（`cmp` 一致）；
  同一 fixture 分别以框架源形态与 `.specify/` 镜像形态执行引擎（`doc-consistency-check.py --faces evidence` 与
  `docs-utils.py --action validate --baseline …` 及 `--action update-baseline`）时，退出码与 JSON 输出 MUST 一致
  （比对面：退出码、`faces` / `findings` / `degradations` 或 `violations` / `baseline` / `added` / `removed` / `retained`）。
  (FR-016, FR-018; SC-008)
- **C-25** (deterministic guard suite coverage): 新增自动化守卫 MUST 经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <path>` 运行、确定性、无网络、在 pytest `tmp_path` + `git init` fixture 上运行，至少覆盖：
  (a) 行内代码标记红/绿：仅行内代码含 `证据：` / `证据:`（单反引号、多反引号）→ 0 finding / `evidence: pass`；散文标记 → 既有五条规则照常（缺 as-of、非法等级、缺 source 等）；合法标注 `source:` 内行内代码仍被解析；
  (b) untracked 基线三态：git 工作树内未跟踪新鲜 → pass / 过期 → `as-of-stale` / 非 git 与 unborn → `not-evaluated`；提交前后（同日）读数一致；
  (c) pointer-only 与内容提交：内容提交 → pass；pointer-only 提交（仅改指针/链接）→ 仍 pass 无 `as-of-stale`；随后内容变更提交 → 旧 as-of 报 `as-of-stale`；首提交/混合/空白改动按内容提交；
  (d) validate 基线分类与生命周期：无基线缺省行为不变；带基线已知为零新增退出 0 且 known 可见；基线外新违规退出 1 且列为 new；身份（detail）变化的违规视为新增；已修复违规的旧条目为 stale；缺失/不可读/畸形基线 → exit 2 无成功 JSON；`update-baseline` 输出 added/removed/retained、保留 note、幂等、只写基线文件；
  (e) gate-then-commit 端到端：写入 → 提交前 evidence 门禁退出 0 → 提交 → 复跑退出 0 → pointer-only 提交 → 复跑退出 0；过期/畸形标注或基线外新增结构违规使门禁非零；
  (f) 两脚本 CLI 接口契约：`-h` / `--help` 零副作用、`--version` 单行身份、未声明选项（含 `--` 之后）非零退出、`--help` 列出 `--baseline` / `--note`、`--action` 接受 `update-baseline`；
  (g) OSOT 定义点检索计数：四条规则句仅在 `shared/workflow/expression-gates.md` 定义（他处仅指针）；validate 存储形态/旗标仅在 docs-utils 侧；
  (h) 镜像一致性与双形态执行：`sync-mirrors.py --check` 对触达对子零漂移、源/镜像 byte-identical、两形态运行同一 fixture 结果一致。(FR-017; SC-001…SC-008, SC-010)
- **C-26** (existing test pin boundary): 既有测试 MUST NOT 被削弱；仅当实现时发现断言钉住缺陷行为（无历史降级、pointer-only 重置基线、行内代码标记误判）时，才可按 FR-017 将断言更新为修正后的行为并在提交说明披露。Fact Impact Sweep 实测本线无须改任何既有断言（affected 0）；既有相关测试相对冻结基线零新增失败（`comm -13` 为空）。(FR-017; SC-006, SC-010)
- **C-27** (CLI / JSON compatibility): 两个脚本 MUST 保持 Script Interface Contract 与既有输出契约：`doc-consistency-check.py` 的 action / faces / 五条 evidence 规则名 / verify JSON 字段 / 退出码 0/1/2 不变；`docs-utils.py` 既有 action 集合与 `--allow-special` 语义不变、validate 缺省输出与退出码不变；新增字段（`baseline` 对象）与新增动作/旗标（`update-baseline`、`--baseline`、`--note`）为增量并已文档化（`--help` + `references/engine-invocations.md` § Validate）。(FR-015, FR-018; SC-006)
- **C-28** (scope closure, verbatim input and writing discipline): `requirements.md` 的 `**Input**` 字段 MUST 逐字承载派发简报 §1 两条 backlog 原文（含标记字面量与反引号路径原样，不增删改、不翻译、不概括；SC-009 判据 = 逐字符子串，证据 `test-evidence/verbatim-check.txt`），任何转述 MUST 遵守 Commission Fidelity（宪法 XXV）。变更集 MUST ⊆ `plan.md` § Expected Artifact Set 具名成员 ∪ 规格子树证据类；MUST NOT 新增守护进程、常驻服务、linter 服务、第二登记/分类数据文件或新 `/speckit.*` 命令；MUST NOT 改写既有 spec 目录、历史记录或无关 owner 页；MUST NOT 批量重写既有文档的证据标注；MUST NOT 更改既有违规 kind、结构基线值或门禁阈值；MUST NOT 引入网络依赖或自动提交。新增/修改的规范正文 MUST 满足写作纪律：`shared/` 定义处核心概念双语呈现、面向人的消息遵守 User-Facing Comprehension、包含性/稳定性声明按 Closed-Set Claims 五要件书写（`requirements.md` SC-010）。(FR-001, FR-010, FR-015, FR-019, FR-020; SC-009, SC-010)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-23 / C-24 | FR-016, FR-018 | `sync-mirrors.py --check` 零新增漂移；`cmp` 一致；源/镜像双形态输出一致 |
| C-25 | FR-017 | 八类守卫用例逐项成立（红/绿 fixture）；经 `run-tests.sh` 运行 |
| C-26 | FR-017 | 既有断言零削弱；基线失败名差 `comm -13` 为空 |
| C-27 | FR-015, FR-018 | CLI 契约守卫与既有契约测试通过 |
| C-28 | FR-001, FR-010, FR-015, FR-019, FR-020 | 变更集与 EAS 之差为空；结构化搜索零新增机制；写作纪律符合 |
