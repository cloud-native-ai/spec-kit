# Quickstart — 135-path-time-positioning（Path-Time Positioning / 文件路径的时空定位）

**Feature**: `135-path-time-positioning` → Feature 135 Path-Time Positioning（文件路径的时空定位）
**Date**: 2026-12-22 · 命令以仓库根（worktree）为相对基准。

九个场景：S-1 已执行的 plan 阶段只读基线；S-2…S-7 implement 后可用（逐例声明前提与 route (b) 钉住守卫）；S-8 plan 阶段门与证据复算（本阶段执行，实测输出落入 `test-evidence/plan-gates.txt`）；S-9 teardown 与临时物边界。

## S-1 — plan 阶段已执行的只读基线（2026-12-22 实测）

```bash
python3 scripts/python/sync-mirrors.py --check
```

实测：rc 0；templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 145 / shared 150 files byte-identical；6 条 projection ok。

```bash
python3 scripts/python/regen-command-copies.py --check
```

实测：rc 0；`OK: all per-tool command copies match the source templates.`

```bash
python3 .specify/scripts/python/validate-requirements.py .specify/specs/135-path-time-positioning/requirements.md
```

实测：rc 0；`status: ok`，`scanned: 462 lines, 33 definition rows, 6 shared strings`，0 error / 0 warning。

```bash
python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:135-path-time-positioning" --repo .
```

实测：rc 0；`flow_class: execution` / `flow_type: -` / `source: declaration`。

**前提**：四条命令均为只读；plan 阶段实际运行，读数见 `test-evidence/plan-gates.txt` / `test-evidence/plan-measurements.txt`。**Teardown**：无写入，无需清理。

## S-2 — 规范形态 parse / format（implement 后可用；逐例声明前提）

**按例声明**：本场景命令调用 `scripts/python/path-time-positioning.py`（[[STR-003]]），该文件在 implement 阶段才创建；plan 阶段未执行，不宣称其输出。每条命令由 route (b) 钉住：`tests/contract/test_path_time_positioning_grammar.py`（契约 `grammar-and-anchors.contract.md` C-16、C-17、C-22、C-26、C-27）。
**前提**（每条共享）：(1) 引擎 `scripts/python/path-time-positioning.py` 与事实 [[STR-002]] 已按契约落位并经 `scripts/python/declaration_reader.py` 可读；(2) `<full40>` 为真实存在的 40 位小写十六进制提交 ID（在 SHA-1 夹具仓库中）；(3) 输出为 `--format json` 单行对象，键序固定；(4) 夹具位于 pytest `tmp_path` 或 `.specify/.tmp/` 下隔离目录。

```bash
python3 scripts/python/path-time-positioning.py --action parse \
  --locator "<full40>:src/app.py#line=3" --format json
```

实现后预期（由 C-16/C-17/C-26 钉住）：rc 0；JSON 含 `schema_version: 1`、`action: "parse"`、`locator`、`temporal_input: "<full40>"`、`input_category: "full-commit"`、`path: "src/app.py"`、`anchor: {"kind":"line","value":"3"}`；不访问仓库。

```bash
python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"temporal":"<full40>","path":"src/app.py","anchor":{"kind":"line","value":"3"}}' \
  --format json
```

实现后预期（由 C-27 钉住）：rc 0；JSON 为 `{"schema_version":1,"action":"format","locator":"<full40>:src/app.py#line=3"}`；满足 `parse(format(x)) == x`。

```bash
python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"temporal":"HEAD","path":"src/app.py"}' --format json
```

实现后预期（由 C-27 钉住）：rc 1；`result: "invalid-locator"`；`message: "non-canonical temporal component"`（`format` 拒绝可变 ref，不静默升级）。

**Teardown**：以上仅只读调用；若手动探针落临时夹具，置于 `.specify/.tmp/` 下并在本场景结束删除（pytest 夹具由 `tmp_path` 自动清理）。

## S-3 — resolve 成功与封闭失败类别（implement 后可用；逐例声明前提）

**按例声明**：下列调用依赖 implement 交付的引擎与夹具仓库；plan 阶段未执行。Route (b)：`tests/contract/test_path_time_positioning_engine.py`（C-28、C-30、C-31、C-33）。
**前提**：(1) `<fixture>` 为显式传入的临时 Git 仓库（`git init` + 至少一个提交，含 `src/app.py`）；(2) `<commit>` 为该仓库中真实完整 40 位小写提交 ID；(3) 引擎只读对象库，不读工作树/索引作为解析来源；(4) 命令在仓库根运行，`--repo` 指向绝对/相对夹具路径。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --repo <fixture> --locator "<commit>:src/app.py" --format json
```

实现后预期（由 C-28/C-30 钉住）：rc 0；`result: "resolved"`；包含 `commit`（归一化完整 ID）、`input_category: "full-commit"`、`path: "src/app.py"`、`blob`（40 位 blob ID）、`anchor: null`、`workspace_observation: "not-applicable"`。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --repo <fixture> --locator "<commit>:src/missing.py" --format json
```

实现后预期（由 C-30/C-31 钉住）：rc 1；`result: "path-absent"`；`message: "path absent from commit tree"`；不伪造 `resolved`。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --repo <fixture> --locator "HEAD~1:src/app.py" --format json
```

实现后预期（由 C-19/C-30 钉住）：rc 1；`result: "invalid-locator"`；`message: "unsupported temporal expression"`（相对表达式不属封闭时间值域）。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --repo <non-git-dir> --locator "<commit>:src/app.py" --format json
```

实现后预期（由 C-33/C-46 钉住）：rc 2；`result: "not-a-git-repo"`；`message: "repository path is not a git repository"`；无逐项 `resolved`。

**Teardown**：临时夹具（`tmp_path` / `.specify/.tmp/`）在测试结束或手动演练后删除；不改主仓工作树。

## S-4 — 工作区观察四值（implement 后可用；逐例声明前提）

**按例声明**：plan 阶段未执行；route (b)：`tests/contract/test_path_time_positioning_engine.py`（C-32）。
**前提**：(1) `<fixture>` 有工作树、一个提交、当前 `HEAD` 指向含 `src/app.py` 的提交；(2) 以可变 ref（`HEAD` 或 branch）为时间组件；(3) `clean` 夹具工作树字节等于 blob 且索引同 blob ID；`dirty` 夹具有未暂存/已暂存/未跟踪差异；`absent` 夹具在另一 worktree/克隆中移除该路径或使用稀疏检出；(4) 不可变完整 ID 输入仅用于观察 `not-applicable`。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --repo <fixture-clean> --locator "HEAD:src/app.py" --format json
```

实现后预期（由 C-32 钉住）：rc 0；`result: "resolved"`；`workspace_observation: "clean"`；`input_category: "mutable-ref"`；`commit` 为 HEAD 的完整 ID。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --repo <fixture-dirty> --locator "HEAD:src/app.py" --format json
```

实现后预期：rc 0；`workspace_observation: "dirty"`（解析结果仍来自提交对象 blob，不以未提交内容冒充）。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --repo <fixture-absent> --locator "HEAD:src/app.py" --format json
```

实现后预期：rc 0；`workspace_observation: "absent"`。

**Teardown**：夹具仓库与 worktree 均在 `tmp_path` 或 `.specify/.tmp/` 下创建并删除；不触碰主仓索引/refs。

## S-5 — check 批量、重复项与空输入（implement 后可用；逐例声明前提）

**按例声明**：plan 阶段未执行；route (b)：`tests/contract/test_path_time_positioning_engine.py`（C-29、C-31、C-40）。
**前提**：(1) `<fixture>` 为显式 Git 夹具仓库；(2) 至少一条合法定位符与一条失败定位符；(3) 重复定位符用于验证不合并、不去重；(4) 空输入集合命令不含任何 `--locator`。

```bash
python3 scripts/python/path-time-positioning.py --action check \
  --repo <fixture> --locator "<commit>:src/app.py" --locator "<commit>:src/app.py" --format json
```

实现后预期（由 C-29/C-40 钉住）：rc 0；`results` 按输入顺序 2 项，`index` 为 0 与 1，二者各自独立 `resolved`；`summary: {"total":2,"resolved":2,"failed":0}`。

```bash
python3 scripts/python/path-time-positioning.py --action check \
  --repo <fixture> --format json
```

实现后预期（由 C-29/C-31 钉住）：rc 2；stderr 诊断含 `check requires at least one --locator`；stdout 无 `resolved`。

**Teardown**：只读调用；夹具随测试/临时目录清理。

## S-6 — 事实读取与声明层（implement 后可用；逐例声明前提）

**按例声明**：事实 [[STR-002]] 与登记行在 implement 阶段落位；plan 阶段未执行该命令。Route (b)：`tests/contract/test_path_time_positioning_declarations.py`（C-49）。
**前提**：`shared/declarations/facts/path-time-positioning.yaml` 已落盘并在 `shared/declarations/contract.yaml` 末尾登记，镜像已生成。

```bash
python3 .specify/scripts/python/declaration_reader.py --action get --fact path-time-positioning --repo .
```

实现后预期（由 C-49 钉住）：rc 0；`statement` 含 `actions`（4）、`anchor_kinds`（3）、`time_input_categories`（3）、`result_categories`（11）、`workspace_observations`（4）、`canonical_form_tokens`（6 键）、`exit_codes`（3 键）；`consumers` 含引擎与守卫测试路径；`former_carriers: []`。

**Teardown**：只读；无写入。

## S-7 — 接线、镜像与分发（implement 后可用；逐例声明前提）

**按例声明**：下列检查在 implement 改动落地后才成立；plan 阶段只测编辑前基线（S-1）。Route (b)：`tests/contract/test_path_time_positioning_wiring.py` 与 `tests/integration/test_path_time_positioning_init.py`（C-50…C-56）。
**前提**：(1) 16 个接线源文件按 C-51…C-53 增补指针句且未新增 H2；(2) `shared/`、`scripts/`、`templates/`、`skills/` 镜像与 per-tool 副本已由既有生成器投射；(3) `framework-map.md` 3 行已登记。

```bash
python3 scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
```

实现后预期（由 C-56 钉住）：两命令 rc 0；本 spec 触达的镜像对与命令副本无新增漂移。

```bash
grep -n "path-time-positioning" shared/definitions/framework-map.md
```

实现后预期（由 C-50 钉住）：恰 3 行命中（owner 文档、事实、引擎），每行三列（4 个 `|`）且路径可解析、客户端中性。

**Teardown**：只读；无写入。

## S-8 — plan 阶段门与证据复算（本阶段已执行，实测输出见 `test-evidence/plan-gates.txt`）

```bash
python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py \
  --spec-dir .specify/specs/135-path-time-positioning --stage plan --repo .
```

```bash
python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/135-path-time-positioning
```

```bash
python3 scripts/python/clause_extract.py .specify/specs/135-path-time-positioning/contracts/*.contract.md
```

```bash
python3 skills/external/sdd-loop-driver/scripts/overlap-check.py \
  --spec-dir .specify/specs/135-path-time-positioning --repo . \
  --json-out .specify/specs/135-path-time-positioning/test-evidence/overlap-plan.json
```

```bash
python3 .specify/scripts/python/validate-requirements.py .specify/specs/135-path-time-positioning/requirements.md
```

**前提**：以上命令在 plan 阶段产物落盘后实际执行；本项目 post-generation 规则要求实测输出记录在 `test-evidence/plan-gates.txt`（含各命令 rc 与原文），`plan.md`/本文件不预写结果计数。**Teardown**：只读；`overlap-plan.json` 落 `test-evidence/`。

## S-9 — Teardown 与临时物边界

- 本阶段所有只读探针/临时输出仅落 `.specify/.tmp/`（已被 `.specify/.gitignore` 匹配），完成时清理；不写主仓、不改状态脊、不触碰 `.specify/trigger/index.json`。
- 测试夹具（S-2…S-7）位于 pytest `tmp_path` 或测试自建临时目录，结束后删除，不进入版本控制。
- 引擎只读零写盘（含无 `__pycache__`/缓存/锁/临时文件），因此引擎调用本身无需 teardown。
