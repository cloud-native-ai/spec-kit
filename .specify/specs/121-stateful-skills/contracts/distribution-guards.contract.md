# Contract — Distribution & Guards（分发落地与零新增机制）

**Spec**: `requirements.md` FR-010 / FR-011 / FR-012 / FR-013 / SC-004 / SC-005 / SC-006 / SC-007
**Verification surfaces**: `tests/integration/test_stateful_skill_fresh_init.py`、既有 `tests/contract/test_mirror_parity_suite.py`、`tests/contract/test_stateful_skill_surfaces.py`。

## C-080 — Mirror pairs, byte-identical, no NEW drift

本特性改动的每个有镜像文件 MUST 与其 `.specify/` 副本逐字节一致。映射归引擎（`scripts/python/sync-mirrors.py:93-100`）：`shared/` → `.specify/shared/`（整树）、`skills/external/<name>/` → `.specify/skills/<name>/`（扁平）、`skills/internal/<name>/` → `.specify/skills/internal/<name>/`、`templates/` → `.specify/templates/`（排除 `commands`）。判据 = 相对基线「无新漂移」；基线 2026-12-04 六对全零（`test-evidence/plan-baseline.txt`），收口时 `sync-mirrors.py --check` MUST exit 0。

引用组: (FR-011)

## C-081 — Recompile fan-out is regenerated, not hand-authored

注册表变更后 MUST 运行 `python3 .specify/scripts/python/probe-utils.py --action compile-embeds`（写模式），再同步镜像；banner 指纹变化波及全部 87 个编译单元（60 个携带编译面的技能 + 27 个携带 `## Wrap-up` 的命令模板；全仓另有 1 个无最终小节的内部技能与 6 个无编译面的简单命令模板不在编译集内），全部为机械再生成，MUST NOT 手改任何 `## Wrap-up`。收口 `--check` zero drift。

引用组: (FR-011)

## C-082 — Command copies

`templates/commands/skills.md` 与其 banner 指纹变化后的全部命令模板 MUST 经 `scripts/python/regen-command-copies.py` 再生成；`--check` exit 0。全仓 33 个命令模板全部在再生成校验范围内（其中 27 个携带编译面、banner 变化；`skills.md` 另有指针变化）。`.specify/templates/commands/` 为退役镜像面，MUST NOT 产生或更新。

引用组: (FR-011)

## C-083 — framework-map registration row

`shared/definitions/framework-map.md` MUST 新增一行登记 [[STR-001]]：`Where` 列写 `.specify/shared/definitions/stateful-skill-definitions.md`，尾注 `(framework source: \`shared/definitions/\`)`，`Notes` 列一行说明其拥有的概念面；位置在既有 definitions 行之后。本特性 MUST NOT 新增 `.gitignore` 规则或新的交付面（FR-011）。

引用组: (FR-011)

## C-084 — Fresh-init fixture

fresh-init 夹具 MUST 证明安装副本携带 owner 页与模板/清单接线：经 `copy_local_templates`（`src/specify_cli/__init__.py:2441` 起）初始化临时项目后，`.specify/shared/definitions/stateful-skill-definitions.md` 存在，且与源按 init 的 `rewrite_paths` 投影后逐字节一致（投影为恒等时即与源逐字节一致）；`.specify/templates/skills-template.md` 含可选属性注释；`.specify/skills/create-skills/references/skill-anatomy.md` 含可选键指针；`.specify/skills/create-skills/references/skill-creation-quality-checklist.md` 含状态性检查项指针；`.specify/skills/improve-skills/references/skill-quality-checklist.md` 含状态性检查项指针。逆样本：从夹具树删除 owner 页 → 腿转红。

引用组: (FR-011)

## C-085 — Glossary proposal stays pointer-shaped

`.specify/glossary.md` 的 `Stateful Skill` 词条 MUST 保持 `origin=auto` / `status=proposed`、含义指针指向 [[STR-001]]；MUST NOT 复述闭集或默认值（默认读法唯一由 owner 页拥有）。本特性 MUST NOT 改写该词条的状态。

引用组: (FR-013)

## C-086 — Feature binding is recorded, status held

本特性绑定 Feature 013「Skills Command」：索引行 Last Updated 记录本阶段事实；Feature 013 状态保持 `Implemented`（宪法 VII 不回退，plan 阶段不落 `Implemented` 也不回退）；`requirements.md` 的 `Related Feature` 保持 013。MUST NOT 新建 Feature 行。

## C-087 — Guard inventory and inverse samples

五个守卫文件（`data-model.md` § Validation Rules）MUST 全部落盘；每条新检查 MUST 带逆样本。守卫 MUST 经 `scripts/bash/run-tests.sh` 运行；结果记入 `test-evidence/`。

引用组: (FR-010)

## C-088 — Attribute scan unit, mirror not double-judged

属性扫描单元 MUST 为 `skills/` + `.specify/skills/`，排除 `.specify/.tmp/`、`.specify/archive/` 与 worktree 副本（C-022）；镜像一致性由 C-080 单独承接。

引用组: (FR-010)

## C-089 — Literal pin and Shared Strings

守卫 MUST 从 `requirements.md` § Shared Strings 解析 `STR-001` / `STR-002` / `STR-003` 作为 guard copy，并断言 owner 页、注册表行、frontmatter 键与该解析值一致（值权威归各 STR 的 owner——`STR-002` 归 owner 页提示节，C-040；测试内复制字面量仅作为 guard copy，One Source of Truth 允许）。

引用组: (FR-010)

## C-090 — Pointer resolution

C-064 的清单 MUST 覆盖：owner 页全部外部指针、三创作面义务指针、`run-skills`、命令模板指针、两份质量清单 + anatomy + creation-playbook、framework-map 行、词汇表词条。死指针逆样本 MUST 成立。

引用组: (FR-010)

## C-091 — Second functional definition count = 0

按 owner 页 § Anchored Definition Counting Unit 计量，扫描域 `shared/`、`skills/`、`templates/` 内功能定义发生数 MUST = 0；排除清单逐项声明。种入一份锚定复制 → 红；删除 → 绿。

引用组: (FR-010)

## C-092 — Container audit: zero new mechanism

对 FR-012 封闭成员集逐项证明新增数 = 0——**成员集以 FR-012 为唯一枚举，本条款不复述其成员**。本条款只定义比较机制：比较单元 = 实现入口树与实现后树的 `git ls-tree -r --name-only` 逐路径差集。基线 = implement 入口的 `git rev-parse HEAD`（T002 执行时冻结为 `test-evidence/container-baseline-<entry-sha>.txt`；`311e9778e` 是 Phase 0 研究基线，不是容器审计基线）；实现后树 = 容器审计执行时刻（T031）的 HEAD 树，工作树若另有未提交变更，以 `git status --porcelain` 逐条披露后并入差集。派生 = 对差集中每条路径按 FR-012 成员的定义判定是否落入其任一成员类（定义 owner = `requirements.md` FR-012；判定程序由 `tests/contract/test_stateful_skill_surfaces.py` 实现，T008 落定）；允许差异集 = 空集；输出落 `test-evidence/`。本特性合法新增（owner 页、五个守卫、夹具、证据、spec 制品）MUST NOT 落入任何成员类。

引用组: (FR-012)
