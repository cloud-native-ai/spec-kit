# Quickstart — 139-efficiency-retrospective（Efficiency Retrospective / 效率回顾）

**Feature**: `139-efficiency-retrospective` → Feature 139 Efficiency Retrospective（效率回顾）
**Date**: 2026-12-24
**用途**：实现完成后可复跑的真实命令场景。**Post-Generation Quality Gate 约定**：每个场景显式声明执行路线与前提——
- **route (a)**：本 plan 阶段已真实执行并记录输出（见 `test-evidence/plan-gates.txt` / `plan-measurements.txt`）；
- **route (b)**：实现尚未落地，本场景由具名契约测试钉住（实现阶段落盘并跑绿）；每个 route (b) 示例逐条列出它依赖的前提（声称的 flags、ID、计数、路径、schema 或脚本行为），供 `/speckit.tasks` 与 `/speckit.implement` 重测而不盲信。
**临时根**：全部临时夹具使用 sanctioned `.specify/.tmp/qs-139-*`（已由 `.specify/.gitignore` 的 `.tmp/` 规则覆盖；首次写入前以 `git check-ignore` 核对）；场景结束统一按 S-10 teardown 清理。
**通用前提（所有 route (b) 示例）**：`scripts/python/retrospective-closure-check.py` 与其镜像已落盘且可执行；`tests/contract/test_retrospective_closure_contract.py` 已落盘；实现阶段已按 `data-model.md` 在 `.specify/specs/139-efficiency-retrospective/` 下产出 A/B/C 交付物；`requirements.md`（闭域 owner）未被改写；不联网、不写主仓/状态脊/历史档案。若任一前提不成立，对应示例不可执行，按异常上报而非猜测。

## S-1 — Plan 阶段只读基线（route (a)，已执行）

**前提**：worktree 处于 plan 阶段；`plan.md` 已就地填充；`requirements.md`、`data-model.md`、3 份契约、`quickstart.md`、`feature-ref.md` 已落盘；branch `139-efficiency-retrospective`。

```bash
python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:139-efficiency-retrospective"
python3 .specify/scripts/python/validate-requirements.py .specify/specs/139-efficiency-retrospective/requirements.md
python3 .specify/scripts/python/clause_extract.py .specify/specs/139-efficiency-retrospective/contracts/*.contract.md
python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/139-efficiency-retrospective
python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/139-efficiency-retrospective --repo .
python3 .specify/scripts/python/sync-mirrors.py --check
```

**期望（实测读数见 `test-evidence/plan-gates.txt`）**：
- `flow-class-check`：`unit_id: spec:139-efficiency-retrospective`、`flow_class: execution`、`flow_type: -`、`source: declaration`、rc 0；
- `validate-requirements`：`status: ok`、7 checks pass、`0 error(s), 0 warning(s)`、`scanned: 443 lines, 33 definition rows, 0 shared strings`、rc 0；
- `clause_extract`：3 份契约均为 `form=md-bold-closed`，条款数 14 / 12 / 12，ID 连续 `C-01`…`C-38`，rc 0；
- `validate-decision-tensions`：`status: ok`、`scanned: 397 lines, 6 record(s)`、6 checks pass、`0 error(s), 0 warning(s)`、`channel: value_domain=HIGH-or-0, high=0`、rc 0；
- `pre-analyze-check --stage plan`：`decision: pass`、`errors: 0`、`advisories: 29`（全部为预期 `missing-path`：计划实现交付路径 `scripts/python/retrospective-closure-check.py`、`tests/contract/test_retrospective_closure_contract.py` 与 quickstart 临时夹具路径）、`waived: 0`、`fr: 22`、`sc: 11`、`clauses: 38`、`files: 10`、rc 0；
- `sync-mirrors --check`：rc 0（`templates/ 22 / skills/external 540 / skills/internal 163 / agents 20 / scripts 147 / shared 153` 文件逐字节一致 + 6 projections ok）。

**Teardown**：无（只读）。

## S-2 — 闭合检查：完整合法 bundle 通过（route (b)）

**前提**（逐条）：(1) 新脚本已在 `scripts/python/retrospective-closure-check.py` 与 `.specify/scripts/python/retrospective-closure-check.py` 落盘且相同（`sync-mirrors.py --check` rc 0）；(2) 实现阶段已产出 A/B/C 交付物与 `test-evidence/closure-check.json`；(3) 夹具目标 `.specify/.tmp/qs-139-valid` 不存在或为空；(4) `requirements.md` 的闭域 owner 段落可解析（脚本运行时读取）；(5) `1` 与 `--json` 输出字段符合 C-28。

```bash
rm -rf .specify/.tmp/qs-139-valid
mkdir -p .specify/.tmp/qs-139-valid
cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-valid/
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-valid --repo . --json --json-out .specify/.tmp/qs-139-valid/check.json; echo "rc=$?"
python3 -c "import json;d=json.load(open('.specify/.tmp/qs-139-valid/check.json'));print(d['decision'], len(d['findings']))"
```

**期望（route (b) 钉住于 `tests/contract/test_retrospective_closure_contract.py` 的合法夹具用例）**：脚本退出 0；`check.json` 的 `action == "check"`、`decision == "pass"`、`findings == []`；`measured` 含 `records` / `in_scope_specs` / `verdicts` / `disposition` / `repair_entries` / `gap_count`；stdout `--json` 信封与文件一致；`--help` 打印 usage/options/side-effects/exit-codes 且退出 0；`--version` 单行 `<script-name> <framework-version>` 且退出 0。
**Teardown**：`rm -rf .specify/.tmp/qs-139-valid`（S-10）。

## S-3 — 闭合检查：篡改分流记录被复算拦截（route (b)）

**前提**：(1) S-2 的合规夹具已复制到 `.specify/.tmp/qs-139-tamper`；(2) 可用 Python 修改副本 `verdict/routing.json` 的 `disposition`（改为与记录复算不一致的分支）；(3) 脚本对 `routing-recompute-mismatch` 产出 exit 1 而非 2。

```bash
rm -rf .specify/.tmp/qs-139-tamper
cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-tamper/
python3 - <<'PY'
import json
p='.specify/.tmp/qs-139-tamper/verdict/routing.json'
d=json.load(open(p))
d['disposition']='repair' if d['disposition']!='repair' else 're-examine'
json.dump(d, open(p,'w'), ensure_ascii=False)
PY
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-tamper --repo . --json; echo "rc=$?"
```

**期望（route (b) 钉住于新契约测试的篡改用例）**：退出 1；`decision == "block"`；`findings` 含 `rule == "routing-recompute-mismatch"` 的条目；不产生新的记录文件。
**Teardown**：`rm -rf .specify/.tmp/qs-139-tamper`（S-10）。

## S-4 — 未触发分支的 not-triggered 占位检查（route (b)）

**前提**：(1) 夹具 `.specify/.tmp/qs-139-placeholder` 是由 `tests/contract/test_retrospective_closure_contract.py` 的夹具构造器生成的**单支 `repair` 合规 bundle**（含 `requirements.md` 副本、机制记录、`routing.json` 的 `branches.repair.status=triggered` 与 `branches.re-examine.status=not-triggered` + 非空 `reason`、`branch_order=["repair"]`、与 `F_rep` 1:1 的维修条目/索引，以及 `disposition/reexamination-report-2026-12-24.md` 的 `**status**: not-triggered` + 非空 `**reason**:` 占位；该夹具的 `F/F_rep/F_non/input/gap_count` 自洽，可由闭包复算通过）；(2) 删除占位文件后脚本必须报阻断而非当作缺省通过。

```bash
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-placeholder --repo . --json; echo "rc=$?"
rm .specify/.tmp/qs-139-placeholder/disposition/reexamination-report-2026-12-24.md
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-placeholder --repo . --json; echo "rc=$?"
```

**期望（route (b) 钉住于新契约测试的占位/缺省用例）**：首次运行退出 0（`decision == "pass"`，占位合法）；删除占位后再运行退出 1，`findings` 含 `rule == "branch-status-invalid"`（或 `reexamination-report-invalid`）；未触发分支的占位缺失 NEVER 被读作通过。
**Teardown**：`rm -rf .specify/.tmp/qs-139-placeholder`（S-10）。

## S-5 — 记录键、文件名与合法配对的非法输入（route (b)）

**前提**：(1) 夹具 `.specify/.tmp/qs-139-record` 为合规 bundle；(2) 可用 Python 修改某条记录为非法 `verdict`↔`mismatch_kind` 配对（如 `effective` + `unwired`）；(3) 可重命名该记录文件使文件名不再匹配 `safe(key)`。

```bash
rm -rf .specify/.tmp/qs-139-record
cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-record/
python3 - <<'PY'
import json, glob
p=sorted(glob.glob('.specify/.tmp/qs-139-record/retrospective/records/*.json'))[0]
d=json.load(open(p)); d['verdict']='effective'; d['mismatch_kind']='unwired'
json.dump(d, open(p,'w'), ensure_ascii=False)
PY
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-record --repo . --json; echo "rc=$?"
python3 - <<'PY'
import json, glob, os
p=sorted(glob.glob('.specify/.tmp/qs-139-record/retrospective/records/*.json'))[0]
d=json.load(open(p)); d['verdict']=d.get('verdict') or 'not_evaluated'
os.rename(p, p.replace('__','--',1))
PY
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-record --repo . --json; echo "rc=$?"
```

**期望（route (b) 钉住于新契约测试的域/配对/文件名用例）**：第一次退出 1，`findings` 含 `record-pairing-invalid`（或 `record-domain-invalid`）；重命名后退出 1，`findings` 含 `record-key-invalid`；每次 `decision == "block"`。
**Teardown**：`rm -rf .specify/.tmp/qs-139-record`（S-10）。

## S-6 — 范围决策表计数与「纳入 spec 无记录」的拦截（route (b)）

**前提**：(1) 夹具 `.specify/.tmp/qs-139-scope` 为合规 bundle；(2) 篡改 `retrospective/scope-decision-2026-12-24.md` 元数据行计数使其与表行不一致；(3) 删除某条记录使对应 IN spec 无记录。

```bash
rm -rf .specify/.tmp/qs-139-scope
cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-scope/
python3 - <<'PY'
import pathlib, re
p=pathlib.Path('.specify/.tmp/qs-139-scope/retrospective/scope-decision-2026-12-24.md')
t=p.read_text(encoding='utf-8')
t=re.sub(r'(candidates=)(\d+)', lambda m: m.group(1)+str(int(m.group(2))+1), t, count=1)
p.write_text(t, encoding='utf-8')
PY
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-scope --repo . --json; echo "rc=$?"
python3 - <<'PYEOF'
import glob, json, os
src=sorted(glob.glob('.specify/.tmp/qs-139-scope/retrospective/records/*.json'))
first=json.load(open(src[0]))['source_spec']
for p in src:
    if json.load(open(p)).get('source_spec')==first:
        os.remove(p)
PYEOF
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-scope --repo . --json; echo "rc=$?"
```

**期望（route (b) 钉住于新契约测试的范围用例）**：第一次退出 1，`findings` 含 `scope-count-mismatch`；删记录后退出 1，`findings` 含 `spec-without-records`；每次 `decision == "block"`。
**Teardown**：`rm -rf .specify/.tmp/qs-139-scope`（S-10）。

## S-7 — 再审视报告断言—证据映射与可行性闭域（route (b)）

**前提**：(1) 夹具 `.specify/.tmp/qs-139-reexam` 是由 `tests/contract/test_retrospective_closure_contract.py` 的夹具构造器生成的**触发 re-examine 合规 bundle**（`routing.json` 的 re-examine 分支 triggered、报告 `**status**: triggered`、`**feasibility**` 为闭域合法值、映射表至少 1 行且每行 `evidence` 非空；首轮闭包检查通过）；(2) 将映射表首个数据行的 `evidence` 列置为 `-`，并把 `**feasibility**` 改为闭域外值 `maybe`。

```bash
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-reexam --repo . --json; echo "rc=$?"
python3 - <<'PYEOF'
import pathlib, re
p=pathlib.Path('.specify/.tmp/qs-139-reexam/disposition/reexamination-report-2026-12-24.md')
lines=p.read_text(encoding='utf-8').splitlines()
in_map=False; changed=0
for i,l in enumerate(lines):
    if l.strip()=='## 断言—证据映射':
        in_map=True; continue
    if in_map and l.startswith('|'):
        cells=l.split('|')
        if len(cells)>=5:
            head=cells[1].strip()
            if head and 'assertion' not in head and set(head)<=set('-: '):
                continue
            if head and 'assertion' not in head and cells[2].strip() not in ('','-'):
                cells[2]=' - '
                lines[i]='|'.join(cells); changed+=1; break
assert changed==1, 'no assertion-evidence row mutated'
text='\n'.join(lines)+'\n'
text=re.sub(r'(?m)^(\*\*feasibility\*\*:\s*)(\S+)', r'\1maybe', text, count=1)
p.write_text(text, encoding='utf-8')
PYEOF
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-reexam --repo . --json; echo "rc=$?"
```

**期望（route (b) 钉住于新契约测试的再审视用例）**：首轮退出 0（`decision == "pass"`）；突变后退出 1，`decision == "block"`，`findings` 含 `rule == "reexamination-report-invalid"`（空证据行 0 要求被破坏，且 `feasibility` 闭域外同规则命中）。
**Teardown**：`rm -rf .specify/.tmp/qs-139-reexam`（S-10）。

## S-8 — 并发记录：单单元违规与合法 ≥2 只读单元（route (b)）

**前提**：(1) 夹具 `.specify/.tmp/qs-139-conc` 为合规 bundle（范围跨多维度/spec，`units` 长度 ≥2）；(2) 可把 `retrospective/concurrency-record.json` 的 `units` 截短为 1 个单元并保持 `merge.unique_keys` 一致。

```bash
rm -rf .specify/.tmp/qs-139-conc
cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-conc/
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-conc --repo . --json; echo "rc=$?"
python3 - <<'PY'
import json, pathlib
p=pathlib.Path('.specify/.tmp/qs-139-conc/retrospective/concurrency-record.json')
d=json.load(open(p)); d['units']=d['units'][:1]
json.dump(d, open(p,'w'), ensure_ascii=False)
PY
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-conc --repo . --json; echo "rc=$?"
```

**期望（route (b) 钉住于新契约测试的并发用例）**：首次运行退出 0（合法 ≥2 单元、互斥写面、`order_independent=true`、`duplicate_keys=0`）；截短为 1 单元后退出 1，`findings` 含 `concurrency-record-invalid`；合法夹具应记录每单元与阶段 `requested`/`effective`/`effective_reason`，串行回退时 `serial_reason` 非空。
**Teardown**：`rm -rf .specify/.tmp/qs-139-conc`（S-10）。

## S-9 — 既有证据源存在性只读探测（route (a)，已执行）

**前提**：worktree 处于 plan 阶段；证据文件不删除（non-disposable）；以下文件路径存在性稳定。

```bash
for f in \
  .specify/exec-quant/records \
  .specify/session \
  .specify/feedback \
  .specify/retention/closeout \
  .specify/evidence \
  .specify/skills/sdd-loop-driver/references/efficiency-model.md \
  .specify/skills/sdd-loop-driver/references/stage-prompts.md \
  shared/guidelines/token-efficiency.md \
  shared/definitions/subagent-definitions.md \
  shared/declarations/facts/concurrency-class.yaml \
  shared/declarations/facts/serial-reason.yaml \
  shared/declarations/facts/effective-concurrency.yaml; do test -e "$f" || echo "MISSING $f"; done
test -d .specify/archive/specs/066-loop-state-awareness-a && test -d .specify/archive/specs/069b-isomorphism-migration-metrics && echo EVIDENCE_SOURCES_OK
```

**期望（route (a)，实测）**：循环输出 0 行 `MISSING`；打印 `EVIDENCE_SOURCES_OK`；退出 0。另记录：`.specify/exec-quant/records` 在 2026-12-24 plan 捕获时 ≥891 个 `.json`；`.specify/session/*run-determination*` ≥965；`.specify/feedback/*.md` ≥1018；`.specify/retention/closeout/*` ≥329（后续只增不减，精确读数见 `test-evidence/plan-measurements.txt`）。
**Teardown**：无（只读）。

## S-10 — 统一清理（route (a)，已执行；无副作用）

**前提**：S-2…S-8 可能已创建 `.specify/.tmp/qs-139-*`；本场景在临时根内清理，不触碰任何已跟踪路径。

```bash
rm -rf .specify/.tmp/qs-139-valid .specify/.tmp/qs-139-tamper .specify/.tmp/qs-139-placeholder \
       .specify/.tmp/qs-139-record .specify/.tmp/qs-139-scope .specify/.tmp/qs-139-reexam \
       .specify/.tmp/qs-139-conc
ls -d .specify/.tmp/qs-139-* 2>/dev/null || echo "QS_139_CLEAN"
```

**期望（route (a)）**：退出 0；输出 `QS_139_CLEAN`（无残留）；`git status --porcelain` 无因清理产生的变更。所有 `.specify/.tmp/qs-139-*` 路径已由 `.specify/.gitignore` 的 `.tmp/` 规则忽略（`git check-ignore` 核对）。
**Teardown**：本场景即 teardown。
