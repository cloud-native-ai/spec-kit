# Quickstart — 137-file-spacetime-coordinate（File Space-Time Coordinate / 文件时空坐标）

**Feature**: `137-file-spacetime-coordinate` → Feature 137 File Space-Time Coordinate（文件时空坐标）
**Date**: 2026-12-23 · 命令以 worktree 根为相对基准。

九个场景：S-1 已执行的 plan 阶段只读基线；S-2…S-7 在 implement 后可用（逐例声明前提与 route (b) 钉住守卫/条款）；S-8 plan 阶段门与证据复算（本阶段已执行，实测输出见 `test-evidence/plan-gates.txt`）；S-9 teardown 与临时物边界。

## S-1 — plan 阶段已执行的只读基线（2026-12-23 实测）

```bash
python3 scripts/python/sync-mirrors.py --check
```

实测：rc 0；`templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 146 / shared 152 files byte-identical`，6 条 projection ok。

```bash
python3 scripts/python/regen-command-copies.py --check
```

实测：rc 0；`OK: all per-tool command copies match the source templates.`

```bash
python3 .specify/scripts/python/validate-requirements.py .specify/specs/137-file-spacetime-coordinate/requirements.md
```

实测：rc 0；`status: ok`，7 项结构检查 pass，`scanned: 407 lines, 32 definition rows, 8 shared strings`，`0 error(s), 0 warning(s)`。

```bash
python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:137-file-spacetime-coordinate"
```

实测：rc 0；`flow_class: execution` / `flow_type: -` / `source: declaration` / `marker: null` / `basis: null` / `neutral: false`。

**前提**：四条命令均为只读；plan 阶段实际运行，validate-requirements / flow-class 读数记于 `test-evidence/plan-gates.txt`，sync-mirrors / regen-command-copies 与文件测量记于 `test-evidence/plan-measurements.txt`。**Teardown**：无写入，无需清理。

## S-2 — 规范形态 parse / format 与 last-`@` / 零转义（implement 后可用；逐例声明前提）

**按例声明（route (b)）**：本场景命令调用更新后的 `scripts/python/path-time-positioning.py`（[[STR-003]]）；该文件在 implement 阶段才更新，plan 阶段**未执行**，不宣称其运行时输出。每个命令与实现后预期均由 `tests/contract/test_path_time_positioning_grammar.py` 钉住（契约 `contracts/coordinate-grammar.contract.md` C-01、C-02、C-03、C-08、C-09；输出 schema 见 `contracts/engine-interface.contract.md` C-21、C-22）。
**前提（每条共享）**：(1) 引擎 [[STR-003]] 与事实 [[STR-002]] 已按契约更新并经 `scripts/python/declaration_reader.py` 可读；(2) `<full40>` 为真实 40 位小写十六进制提交 ID（SHA-1 夹具仓库）；(3) 输出为 `--format json` 单行对象，键序固定、`ensure_ascii=False`；(4) 夹具在 pytest `tmp_path` 或 `.specify/.tmp/` 隔离目录；(5) `parse`/`format` 不访问仓库（不传 `--repo`）。

```bash
python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://src/app.py@<full40>" --format json
```

实现后预期（C-01/C-02/C-21）：rc 0；JSON 为 `{"schema_version":1,"action":"parse","locator":"file://src/app.py@<full40>","filepath":"src/app.py","hash":"<full40>","input_category":"full-commit"}`；不含 `result` 字段。

```bash
python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://user@host/file.py@<full40>" --format json
```

实现后预期（C-02/C-03）：rc 0；`filepath` 为 `user@host/file.py`（按最后一个 `@` 切分），`hash` 为 `<full40>`。

```bash
python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://a#b%c.md@<full40>" --format json
```

实现后预期（C-03/C-05）：rc 0；`filepath` 为 `a#b%c.md` 原样字面（`#` 与 `%` 均为字面字符，不构成 selector、不做 `%25`/`%23` 解码）。

```bash
python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"filepath":"a#b%c.md","hash":"<full40>"}' --format json
```

实现后预期（C-08/C-09/C-22）：rc 0；JSON 为 `{"schema_version":1,"action":"format","locator":"file://a#b%c.md@<full40>"}`；满足 `parse(format(x)) == x` 与 `format(parse(s))` 规范往返。

## S-3 — selector / 旧格式 / format 拒绝与结构化畸形分区（implement 后可用；逐例声明前提）

**按例声明（route (b)）**：均由 `tests/contract/test_path_time_positioning_grammar.py` 与 `tests/contract/test_path_time_positioning_engine.py` 钉住（契约 C-04、C-05、C-06、C-08、C-10、C-11、C-18、C-19、C-20、C-25、C-26；旧格式/selector 拒绝另见 C-48）。
**前提（每条共享）**：同 S-2 的 (1)(3)(4)(5)；`<full40>` 同 S-2。

```bash
python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://src/app.py@<full40>#line=3" --format json
```

实现后预期（C-05/C-06/C-25）：rc 1；JSON `result` 为 `invalid-locator`，`message` 为 `selector is not part of a file coordinate`；不解析锚点。

```bash
python3 scripts/python/path-time-positioning.py --action parse \
  --locator "<full40>:src/app.py" --format json
```

实现后预期（C-01/C-06/C-25）：rc 1；JSON `result` 为 `invalid-locator`，`message` 为 `missing scheme prefix 'file://'`；旧格式不静默兼容。

```bash
python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://src/app.py@<full40>[#<selector>]" --format json
```

实现后预期（C-05/C-06/C-25）：rc 1；`result` 为 `invalid-locator`，`message` 为 `selector is not part of a file coordinate`。

```bash
python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"filepath":"src/app.py","hash":"HEAD"}' --format json
```

实现后预期（C-08/C-25）：rc 1；`result` 为 `invalid-locator`，`message` 为 `non-canonical temporal component`（`format` 只接受完整小写 40/64 位 hex）。

```bash
python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"filepath":"/abs/app.py","hash":"<full40>"}' --format json
```

实现后预期（C-04/C-08/C-25）：rc 1；`result` 为 `unsafe-path`，`message` 为 `absolute path`。

```bash
python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"filepath":"src/app.py","hash":"<full40>","content_identity":"<full40>"}' --format json
```

实现后预期（C-10/C-20/C-25）：rc 2；stderr 为 `path-time-positioning: malformed structured input: unknown key 'content_identity'`；stdout 为空、无结果类别标签。

```bash
python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://src/app.py@<full40>" --repo . --format json
```

实现后预期（C-18/C-19）：rc 2；stderr 为 `path-time-positioning: option --repo is not allowed for action parse`；stdout 为空。

## S-4 — resolve 归一化、blob、仓库上下文与工作区观察（implement 后可用；逐例声明前提与 teardown）

**按例声明（route (b)）**：由 `tests/contract/test_path_time_positioning_engine.py::test_workspace_observation_four_values`、`test_explicit_repo_nested_worktree_bare_shallow`、`test_subdir_repo_rejected_as_not_a_git_repo`、`test_json_and_text_output_schemas` 钉住（契约 C-12、C-13、C-14、C-15、C-16、C-23、C-25、C-35）。
**前提（每条共享）**：(1) 引擎/fact 已更新；(2) 临时夹具仓库位于 `.specify/.tmp/qs-137-resolve/repo`（被 `.gitignore` 覆盖的 sanctioned temp root；`git init` 后至少一次提交）；(3) 宿主 `git` CLI 可用且不联网、不 fetch；(4) `<full>` 从夹具仓库 `git rev-parse HEAD` 取得为 40 位小写 hex；(5) 输出 `--format json` 单行、固定键序。

```bash
mkdir -p .specify/.tmp/qs-137-resolve && git init -q .specify/.tmp/qs-137-resolve/repo
git -C .specify/.tmp/qs-137-resolve/repo config user.email qs@example.invalid
git -C .specify/.tmp/qs-137-resolve/repo config user.name qs
mkdir -p .specify/.tmp/qs-137-resolve/repo/src && printf 'alpha\n' > .specify/.tmp/qs-137-resolve/repo/src/app.py
git -C .specify/.tmp/qs-137-resolve/repo add src/app.py
git -C .specify/.tmp/qs-137-resolve/repo commit -q -m init
FULL=$(git -C .specify/.tmp/qs-137-resolve/repo rev-parse HEAD)
python3 scripts/python/path-time-positioning.py --action resolve \
  --locator "file://src/app.py@HEAD" --repo .specify/.tmp/qs-137-resolve/repo --format json
```

实现后预期（C-12/C-16/C-23）：rc 0；JSON 含 `schema_version:1`、`action:"resolve"`、`result:"resolved"`、`input_form:"text"`、`locator:"file://src/app.py@HEAD"`、`filepath:"src/app.py"`、`hash:"HEAD"`、`commit:FULL`（归一化完整小写）、`blob:<blob-oid>`、`workspace_observation:"clean"`、`input_category:"mutable-ref"`；无 `anchor`/`content_identity` 键。

```bash
printf 'changed\n' > .specify/.tmp/qs-137-resolve/repo/src/app.py
python3 scripts/python/path-time-positioning.py --action resolve \
  --locator "file://src/app.py@HEAD" --repo .specify/.tmp/qs-137-resolve/repo --format json
```

实现后预期（C-16）：rc 0；同一 `commit`/`blob`（解析只读提交树，不读工作树冒充），`workspace_observation:"dirty"`。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --locator "file://src/app.py@${FULL}" --repo .specify/.tmp/qs-137-resolve/repo --format json
```

实现后预期（C-12/C-16）：rc 0；`input_category:"full-commit"`，`workspace_observation:"not-applicable"`（不可变提交输入不计算工作区观察）。

```bash
python3 scripts/python/path-time-positioning.py --action resolve \
  --locator "file://src/app.py@${FULL}" --repo .specify/.tmp/qs-137-resolve/repo/src --format json
```

实现后预期（C-14/C-35）：rc 2；结果信封 `{schema_version:1, action:"resolve", result:"not-a-git-repo", message:"repository path is not a git repository"}`（子目录不是工作树根）。

```bash
rm -rf .specify/.tmp/qs-137-resolve
```

**Teardown**：删除本场景夹具目录 `.specify/.tmp/qs-137-resolve`（测试与手动演练同标准执行；该路径位于 `.specify/.tmp/`，已被忽略）。**前提复算**：重现本场景前先确认 `.specify/.tmp/` 存在且被忽略（`git check-ignore .specify/.tmp/qs-137-resolve` 应为 ignored）。

## S-5 — check 批量、重复项与空输入（implement 后可用；逐例声明前提与 teardown）

**按例声明（route (b)）**：由 `tests/contract/test_path_time_positioning_engine.py::test_batch_ordering_duplicates_and_empty_input`、`test_exit_codes_and_priority` 钉住（契约 C-24、C-26、C-27、C-28、C-29）。
**前提（每条共享）**：(1) 同 S-4 前提 (1)(3)(4)(5)；(2) 夹具仓库在 `.specify/.tmp/qs-137-check/repo`，含 `src/app.py` 且已提交，`FULL` 为其 HEAD。

```bash
mkdir -p .specify/.tmp/qs-137-check && git init -q .specify/.tmp/qs-137-check/repo
git -C .specify/.tmp/qs-137-check/repo config user.email qs@example.invalid
git -C .specify/.tmp/qs-137-check/repo config user.name qs
mkdir -p .specify/.tmp/qs-137-check/repo/src && printf 'alpha\n' > .specify/.tmp/qs-137-check/repo/src/app.py
git -C .specify/.tmp/qs-137-check/repo add src/app.py
git -C .specify/.tmp/qs-137-check/repo commit -q -m init
FULL=$(git -C .specify/.tmp/qs-137-check/repo rev-parse HEAD)
python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/qs-137-check/repo \
  --locator "file://src/app.py@${FULL}" --locator "${FULL}:src/app.py" --format json
```

实现后预期（C-24/C-27/C-29）：rc 1；`results` 按输入序 2 项：`index 0` 为 `resolved`（`filepath:"src/app.py"`、`hash:FULL`、`commit:FULL`、`blob:<oid>`、`workspace_observation:"not-applicable"`、`input_category:"full-commit"`），`index 1` 为 `invalid-locator`（`message:"missing scheme prefix 'file://'"`）；`summary` 为 `{total:2, resolved:1, failed:1}`。

```bash
python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/qs-137-check/repo \
  --locator "file://src/app.py@${FULL}" --locator "file://src/app.py@${FULL}" --format json
```

实现后预期（C-29）：rc 0；`results` 两项都 `resolved`（重复项各自独立、不去重），`summary` 为 `{total:2, resolved:2, failed:0}`。

```bash
python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/qs-137-check/repo --format json
```

实现后预期（C-18/C-27）：rc 2；stderr 为 `path-time-positioning: check requires at least one --locator`；stdout 为空、无 `resolved`。

```bash
rm -rf .specify/.tmp/qs-137-check
```

**Teardown**：删除 `.specify/.tmp/qs-137-check`（已忽略临时根）。

## S-6 — 声明事实、contract 122 行与三层启动校验（层 A1 CLI 用法选项域 / 层 A2 schema 与协议标量 / 层 B 运行时词表；implement 后可用；逐例声明前提）

**按例声明（route (b)）**：由 `tests/contract/test_path_time_positioning_declarations.py` 钉住（契约 C-30、C-38、C-39、C-40）。
**前提**：事实 [[STR-002]] 已按 6 键 `statement` / 2 键 `canonical_form_tokens` 更新；`contract.yaml` 保持 122 行；`declaration_reader.py` 读取引擎所属仓库（此处 `--repo .` 为 worktree 根）。

```bash
python3 .specify/scripts/python/declaration_reader.py --action get \
  --fact path-time-positioning --repo .
```

实现后预期（C-38）：rc 0；返回对象的 `body.statement` 键恰为 `actions`、`time_input_categories`、`result_categories`、`workspace_observations`、`canonical_form_tokens`、`exit_codes`；`result_categories` 恰 9 值；`canonical_form_tokens` 恰 2 键 `scheme_prefix:"file://"` 与 `filepath_hash_separator:"@"`；无 `anchor_kinds`。

```bash
wc -l shared/declarations/contract.yaml
```

实现后预期（C-39）：输出 `122 shared/declarations/contract.yaml`（行数不变；第 122 行仍为 `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`）。

## S-7 — 接线、glossary、framework-map 与镜像（implement 后可用；逐例声明前提）

**按例声明（route (b)）**：由 `tests/contract/test_path_time_positioning_wiring.py` 与 `tests/integration/test_path_time_positioning_init.py` 钉住（契约 C-40、C-45、C-46、C-47、C-51）。
**前提**：框架源先改，再由 `sync-mirrors.py` 投影镜像；16 个既有接线源保持原样；`templates/commands/` 不改。

```bash
python3 scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
```

实现后预期（C-51）：两条均 rc 0；相对编辑前基线（S-1 读数）无 NEW drift；`shared/` 与 `.specify/shared/`、`scripts/` 与 `.specify/scripts/` 逐字节一致；per-tool 副本未变化。

```bash
grep -n '文件时空坐标(File Space-Time Coordinate)' shared/definitions/path-time-positioning-definitions.md .specify/glossary.md
```

实现后预期（C-42/C-45）：owner 与 glossary 均命中 [[STR-007]]；glossary 仍为既有单条词条（无第二冲突词条）。

```bash
grep -n 'path-time-positioning' shared/definitions/framework-map.md
```

实现后预期（C-46）：3 行（owner/fact/engine）仍为三列登记行且描述已更新为 [[STR-007]] 与 `file://<filepath>@<hash>`；路径可解析。

## S-8 — plan 阶段门与证据复算（本阶段已执行，实测输出见 `test-evidence/plan-gates.txt`）

```bash
python3 .specify/scripts/python/validate-requirements.py .specify/specs/137-file-spacetime-coordinate/requirements.md
python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/137-file-spacetime-coordinate --repo .
python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/137-file-spacetime-coordinate
python3 .specify/scripts/python/clause_extract.py .specify/specs/137-file-spacetime-coordinate/contracts/*.contract.md
python3 scripts/python/sync-mirrors.py --check
python3 skills/external/sdd-loop-driver/scripts/overlap-check.py --spec-dir .specify/specs/137-file-spacetime-coordinate --repo . --json-out .specify/specs/137-file-spacetime-coordinate/test-evidence/overlap-plan.json
python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:137-file-spacetime-coordinate"
```

实测读数：见 `test-evidence/plan-gates.txt`（本阶段执行并记录 exit code 与完整输出；all blocking errors 0；advisory 仅为计划交付路径/示例路径）。**前提**：全部只读命令，不写工作树（`--json-out` 仅写规格子树证据）；`plan.jsonl` 记 E3 `not-run-docs-only`。**Teardown**：无额外临时物。

## S-9 — Teardown 与临时物边界

- 本 plan 阶段为 docs-only：不创建临时仓库、不运行测试套件/`--full`；唯一写入均在 `.specify/specs/137-file-spacetime-coordinate/`（plan 设计产物与 `test-evidence/plan-*` 证据）、`.specify/features.md`、`.specify/features/137-file-spacetime-coordinate.md` 与 wrap-up 记录路径。
- implement 后各场景的临时夹具 MUST 位于 `.specify/.tmp/`（sanctioned temp root，已被忽略），并在各自场景末尾用 `rm -rf` 清理（S-4、S-5 已给出）。
- 历史只读边界：`.specify/specs/135-path-time-positioning/` 与 `.specify/specs/136-sdd-loop-efficiency/` 不被任何场景读写；135/136 两载体状态不动。
