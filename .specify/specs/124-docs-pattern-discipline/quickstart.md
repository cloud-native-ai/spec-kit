# Quickstart: 124-docs-pattern-discipline

**Feature**: 124-docs-pattern-discipline → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**Date**: 2026-12-11 · 命令以仓库根为相对基准。

四个场景：S-1 写作者的 R1 判定与指针文法（无命令）；S-2 守卫运行（按例声明前提，implement 后可用）；S-3 两顶帽子核对（本阶段已执行，输出为实测）；S-4 冻结基线采集（按例声明前提，implement 编辑前执行）。

## S-1 — R1 判定与 Source 指针（示例文法，无命令）

对任一取值陈述单元按 C-04 / FR-004 的**唯一三态判定表**判定（问 1 Owner question 三值：找到 / 不存在 / 无法判定；问 2 Drift question 仅在问 1 = 找到时求值）：

- **S1（问 1 = 找到 ∧ 问 2 = 是）→ 具体事实**：只可指针引用；为可读性展示派生投影时 MUST 携带相邻的指针行。允许形态（表格正上一行）与围栏化示例：

  ```text
  Source: `docs/concepts/documentation-model.md#r2-navigation-and-index-discipline`
  ```

  禁止形态：表格单元格内的 `Source:`；无指针的 owner 枚举复制。
- **问 1 = 找到 ∧ 问 2 = 否 → 非具体事实（允许）**：不要求指针。
- **S2（问 1 = 不存在）→ 该事实 MUST NOT 入文**（留在机器工件/代码中）。
- **S3（问 1 = 无法判定）→ 按 S2 保守处置，MUST NOT 入文**；owner 裁定后重判。

多 owner → 多行 `Source:`；`#anchor` 可选、SHOULD 指向稳定标题（锚点完整性不宣称机械保证）；文法示例与反例示范 MUST 围栏化——围栏内同形行不参与行级判定（FR-005(f)）。

## S-2 — 运行 R1/R2 守卫（implement 后可用）

```bash
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_pattern_discipline.py
```

**按例声明**：该命令指向的守卫模块由 implement 阶段创建（本阶段不存在），故本阶段不执行；其可执行性前提如下（`/speckit.tasks` 与 `/speckit.implement` 应复测而非继承）：

- 前提 1：守卫路径 = `tests/contract/test_docs_pattern_discipline.py`（C-22 的单一具名路径）；
- 前提 2：唯一入口 `scripts/bash/run-tests.sh` 支持路径选择并可收集 `tests/contract/` 模块——本阶段已实测收集能力（`--collect-only tests/contract/test_docs_command_template.py` → `22 tests collected`，rc 0）；
- 前提 3：`SPECKIT_PYTHON=/usr/bin/python3` 为本环境解释器选择（派发口径）；
- 落位后的期望（implement 阶段实测填充）：全部测试通过、五面反例判红可复跑（SC-003 / SC-005）。

钉住该例的契约：`contracts/guard-module.contract.md` C-22（五面）与 C-22.1…C-22.5；守卫自身的反例函数是该契约的验收面。

## S-3 — 两顶帽子核对（本阶段已执行）

```bash
python3 scripts/python/regen-command-copies.py --check
```

实测输出（2026-12-11）：`OK: all per-tool command copies match the source templates.`；exit 0。

```bash
python3 scripts/python/sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs
```

实测输出（2026-12-11）：`scope --only: skills/external/create-docs, skills/external/improve-docs` / `ok skills/external/ == .specify/skills/ (8 files, byte-identical)`；exit 0。

判定口径（C-19 / SC-007）：编辑发生在框架源后，重跑上两条命令，与上述**编辑前基线**做单向比较（`current − baseline = ∅`，即无新增漂移；基线条目转合规属改善、不计回归）；不使用「全绿」作绝对判据。

## S-4 — 冻结基线采集（implement 编辑前执行）

**按例声明**：基线文件由 implement 阶段在首次编辑前采集（本阶段不创建），故本阶段不执行。前提与形态：

- 前提 1：文件落点 `.specify/specs/124-docs-pattern-discipline/test-evidence/docs-pattern-baseline.md`（FR-023 的记账载体；允许差异集 ① 内）；
- 前提 2：名称级分节 `[orphans]` / `[no-declaration]` / `[broken-links]`，每行一个仓库根相对路径，行首 `#` 为注释——与 C-22.2 / C-22.3 的守卫读取格式一致；
- 前提 3：采集时点为「本线首次编辑文档空间之前」（M-03/M-05/M-06 的读数可作交叉核对，不作为替代；**孤儿清单按 FR-013 的索引链传递闭包谓词采集**——M-04 的「直达」口径读数为 Phase 0 历史记录，与闭包读数不同面，不得混用）。

执行落位后的期望：守卫的变更集断言以该文件为 referent 做名称级集合差，差为空（SC-004 / SC-010）。
