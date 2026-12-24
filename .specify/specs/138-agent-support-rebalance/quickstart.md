# Quickstart — 138-agent-support-rebalance（Agent Support Set Rebalance / 代理支持集再平衡）

**Feature**: 138-agent-support-rebalance → Feature 138 Agent Support Rebalance（代理支持集再平衡）
**Date**: 2026-12-24
**用途**: 实现完成后可复跑的真实命令场景。**Post-Generation Quality Gate 约定**：每个场景显式声明执行路线与前提——
- **route (a)**：本 plan 阶段已真实执行并记录输出（见 `test-evidence/plan-gates.txt` / `plan-measurements.txt`）；
- **route (b)**：实现尚未落地，本场景由具名契约测试钉住（实现阶段落盘并跑绿）；每个 route (b) 示例逐条列出它依赖的前提（声称的 flags、ID、计数、路径或工具行为），供 `/speckit.tasks` 与 `/speckit.implement` 重测而不盲信。
**临时根**：全部临时项目使用 sanctioned `.specify/.tmp/qs-138-*`（已由 `.specify/.gitignore` 覆盖；首次写入前以 `git check-ignore` 核对）；场景结束统一按 S-10 teardown 清理。
**前提（所有 route (b) 示例通用）**：本 worktree 实现已完成并安装/可导入（`PYTHONPATH=src` 或 `specify` CLI）；`scripts/bash/run-tests.sh` 可运行；不联网；不写主仓/状态脊/历史档案。若任一前提不成立，对应示例不可执行，按异常上报而非猜测。

## S-1 — Plan 阶段只读基线（route (a)，已执行）

**前提**：当前 worktree 处于 plan 阶段起点；`requirements.md` 已由 clarify 落盘（387 行 / 33 definition rows / 12 shared strings）；`flow-class` 声明为 execution。

```bash
python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:138-agent-support-rebalance"
python3 .specify/scripts/python/validate-requirements.py .specify/specs/138-agent-support-rebalance/requirements.md
python3 .specify/scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
```

**期望（实测读数，记录于 `test-evidence/plan-gates.txt` / `plan-measurements.txt`）**：
- flow-class：`unit_id: spec:138-agent-support-rebalance`、`flow_class: execution`、`flow_type: -`、`source: declaration`、`marker: null`、rc 0；
- validate-requirements：`status: ok`、7 checks pass、`0 error(s), 0 warning(s)`、`scanned: 387 lines, 33 definition rows, 12 shared strings`、rc 0；
- sync-mirrors：rc 0（`shared/ == .specify/shared/ (153 files, byte-identical)`，templates/skills/agents/scripts 各对 ok，6 projection ok）；
- regen-command-copies：`OK: all per-tool command copies match the source templates.`、rc 0。
**Teardown**：无（只读）。

## S-2 — 六键 `specify init --ai <key>`（route (b)）

**前提**（逐条）：(1) 实现后 `specify` CLI 可执行或 `PYTHONPATH=src` 可导入；(2) `.specify/.tmp/qs-138-init-<key>` 不存在或为空；(3) 使用 `--no-git --ignore-agent-tools` 避开宿主 git/CLI 检查差异；(4) `requires_cli=False` 的 key（`deepseek-harness`/`qoder`/`qoder-ide`）跳过 CLI 检查，`requires_cli=True` 的 key 在 `--ignore-agent-tools` 下也跳过。

```bash
for key in codex qodercli deepseek-harness hermes qoder qoder-ide; do
  rm -rf ".specify/.tmp/qs-138-init-$key"
  specify init ".specify/.tmp/qs-138-init-$key" --ai "$key" --no-git --ignore-agent-tools
done
ls .specify/.tmp/qs-138-init-qodercli/.qoder/commands | head
ls .specify/.tmp/qs-138-init-deepseek-harness/.dsh/skills | head
test -f .specify/.tmp/qs-138-init-deepseek-harness/.dsh/skills/speckit-plan/SKILL.md && echo DSH_BUNDLE_OK
test -d .specify/.tmp/qs-138-init-deepseek-harness/.dsh/skills && test ! -L .specify/.tmp/qs-138-init-deepseek-harness/.dsh/skills && echo DSH_SKILLS_REAL_DIR
for p in .specify/.tmp/qs-138-init-codex/.codex/skills .specify/.tmp/qs-138-init-hermes/.hermes/skills .specify/.tmp/qs-138-init-qodercli/.qoder/skills .specify/.tmp/qs-138-init-qoder/.qoder/skills .specify/.tmp/qs-138-init-qoder-ide/.qoder/skills; do test -L "$p" && echo "SKILLS_LINK $p"; done
```

**期望**（route (b) 钉住于 `tests/contract/test_agent_support_set_contract.py`、`tests/contract/test_skills_symlink_regression.py` 与 `tests/contract/test_deepseek_harness_contract.py`）：六条 init 均退出 0；每个 key 的 folder 被创建（`.codex/`、`.qoder/`、`.dsh/`、`.hermes/`）；平文件 key 生成 `speckit.<stem>.md` 命令（Qoder 副本带 `description` frontmatter），`deepseek-harness` 生成 `.dsh/skills/speckit-<stem>/SKILL.md` 33 个目录包且 `.dsh/commands`/`.dshignore` symlink 不存在、`.dsh/skills` 为真实目录非 symlink；`qoder`/`qoder-ide` 共享 `.qoder/commands` 与 `.qoder/skills` 链接；`codex`/`hermes`/`qodercli`/`qoder`/`qoder-ide` 创建 `.codex/skills`/`.hermes/skills`/`.qoder/skills` 目录链接（由 CLI `copy_local_templates`/`ensure_specify_symlink` 按 `_SKILLS_SYMLINK_ASSISTANTS` 创建，见 C-09/R-12），`deepseek-harness` 不创建 skills 链接。
**Teardown**：`rm -rf .specify/.tmp/qs-138-init-*`（S-10）。

## S-3 — 移除/未知 key 写入前拒绝（route (b)）

**前提**：(1) 实现后 CLI；(2) 目标目录不存在或 `--here` 工作目录仅含普通文件；(3) 对每个无效值断言目标目录**不存在**（或工作目录文件快照不变）；(4) `--ignore-agent-tools` 不改变 key 校验。

```bash
for bad in claude copilot opencode Claude unknown-key; do
  rm -rf ".specify/.tmp/qs-138-reject-$bad"
  specify init ".specify/.tmp/qs-138-reject-$bad" --ai "$bad" --no-git --ignore-agent-tools; echo "init rc=$?"
  test ! -e ".specify/.tmp/qs-138-reject-$bad" && echo "NO_WRITE"
done
mkdir -p .specify/.tmp/qs-138-reject-proj
cd .specify/.tmp/qs-138-reject-proj
specify render-agents --ai qoder; echo "render qoder rc=$?"
specify render-agents --ai deepseek-harness; echo "render dsh rc=$?"
specify render-agents --ai claude; echo "render claude rc=$?"
specify render-agents --ai unknown-key; echo "render unknown rc=$?"
cd - >/dev/null
```

**期望**（route (b) 钉住于 `tests/contract/test_agent_support_set_contract.py` 与 `tests/contract/test_render_trigger_cli.py` 用例）：`init` 每个 bad 值退出 1，消息含传入值逐字、`removed`（claude/copilot/opencode）或 unknown/unsupported（`Claude`/`unknown-key`），并含规范顺序列表 `codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide`；目标目录零创建（`NO_WRITE`）；`render-agents` 对 `qoder`/`deepseek-harness`/`claude`/`unknown-key` 均退出 2（BadParameter），消息含输入、原因（annotated non-render / removed / unknown）、六键列表与 `qodercli`、`qoder-ide`，且不创建 `.qoder/agents` 或 `.specify/agents/.render-manifest.json`。
**Teardown**：`rm -rf .specify/.tmp/qs-138-reject-*`（S-10）。

## S-4 — DeepSeek Harness SKILL.md bundle 样本（route (b)）

**前提**：(1) `templates/commands/` 恰 33 个 kebab-case 模板；(2) `specify init .specify/.tmp/qs-138-dsh --ai deepseek-harness --no-git` 执行后目标目录含 `.dsh/skills/speckit-plan/SKILL.md`；(3) 模板 `plan.md` 的 `short-description` 为 `基于需求生成实现规划，产出 plan.md 设计产物`；(4) 重复 init 幂等。

```bash
rm -rf .specify/.tmp/qs-138-dsh
specify init .specify/.tmp/qs-138-dsh --ai deepseek-harness --no-git
sed -n '1,12p' .specify/.tmp/qs-138-dsh/.dsh/skills/speckit-plan/SKILL.md
sha256sum .specify/.tmp/qs-138-dsh/.dsh/skills/speckit-plan/SKILL.md > .specify/.tmp/qs-138-dsh.sha
(cd .specify/.tmp/qs-138-dsh && specify init --here --force --ai deepseek-harness --no-git)
sha256sum -c .specify/.tmp/qs-138-dsh.sha && echo DSH_IDEMPOTENT_OK
```

**期望样本头（route (b) 钉住于 `tests/contract/test_deepseek_harness_contract.py`）**：文件前 3 行 frontmatter 恰为：
```yaml
---
name: speckit-plan
description: 基于需求生成实现规划，产出 plan.md 设计产物
user-invocable: true
---
```
紧随 `<!-- AUTO-GENERATED from templates/commands/plan.md — do not edit; edit the source template, then run scripts/python/regen-command-copies.py [classification=external] -->`（classification 后缀按既有规则），下一行为 `Input convention: \`$ARGUMENTS\` denotes the user input supplied with the invocation; DeepSeek Harness documents no runtime substitution.`；正文中原 `$ARGUMENTS` 字面保留、`{ARGS}` 未变成 `$ARGUMENTS`（脚本中为空串）、`__AGENT__` 替换为 `deepseek-harness`；不存在 `.dsh/commands`、`.dshignore`、`.dsh/skills` symlink；重复 init 后同文件 hash 不变（幂等）；`compute_command_coverage(project, "deepseek-harness")["coverage_pct"] == 100.0`。
**Teardown**：`rm -rf .specify/.tmp/qs-138-dsh`（S-10）。

## S-5 — Qoder 共享 agent 渲染、幂等与 unmapped（route (b)）

**前提**：(1) 目标临时项目已由 `specify init .specify/.tmp/qs-138-qoder --ai qodercli --no-git` 初始化，`.specify/agents/templates/sdd-plan-executor.agent.md` 存在（含 `run-turn-budget`/`display-color` 等 neutral 字段）；(2) 在项目根执行 `render-agents --ai qodercli` / `--ai qoder-ide`；(3) 允许无定义时合法成功（零渲染）；(4) 比较字节时不比较 manifest 信封 `tool`/`rendered_at`。

```bash
rm -rf .specify/.tmp/qs-138-qoder
specify init .specify/.tmp/qs-138-qoder --ai qodercli --no-git --ignore-agent-tools
cd .specify/.tmp/qs-138-qoder
specify render-agents --ai qodercli; echo "rc=$?"
test -f .qoder/agents/sdd-plan-executor.agent.md
cp .qoder/agents/sdd-plan-executor.agent.md ../../.tmp/qs-138-qoder-a
specify render-agents --ai qoder-ide; echo "rc=$?"
diff -q ../../.tmp/qs-138-qoder-a .qoder/agents/sdd-plan-executor.agent.md; echo "byte_identical_rc=$?"
grep -nE 'maxTurns|^color:' .qoder/agents/sdd-plan-executor.agent.md || echo NO_OLD_FIELDS
python3 -c "import json;m=json.load(open('.specify/agents/.render-manifest.json'));print(len(m['entries']), m.get('tool'))"
specify render-agents --ai qoder; echo "render_qoder_rc=$?"
cd - >/dev/null
```

**期望**（route (b) 钉住于 `tests/contract/test_qoder_family_render_contract.py`）：`render-agents --ai qodercli`/`--ai qoder-ide` 退出 0，摘要含 `rendered N agent(s)` 与 `unmapped intents on N agent(s)` 及排序 distinct 键名（如 `display-color, run-turn-budget, user-invocable`）；`diff` rc 0（双键逐字节一致）；`grep` 无 `maxTurns`/`color:`（输出 `NO_OLD_FIELDS`）；manifest 每个 `.qoder/agents/*.agent.md` 单条 entry、无重复、`tool` 为最后调用 key；`render-agents --ai qoder` 退出 2（BadParameter）且零写；重复执行不产生新 backup（除非手改目标文件）；`.qoder/agents` 为真实目录非 symlink。
**Teardown**：`rm -rf .specify/.tmp/qs-138-qoder .specify/.tmp/qs-138-qoder-a .specify/.tmp/qs-138-dsh.sha`（S-10）。

## S-6 — 遗留物清理/保留与 migrate 同源（route (b)）

**前提**：(1) 夹具工作区含四类 legacy 候选（旧生成命令、七条期望目标 canonical symlink、`SHA-256 == a2320c…` 的 `.claudeignore`、manifest 登记且哈希未变的旧 rendered agent）、候选路径上手改的 rendered agent（`manifest-hash-mismatch`）、候选路径上形态或链接目标不符项（`wrong-type` / `symlink-target-mismatch`）、一个内容手改但路径与普通文件形态合规的旧生成命令（仍按 `removed-command` 精确路径/形态门控视为框架自产）、一个**不在四类候选枚举路径上**的用户文件与一个非候选目录、以及 `.qoder/` 共享产物；(2) `specify init --here --force` 或 `specify migrate --workspace <ws> --dry-run/--apply` 可在该夹具上运行（dry-run 必须零写）；(3) 退役模板摘要来自 base `9c5b6398` 的 `templates/claudeignore-template`（已钉在 OBSOLETE-ASSET-REGISTRY）。

```bash
# 夹具由 tests/contract/test_legacy_asset_cleanup_contract.py 守卫构建（见 tests/fixtures/ai_tools_support.py）；
# 也可在 .specify/.tmp/qs-138-legacy 手工构造后执行：
specify migrate --workspace .specify/.tmp/qs-138-legacy --dry-run --format json; echo "dry_rc=$?"
specify migrate --workspace .specify/.tmp/qs-138-legacy --apply --format json; echo "apply_rc=$?"
specify migrate --workspace .specify/.tmp/qs-138-legacy --dry-run --format json; echo "rerun_dry_rc=$?"
# init 侧（在既有夹具工作区刷新）：
(cd .specify/.tmp/qs-138-legacy && specify init --here --force --ai codex --ignore-agent-tools --no-git); echo "init_rc=$?"
```

**期望**（route (b) 钉住于 `tests/contract/test_legacy_asset_cleanup_contract.py`）：dry-run JSON items 含与 init 删除集合同源的四类 legacy kind（evidence `#plan_obsolete_framework_asset_removals:<kind>`），无写盘；apply archive-first 后 receipt 有 recover 路径；候选路径保留/冲突项（摘要不符/手改哈希不符/链接目标不符/形态不符，按闭集 reason）在 init 输出（`<path> (<reason>)`）与 migrate `notes`（`legacy-preserved: <path> (<reason>)`）点名且不 blocked；不在候选枚举路径的用户文件与目录零触碰且不进入报告（无候选记录、无 reason）；apply 后再次 dry-run 无 legacy 条目（preserved notes 可继续存在）；Qoder `.qoder/` 产物在新增 legacy 清理下零触碰（既有 obsolete kinds 语义不变）；二次 init 删除候选为空；四类 legacy 候选路径上的目录/形态不符项保留（四类 legacy 清理仅文件/symlink 被 unlink/归档）；`removed-command` 仅按精确路径与普通文件形态门控（内容手改不影响移除/归档判定，无内容/摘要门控），`removed-ignore-file`/`removed-rendered-agent` 手改内容或哈希不符时保留上报；陈旧 manifest entry 静默清理。
**Teardown**：`rm -rf .specify/.tmp/qs-138-legacy*`（S-10；覆盖 fixture 与 init 副本）。

## S-7 — 指令别名生成、仓库自用产物与镜像（route (b)）

**前提**：(1) 在隔离夹具项目（由守卫在 `.specify/.tmp/qs-138-alias-*` 创建、自带 `.git` 根与 `.specify/templates/instructions-template.md`）内以 cwd 方式运行 `scripts/bash/generate-instructions.sh`（脚本以 `$PWD` 为 PROJECT_ROOT，不接受位置参数；不对当前 repo 写入）；(2) 仓库自身实现完成后 `.claude/`（仅 `settings.local.json`）、`.github/`（无剩余跟踪项）、`.opencode/`（移除）与 `.qoder/`（保留）状态由 git 检查；(3) 镜像检查基线为 plan 起点 rc0。

```bash
# 临时项目别名生成（守卫构建隔离夹具 qs-138-alias-proj，然后在其 cwd 内运行脚本）：
# (cd .specify/.tmp/qs-138-alias-proj && bash "$REPO_ROOT/scripts/bash/generate-instructions.sh")
# 仓库 dogfooding 收敛检查：
for p in CLAUDE.md .claudeignore .copilotignore .claude/agents .claude/commands .github/agents .github/prompts .opencode; do
  test ! -e "$p" && echo "REMOVED $p" || echo "STILL_PRESENT $p"
done
test -f .claude/settings.local.json && echo KEEP_CLAUDE_SETTINGS
test -d .qoder/agents && test -L .qoder/skills && test -f QODER.md && echo QODER_RETAINED
python3 scripts/python/sync-mirrors.py --check; echo "mirror_rc=$?"
```

**期望**（route (b) 钉住于 `tests/contract/test_agent_support_set_contract.py` / `test_qoder_family_render_contract.py`）：临时项目只创建受支持指令别名（`AGENTS.md`/`QODER.md`/`HERMES.md`/`.qoder/project_rules.md`/`.qoder/rules/instructions.md`），不创建 removed 别名，也不创建 skills 目录链接（`generate-instructions.sh` 职责不含 skills 链接；`.codex/skills`/`.hermes/skills`/`.qoder/skills` 由 CLI `copy_local_templates`/`ensure_specify_symlink` 按 `_SKILLS_SYMLINK_ASSISTANTS` 创建，归 S-2 init 场景断言；见 C-09/R-12）；仓库删除路径不存在、保留路径存在；`sync-mirrors.py --check` rc 0（无 NEW drift，`shared/` 与镜像逐字节一致）；`regen-command-copies.py --check` rc 0；`.specify/instructions.md` 不含旧支持清单并含六键口径；`.qoder/agents` 39 文件无 maxTurns/color，manifest 39 entries。
**Teardown**：`rm -rf .specify/.tmp/qs-138-alias-*`（S-10；覆盖守卫创建的隔离夹具）。

## S-8 — Plan 门与证据复算（route (a)，本 plan 阶段已执行）

**前提**：本文档与 `contracts/`、`data-model.md`、`feature-ref.md`、`plan.md` 已落盘；`test-evidence/` 可写；不运行 pytest。

```bash
python3 .specify/scripts/python/validate-requirements.py .specify/specs/138-agent-support-rebalance/requirements.md
python3 .specify/scripts/python/clause_extract.py .specify/specs/138-agent-support-rebalance/contracts/*.contract.md
python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/138-agent-support-rebalance
python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/138-agent-support-rebalance --repo .
python3 skills/external/sdd-loop-driver/scripts/overlap-check.py --spec-dir .specify/specs/138-agent-support-rebalance --repo . --json-out .specify/specs/138-agent-support-rebalance/test-evidence/overlap-plan.json
python3 .specify/scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:138-agent-support-rebalance"
```

**期望（以 `test-evidence/plan-gates.txt` 记录的实际读数为准）**：`validate-requirements` status ok 0 error/0 warning；`clause_extract` 3 files 均为 `md-bold-closed`，clauses 14+16+18=48（C-01…C-48 连续）；`validate-decision-tensions` status ok 5 records；`pre-analyze-check --stage plan` decision=pass（errors 0；advisories 为 expected `missing-path`（计划中待创建/示例路径）与 `external-clause`（requirements 的 CL-01…CL-05 澄清编号，非契约条款命名空间），实际条数见 `plan-gates.txt`）；`overlap-check` decision=overlap（checked 120 / current_paths 19 / overlaps 132 = same 93 + nested 39，逐条裁决于 `feature-ref.md` §7）；`sync-mirrors --check` rc 0；`regen-command-copies --check` rc 0（`OK: all per-tool command copies match the source templates.`）；`flow-class` execution / - / source=declaration rc 0。
**Teardown**：无（只读/证据写入规格子树）。

## S-9 — 范围闭合、EAS 快照、verbatim 与结构不变量复算（route (a)/(b)）

**前提**：(1) plan 产物与 `test-evidence/eas-snapshot-<sha>.txt` 已落盘；(2) 基线 `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`；(3) 允许差异集按 `feature-ref.md` § Scope Closure 定义；`list_sha256` 为该快照成员行（`members:` 之后、LF 结尾）SHA-256。

**route (a) — 只读复算（plan 阶段对当前变更集即可执行）**

```bash
awk '/^members:$/{f=1;next} f' .specify/specs/138-agent-support-rebalance/test-evidence/eas-snapshot-*.txt | sha256sum
git diff --name-only 9c5b6398f784ecbb6fd8066d29ea4b632d539d79 | sort > .specify/.tmp/qs-138-changed
git ls-files --others --exclude-standard | sort >> .specify/.tmp/qs-138-changed
wc -l .specify/.tmp/qs-138-changed

python3 - <<'PY'
import fnmatch, hashlib, re, subprocess
from pathlib import Path
spec = Path(".specify/specs/138-agent-support-rebalance")
snap_files = sorted((spec / "test-evidence").glob("eas-snapshot-*.txt"))
assert len(snap_files) == 1, snap_files
snap_lines = snap_files[0].read_text(encoding="utf-8").splitlines()
expected_sha = next(l.split(":", 1)[1].strip() for l in snap_lines if l.startswith("list_sha256:"))
members = snap_lines[snap_lines.index("members:") + 1:]
members = [m for m in members if m]
assert len(members) == int(next(l.split(":", 1)[1] for l in snap_lines if l.startswith("member_count:")))
assert hashlib.sha256(("\n".join(members) + "\n").encode("utf-8")).hexdigest() == expected_sha
eas = set(members)
plan_text = (spec / "plan.md").read_text(encoding="utf-8")
eas_section = re.search(r"### Expected Artifact Set\n(.*?)(?=\n### )", plan_text, re.S).group(1)
plan_declared = set(re.findall(r"^\| `([^`]+)` \|", eas_section, re.M))
assert plan_declared == eas, (len(plan_declared), len(eas))
base = "9c5b6398f784ecbb6fd8066d29ea4b632d539d79"
changed = subprocess.check_output(["git", "diff", "--name-only", base], text=True).splitlines()
changed += subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard"], text=True).splitlines()
spec_prefix = ".specify/specs/138-agent-support-rebalance/"
def is_spec_evidence(p):
    if not p.startswith(spec_prefix):
        return False
    rel = p[len(spec_prefix):]
    if rel == "requirements.md":
        return True
    if rel.startswith(("checklists/", "test-evidence/", "notes/", "checkpoints/", "journal/")):
        return True
    if re.fullmatch(r"analyze-reports/round-[0-9]+/(report\.md|findings\.jsonl|digest\.json|round\.json)", rel):
        return True
    if rel in ("verification.md", "coverage-baseline.txt", "baseline-failed.txt", "review.md", "code-review.md"):
        return True
    return fnmatch.fnmatch(rel, "final-failed*.txt")
def is_lifecycle_target(p):
    return p in (".specify/features.md", ".specify/features/138-agent-support-rebalance.md")
def is_wrapup_record(p):
    return p.startswith((".specify/session/", ".specify/feedback/", ".specify/exec-quant/records/", ".specify/retention/closeout/"))
cats, outside = {}, []
for p in sorted(set(changed)):
    if p in eas:
        c = "eas-member"  # (1) EAS snapshot = mechanical export of plan EAS declared updates/deletes/adds
    elif is_spec_evidence(p):
        c = "spec-subtree-evidence"  # (2) spec-subtree evidence class
    elif is_lifecycle_target(p):
        c = "lifecycle-target"  # (3) lifecycle target class
    elif is_wrapup_record(p):
        c = "wrapup-record"  # (4) stage wrap-up record class
    elif p in plan_declared:
        c = "plan-eas-declared"  # (5) plan EAS declared existing-file updates/deletes/adds
    else:
        c = "outside"
        outside.append(p)
    cats[c] = cats.get(c, 0) + 1
print(cats, "outside=" + str(len(outside)), outside)
assert not outside, outside
PY

python3 - <<'PY'
import hashlib, re
from pathlib import Path
line = next(l for l in Path(".specify/specs/138-agent-support-rebalance/requirements.md").read_text(encoding="utf-8").splitlines() if l.startswith("**Input**:"))
payload = re.search(r'User description: "(.*)"\s*$', line).group(1)
raw = payload.encode("utf-8")
digest = hashlib.sha256(raw).hexdigest()
print(f"Input payload: chars={len(payload)} bytes={len(raw)} sha256={digest}")
assert len(payload) == 310 and len(raw) == 440 and digest == "e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a"
PY

git diff --name-only 9c5b6398f784ecbb6fd8066d29ea4b632d539d79 -- .specify/specs ':!.specify/specs/138-agent-support-rebalance' .specify/archive .specify/history .specify/knowledge docs/reference/history
```

**route (a) 期望**：快照 `member_count` 与 `list_sha256` 一致（复算精确匹配，且快照成员 == plan EAS 声明集合）；变更集逐路径归类输出计数 `eas-member` + `spec-subtree-evidence` + `wrapup-record`（`lifecycle-target`/`plan-eas-declared` 可为 0，因 EAS 快照已机械含生命周期目标与 plan 声明类），`outside=0`；verbatim payload 打印 `chars=310 bytes=440 sha256=e7a4aa7e…` 且断言通过；历史档案 `git diff` 输出为空（口径见 `feature-ref.md` §8 第 4 项）。该断言在 plan 阶段以“自身变更集”验证，在实现阶段以最终变更集复算。

**route (b) — 实现阶段最终树结构不变量与 registry 复算（plan 阶段 E3 `not-run-docs-only` 不运行 pytest；由 implement T064 执行）**

```bash
test "$(grep -c '^AGENT_CONFIG = ' src/specify_cli/__init__.py)" = 1
test "$(grep -c '^_OFFICIAL_ASSISTANT_KEYS = ' src/specify_cli/__init__.py)" = 1
! grep -nE 'maxTurns|^color:' .qoder/agents/*.agent.md
test ! -e .dsh/commands && test ! -e .dshignore && echo DSH_NEGATIVE_OK
python3 .specify/scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_registry_completeness.py --serial
```

**route (b) 期望**：六键支持集唯一 owner 断言成立（`AGENT_CONFIG` 与 `_OFFICIAL_ASSISTANT_KEYS` 定义各 1 处）；共享 `.qoder/agents` 无 `maxTurns`/`color` 行（`grep` 无输出）；`DSH_NEGATIVE_OK`（无 `.dsh/commands`、无 `.dshignore`）；`sync-mirrors --check` rc 0 且 `regen-command-copies --check` rc 0（镜像与命令副本未手改）；`test_registry_completeness.py` 含 `test_c3_features_header_count_matches_rows` 通过（`**Total Features**: 132` == 132 数据行）。
**Teardown**：`rm -f .specify/.tmp/qs-138-changed`（S-10）。

## S-10 — Teardown 与清理复算（route (a)）

**前提**：本 plan 阶段未创建 `qs-138-*` 临时目录（route (a) 只读）；实现阶段执行 S-2…S-7 后上述临时根存在。清理仅删除本次新建的 `.specify/.tmp/qs-138-*` 与临时比较文件；不删除任何用户文件/仓库产物；`.specify/.tmp/` 为 sanctioned ignored 根。

```bash
rm -rf .specify/.tmp/qs-138-*
find .specify/.tmp -maxdepth 1 -name 'qs-138-*' -print 2>/dev/null
git status --short | head -20
```

**期望**：`find` 无输出（临时根已清理）；`git status --short` 仅显示本阶段应提交的 plan 产物/载体/证据（实现阶段为授权交付物），无未忽略 scratch；E3 `test-evidence/plan.jsonl` 记 `not-run-docs-only`（stage_base = plan 起点 HEAD），未运行 `--full`。

## 场景 → SC 覆盖对照

| 场景 | 路线 | 覆盖 SC | 说明 |
|---|---|---|---|
| S-1 | (a) | SC-001, SC-011 | 基线/门/镜像只读读数 |
| S-2 | (b) | SC-001, SC-004, SC-005, SC-007 | 六键 init 产物、共享目录与 skills 链接 |
| S-3 | (b) | SC-002, SC-005 | 拒绝/退出码/消息/零写/默认 |
| S-4 | (b) | SC-004 | DSH bundle 精确 frontmatter/正文/幂等/coverage |
| S-5 | (b) | SC-005, SC-006 | Qoder 共享 render/共同字段/unmapped/manifest/拒绝 |
| S-6 | (b) | SC-003 | legacy 四类清理/保留/同源/幂等/archive-first |
| S-7 | (b) | SC-007, SC-008 | 指令别名闭集（skills 链接归 S-2）/dogfooding/镜像/指令六键 |
| S-8 | (a) | SC-001…SC-011 门 | plan 阶段确定性门与证据 |
| S-9 | (a)/(b) | SC-011 | EAS 快照/范围闭合/结构不变量 |
| S-10 | (a) | SC-009, SC-010 | 清理/状态/E3 预算 |
