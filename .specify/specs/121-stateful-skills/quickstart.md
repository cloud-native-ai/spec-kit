# Quickstart — Stateful Skills（有状态的技能）

**Spec**: `requirements.md` | **Plan**: `plan.md` | **Date**: 2026-12-04 | **Baseline**: `311e9778e`
执行前提：在仓库根执行；测试唯一入口 `scripts/bash/run-tests.sh`（本机需 `SPECKIT_PYTHON=/usr/local/bin/python3`，缺省 `python3` 无 pytest 时为 `no interpreter with pytest found`——2026-12-04 实测）。

## S-0 — 基线读数（本阶段已执行，非阻塞）

```bash
python3 scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
python3 .specify/scripts/python/probe-utils.py --action probes --validate
python3 .specify/scripts/python/probe-utils.py --action compile-embeds --check
```

**实测结果（2026-12-04，逐字落 `test-evidence/plan-baseline.txt`）**：镜像六对 byte-identical（templates 23 / skills/external 475 / skills/internal 140 / agents 20 / scripts 137 / shared 137，rc=0）；命令副本一致（rc=0）；`11 classes, 131 internal + 0 external objects`；`87 units, zero drift`。

## S-1 — 镜像无新漂移（route a：已执行）

```bash
python3 scripts/python/sync-mirrors.py --check
```

**基线实测**：rc=0，六对全 ok。**实现后期望**：仍 rc=0（判据是相对基线「无新漂移」）。

## S-2 — 编译面一致（route a：已执行）

```bash
python3 .specify/scripts/python/probe-utils.py --action compile-embeds --check
```

**基线实测**：`87 units, zero drift`，rc=0。**实现后期望**：仍 rc=0；每个携带 `## Wrap-up` 的技能面（基线 60 个）第 7 步（humanize 为第 8 步）为 `State Sync Notice — \`.specify/shared/definitions/stateful-skill-definitions.md\` § "State-Sync Notice at Execution End"`；`skills/internal/manage-anchor/SKILL.md` 无最终小节、不在编译面集合（C-047 第四格）。

## S-3 — 注册表与 handler 校验（route a：已执行）

```bash
python3 .specify/scripts/python/probe-utils.py --action probes --validate
python3 .specify/scripts/python/probe-utils.py --action handlers --validate
```

**基线实测**：`11 classes, 131 internal + 0 external objects`（rc=0）；`Handler binding valid: 12 handlers, 59 bindings`（rc=0，落 `test-evidence/plan-gates.txt`）。**实现后期望**：对象数仍 131；handler 13、bindings 60；`h-state-sync-notice` 行在场。

## S-4 — 属性与声明守卫（route b：实现后运行；将钉于 `tests/contract/test_stateful_skill_attribute.py`）

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_stateful_skill_attribute.py -q
```

**状态**：当前不可执行（守卫文件由本特性实现阶段创建）。**前提**：owner 页已落盘；扫描单元 = `skills/` + `.specify/skills/`（排除 `.specify/.tmp/`、`.specify/archive/`、worktree 副本）。**预期**：rc=0；`tests/fixtures/stateful-skills/` 夹具对承载正向成对腿（`stateful-skill` 声明与属性成对成立、`stateless-skill` 缺省不携带）；逆样本夹具（`stateful: maybe` / `stateful:` / 重复键 / `stateful: "true"` / 有声明无属性 / 有属性无声明 / 有状态缺 standalone 块）逐例转红后复原转绿。

## S-5 — owner 页结构守卫（route b：将钉于 `tests/contract/test_stateful_skill_definition.py`）

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_stateful_skill_definition.py -q
```

**状态**：当前不可执行。**前提**：`shared/definitions/stateful-skill-definitions.md` 按 `contracts/owner-page.contract.md` C-001…C-012 落盘。**预期**：rc=0；(a)–(h) 逐面变异腿转红、复原转绿。

## S-6 — 提示载体守卫（route b：将钉于 `tests/contract/test_stateful_skill_notice.py`）

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_stateful_skill_notice.py -q
```

**状态**：当前不可执行。**前提**：注册表两行 + 重编译已落；owner 页提示节含字面量与 standalone 块模板。**预期**：rc=0；字面量与 [[STR-002]] 一致；反向门与正向门字面量同在且方向相反；删字面量/删注册表行 → 红。

## S-7 — 感知面 / 指针 / 计量单位 / 容器审计（route b：将钉于 `tests/contract/test_stateful_skill_surfaces.py`）

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_stateful_skill_surfaces.py -q
```

**状态**：当前不可执行。**前提**：八成员义务指针与 framework-map 行已落；容器审计基线 = 实现入口树（T002 冻结的 `git rev-parse HEAD` 与 `test-evidence/container-baseline-<entry-sha>.txt`；`311e9778e` 是 Phase 0 研究基线，不是容器审计基线）。**预期**：rc=0；死指针与锚定复制逆样本转红；九类成员新增数 = 0。

## S-8 — fresh-init 与命令副本（route b：将钉于 `tests/integration/test_stateful_skill_fresh_init.py`；命令副本 route a 已执行）

```bash
python3 scripts/python/regen-command-copies.py --check
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_stateful_skill_fresh_init.py -q
```

**副本基线实测**：rc=0（`OK: all per-tool command copies match the source templates.`）。**fresh-init 状态**：当前不可执行；**前提**：init 经 `copy_local_templates` 安装 shared/templates/skills；**预期**：临时项目内 owner 页按 `rewrite_paths` 投影后逐字节一致、模板含可选属性注释、create-skills anatomy 含键指针、两份质量清单（create-skills / improve-skills）含状态性检查项指针；删除 owner 页 → 红。

## S-9 — 运行面执行演练（route b：实现阶段由 agent 执行并记录，非 pytest）

**剧本**：有状态夹具 ×（命中已声明写入点 / 未命中）+ 无状态夹具 ×（有状态样写入 / 无写入）。**预期**：仅「有状态 × 命中」剧本的 agent 上下文恰含一行 `STATE-SYNC: 当前技能有状态修改，需要进行同步`；其余三剧本零行。**记录**：`test-evidence/stateful-notice-drill.md`（四象限逐条含夹具路径、剧本、观测行）。**前提**：夹具位于 `tests/fixtures/stateful-skills/`；项目模式载体 = 编译面（已编译技能）或模板 Feedback 指针链（未编译技能，C-053），standalone 剧本用内联块；不新增传感器。

## S-10 — 清理（teardown，与 setup 同标准）

```bash
git status --porcelain
```

**本阶段实测**（已执行，逐字落 `test-evidence/plan-baseline.txt`）：工作树 = 本特性产物 + 两处既有脏文件（`.specify/trigger/index.json`、`.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt`，不提交不还原）。**实现后期望**：所有临时夹具与脚本产物使用 `tmp_path` / 既有 `.specify/.tmp/`（已 gitignore）；跑完守卫后 MUST 确认 `git status --porcelain` 不出现新增未跟踪的临时目录；`tests/fixtures/stateful-skills/` 为版本化夹具（非临时）例外。