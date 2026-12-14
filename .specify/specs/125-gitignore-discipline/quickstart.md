# Quickstart: 125-gitignore-discipline

**Feature**: 125-gitignore-discipline → Feature 125 Gitignore Discipline（忽略纪律）
**Date**: 2026-12-14 · 命令以仓库根（worktree）为相对基准。

四个场景：S-1 流程决策推演（无命令）；S-2 运行守卫（按例声明前提，implement 后可用）；
S-3 镜像基线核对（本阶段已执行，输出为实测）；S-4 分发面的只读确认（按例声明前提）。

## S-1 — 四阶段流程推演（无命令）

对任一即将落盘或暂存的仓库内路径，按 owner 页规则正文推演：

1. **创建前分类**：意图交付物（应被跟踪）或临时/scratch/运行期产物（不得被跟踪）。
   - 若为临时物：路径 MUST 在创建前已被 `.gitignore` 覆盖；未覆盖时不创建，改选已忽略的
     受制裁根（`~/tmp/<project>/<purpose>/` 或 `.specify/.tmp/<purpose>/`）、先在正确 owner 落忽略规则、
     或取得显式授权。
2. **落盘前校验**：以 `git check-ignore` 为唯一 oracle（`gitignore-gate.py check-ignore`）；
   已忽略放行、未覆盖拒绝并按上一步处置。
3. **暂存/提交前门控**：将候选路径集 × 意图交付物集合 × 授权记录集交给
   `gitignore-gate.py classify`；`intended` / `ignored-authorized` 放行，`ignored` /
   `unignored-undeclared` 拒绝；候选集之外的未跟踪未忽略文件只报告 finding。
4. **清理与例外**：工作项结束时清理 scratch；保留为证据时明示原因与位置；可逆清理自动执行，
   破坏性/治理保留动作按 `confirmation-gates` 治理；例外仅限封闭五项（见 owner 页）。

## S-2 — 运行守卫（implement 后可用）

```bash
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py
```

**按例声明**：该命令指向的守卫模块由 implement 阶段创建（本阶段不存在），故本阶段不执行；
其可执行性前提如下（`/speckit.tasks` 与 `/speckit.implement` 应复测而非继承）：

- 前提 1：守卫路径 = `tests/contract/test_gitignore_discipline.py`（`contracts/guard-and-wiring.contract.md`
  C-20 的单一具名路径）；
- 前提 2：唯一入口 `scripts/bash/run-tests.sh` 支持路径选择并可收集 `tests/contract/` 模块——本阶段
  已实测收集能力（`--collect-only tests/contract/test_temp_directory_discipline.py` →
  `11 tests collected`，rc 0，见 `test-evidence/research-measurements.txt` M-06）；
- 前提 3：`SPECKIT_PYTHON=/usr/bin/python3` 为本环境解释器选择（派发口径）；
- 钉住该例的契约：`contracts/guard-and-wiring.contract.md` C-20 / C-21 的判定与结构用例。
- 落位后的期望：全部守卫测试通过；红/绿反例可复跑（SC-002 / SC-003 / SC-006）。

## S-3 — 镜像基线核对（本阶段已执行）

```bash
python3 scripts/python/sync-mirrors.py --check
```

实测输出（2026-12-14，编辑前基线）：rc 0；`templates/ == .specify/templates/ (23 files, byte-identical)`、
`skills/external/ == .specify/skills/ (540 files, byte-identical)`、
`skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)`、
`agents/ == .specify/agents/templates/ (20 files, byte-identical)`、
`scripts/ == .specify/scripts/ (139 files, byte-identical)`、
`shared/ == .specify/shared/ (139 files, byte-identical)`；六条 projection 检查 ok。

判定口径（C-06 / C-23）：编辑发生在框架源后，`sync-mirrors.py --write` 生成镜像并重跑 `--check`，
与上述**编辑前基线**做单向比较（`current − baseline = ∅`，即本 spec 触及镜像对无新增漂移）；
不使用「全绿」作绝对判据。

## S-4 — 分发面的只读确认（按例声明前提）

**按例声明**：本阶段为设计阶段，分发后的 fresh init fixture 与 live instructions 刷新由 implement 阶段
实测，本阶段不创建/不执行该 fixture。前提与形态：

- 前提 1：`templates/constitution-template.md` 新增 `XXV. Gitignore Discipline (忽略纪律)`，
  `templates/instructions-template.md` 新增 `## Gitignore Discipline (忽略纪律)`，owner 页
  `shared/guidelines/gitignore-discipline.md` 与门控脚本 `scripts/python/gitignore-gate.py` 落框架源；
- 前提 2：`src/specify_cli/__init__.py` 的 `copy_local_templates` 复制 `templates/` 根文件、
  `shared/` 整树与 `templates/gitignore-specify-template` → `.specify/.gitignore`（本阶段实读确认，
  见 `test-evidence/research-measurements.txt` M-06）；
- 前提 3：`scripts/bash/generate-instructions.sh` 以按节加法 reconcile 把模板新节注入 live
  instructions（本阶段实读确认，L317–331）。
- 落位后的期望：fresh init fixture 收到模板化原则、流程章节、owner 页与 `.specify/.gitignore`；
  live instructions 携带新章节（SC-004）。
