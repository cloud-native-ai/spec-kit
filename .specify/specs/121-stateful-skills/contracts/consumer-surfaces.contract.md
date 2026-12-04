# Contract — Consumer Surfaces（感知面名册与守卫）

**Spec**: `requirements.md` FR-009 / FR-010 | **Owner of the roster**: `shared/definitions/stateful-skill-definitions.md` § Perceived Flow Roster (Closed)
**Verification surface**: `tests/contract/test_stateful_skill_surfaces.py`（指针在场且可解析 + 逆样本）。

## C-060 — Eight-member roster, closed

名册 MUST 恰为八成员（`data-model.md` E-6 CS-1…CS-8），且每成员 MUST 履行下列义务；名册为封闭集，增删 MUST 是一次 owner 修订并同批更新守卫。守卫对 CS-1 的断言粒度 MUST 覆盖 Step 2 / Step 3 / Step 6 / Step 8 各一条（含 Step 3 的状态声明与 standalone 块写入义务），删任一句即转红（C-026 / F-46）。

| # | 成员 | 义务（指针落点） |
|---|------|------------------|
| CS-1 | `create-skills` | 判定 + 登记 + 报告（C-026）；`skills/external/create-skills/SKILL.md` Step 2 / Step 3 / Step 6 / Step 8 |
| CS-2 | `improve-skills` | 重判 + 同批更新（C-027）；`skills/external/improve-skills/SKILL.md` Workflow |
| CS-3 | `merge-skills` | 重判 + 不迁移 + 报告义务（C-028）；`skills/external/merge-skills/SKILL.md` § 8 |
| CS-4 | `run-skills` | 保留转述提示（C-048）；`skills/internal/run-skills/SKILL.md` § 3 / Boundaries |
| CS-5 | `templates/skills-template.md` + `scripts/bash/create-new-skill.sh` | 登记可选属性与缺省；脚手架默认无状态（C-030） |
| CS-6 | `skills/external/improve-skills/scripts/skill-shape.py` | 兼容性：合规声明不改变判定；MUST NOT 新增 frontmatter 规则 |
| CS-7 | `templates/commands/skills.md` | 一条指向 owner 页的入口指针；per-tool 副本再生成（C-065） |
| CS-8 | 执行末尾链 | 三形态载体（standalone 块 / 编译行 / 模板 Feedback 指针，见 `contracts/notice-carrier.contract.md`） |

引用组: (FR-009)

## C-061 — Non-members and reasons

owner 页名册节 MUST 记录两个不入册判定及理由：`coaching-skills` 经核对不编辑技能定义；命令面不承载技能执行提示。二者 MUST NOT 被守卫要求承载状态性义务。

引用组: (FR-009)

## C-062 — Shape gate compatibility is verified, not assumed

`skill-shape.py` 的现行行为（只度量体量与围栏、整体剔除 frontmatter，`skills/external/improve-skills/scripts/skill-shape.py:107-148`）MUST 被保持；守卫 MUST 用一份含合规 `## State Declaration` 的夹具运行该脚本并断言判定与无声明版本一致；MUST NOT 向该脚本新增 frontmatter 校验。

引用组: (FR-009)

## C-063 — Command entry pointer

`templates/commands/skills.md` 的 Delegation 节 MUST 增一条概念入口指针（体例仿既有 Pinning methodology 指针行，`:28`），指向 [[STR-001]]；MUST NOT 复述判据、闭集或提示规则。

引用组: (FR-009)

## C-064 — Pointer resolvability, 100%

本特性新增的全部指针（owner 页内、三创作面、`run-skills`、命令模板、模板/清单、framework-map、词汇表提案）MUST 解析成功。守卫 MUST 建立「文件 → 期望指针字面量」清单逐项断言；MUST 带一个死指针逆样本（改坏一处 → 红，复原 → 绿）。

引用组: (FR-009)

## C-065 — Per-tool copies stay generated

`templates/commands/skills.md` 的修改 MUST 经 `scripts/python/regen-command-copies.py` 再生成每工具副本；`--check` MUST exit 0。现役副本目录：`.claude/commands/`、`.github/prompts/`、`.opencode/command/`、`.qoder/commands/`；不存在副本目录的工具不生成副本。

引用组: (FR-009)

## C-066 — Guard discipline

全部新守卫 MUST：只读、落既有 `tests/` 层、经唯一入口 `scripts/bash/run-tests.sh` 运行；每条新检查 MUST 带逆样本（弄坏输入 → 红，复原 → 绿）；MUST NOT 新增扫描器、修改既有扫描器模式或扩宽 BLOCKING 模式（A-11 / FR-012）。

引用组: (FR-010)
