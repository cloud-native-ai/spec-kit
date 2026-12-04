# Feature Reference — 121-stateful-skills → Feature 013 Skills Command

**Requirement → Feature**: `121-stateful-skills` → Feature 013 Skills Command
**Date**: 2026-12-04 | **Baseline**: `311e9778e` | **Status held**: Feature 013 = `Implemented`（不回退；plan 不落 `Implemented`）

## Binding（已履行，本阶段只核验）

| 事实 | 值 | 证据 |
|------|----|------|
| 绑定对象 | Feature 013「Skills Command」 | `.specify/specs/121-stateful-skills/requirements.md` § Related Feature；A-01 |
| 索引行 | `.specify/features.md:22` — 013 行 `Implemented`，Last Updated 已记 2026-12-04 clarify 绑定 | B-9 |
| 详情登记 | `.specify/features/013-skills-command.md:119-121` § Related Specifications 首条即本规格 | B-9 |
| Feature 再评估 | 无新增 / 合并 / 拆分；状态保持 `Implemented`（宪法 VII 无回退） | 本轮 plan 裁决（C-086） |
| 新增 Feature | 无 | 同上 |

**本 plan 对 Feature 的映射**：本特性是 Feature 013 技能生命周期的状态性迭代——概念 owner 页 + `stateful` 属性 + 创作面判定/登记义务 + 执行末尾提示 + 分发接线；不改变 013 的既有边界（不新增技能/命令/store）。

## FR → Contract 条款

| FR | 条款 |
|----|------|
| FR-001 | C-001, C-002 |
| FR-002 | C-003, C-004 |
| FR-003 | C-005 |
| FR-004 | C-006, C-025 |
| FR-005 | C-007 |
| FR-006 | C-010 |
| FR-007 | C-008, C-009, C-020…C-025, C-029, C-030 |
| FR-008 | C-040…C-050, C-052, C-053 |
| FR-009 | C-011, C-026…C-028, C-048, C-060…C-065 |
| FR-010 | C-022, C-066, C-087…C-091 |
| FR-011 | C-080…C-084 |
| FR-012 | C-051, C-092 |
| FR-013 | C-001, C-012, C-085 |
| —（治理义务，无对应 FR） | C-086（Feature 绑定与状态保持；归 A-01 裁决） |

## SC → Evidence

| SC | Path | 证据面 |
|----|------|--------|
| SC-001 | final | `test_stateful_skill_definition.py` 退出码与变异腿记录；夹具判定前后运行记录落 `test-evidence/` |
| SC-002 | final | `test_stateful_skill_attribute.py` 扫描 + 非法值夹具前后记录；三创作面指针解析清单 |
| SC-003 | final | `test_stateful_skill_notice.py`（静态）+ `test-evidence/stateful-notice-drill.md`（四象限演练） |
| SC-004 | final | mirror `--check` 输出、`regen-command-copies.py --check`、`test_stateful_skill_fresh_init.py`、形状门退出码 |
| SC-005 | supporting | 容器审计输出（C-092，基线 = 实现入口树，T002 冻结）；既有扫描器相对基线读数 |
| SC-006 | supporting | 边界/消歧指针解析清单；`test_stateful_skill_surfaces.py` 单一定义计数 + 种植逆样本 |
| SC-007 | supporting | 指针解析清单与死指针逆样本记录 |

## STR → Carriers

| String | 值 | 主载体 | 消费 |
|--------|----|--------|------|
| STR-001 | `shared/definitions/stateful-skill-definitions.md` | owner 页（新建）+ `.specify/shared/definitions/` 镜像 | C-001, C-063, C-083, C-084 |
| STR-002 | `STATE-SYNC: 当前技能有状态修改，需要进行同步` | owner 页提示节；standalone 块模板；测试钉住 | C-040, C-049, C-089 |
| STR-003 | `stateful` | frontmatter 键（owner 页语义） | C-008, C-020, C-089 |

## 交付面清单（工作包划分依据）

| 包 | 文件 | 动作 |
|----|------|------|
| WP-1 概念页 | `shared/definitions/stateful-skill-definitions.md` | 新建（owner 页，C-001…C-012） |
| WP-2 载体 | `shared/definitions/probe-definitions.md`（+1 handler +1 binding）；`probe-utils.py --action compile-embeds` 重编译 87 单元 | 编辑 + 再生成 |
| WP-3 创作面 | `skills/external/create-skills/SKILL.md`、`references/skill-anatomy.md`、`references/skill-creation-quality-checklist.md`、`references/creation-playbook.md`；`skills/external/improve-skills/SKILL.md`、`references/skill-quality-checklist.md`；`skills/external/merge-skills/SKILL.md`；`skills/internal/run-skills/SKILL.md` | 编辑（指针/清单/报告字段） |
| WP-4 模板与命令面 | `templates/skills-template.md`；`templates/commands/skills.md` + per-tool 副本再生成 | 编辑 + 再生成 |
| WP-5 分发 | `shared/definitions/framework-map.md`；镜像投影（sync-mirrors） | 编辑 + 投影 |
| WP-6 守卫 | `tests/contract/test_stateful_skill_{definition,attribute,notice,surfaces}.py`；`tests/integration/test_stateful_skill_fresh_init.py`；`tests/fixtures/stateful-skills/` | 新建 |
| WP-7 证据与演练 | `test-evidence/`（守卫前后、四象限演练、容器审计、指针清单） | 记录 |

## 本阶段披露裁决

1. **提示载体选择**（T-001）：注册表 1 个 agent-handler 行 + 1 个 binding 行 + 既有 `compile-embeds` 重编译（不新增 handler 种类/扫描器/gate）。
2. **路径纠偏**：`run-skills` 实为 `skills/internal/run-skills/SKILL.md`（brief 草稿的 `external/` 为笔误；requirements 证据锚一致）。
3. **重编译扇出披露**：注册表指纹变化波及全部 87 个编译单元的 banner；60 个技能面各增一行。全部机械再生成，MUST NOT 手改（C-081）。
4. **Feature 013 状态保持 `Implemented`**：plan 阶段不改变 Feature 状态；索引行与详情已由 clarify 记录绑定，本阶段在其上追加 plan 事实（Last Updated）。
5. **不新增 instructions 常驻节**（A-08 已裁决，plan 复核维持）：可达性由命令模板 + 三创作面 + 模板/清单 + framework-map 承载。
6. **`templates/skills-template.md` 保留手写 `## Feedback` 形式**：compile-embeds 会在技能注册后迁移为编译 Wrap-up；模板的 Feedback 节增加提示指针后，未编译技能与已编译技能互斥、不双发（C-045/C-047 的载体互斥推论）。该节编辑属 FR-008 载体链的模板面，不是第二份功能定义（计量单位排除路径指针）。