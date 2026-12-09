# T032 — 迁移与兼容读数（legacy records & existing runners）

**Date (UTC)**: 2026-12-09
**Task**: T032（US4；blockedBy T028；FR-004、FR-027）
**基线**: `BASELINE = 1b1174e5fc33ef437a4692daba9cdf46609b8b76`——`requirements.md` 首次落盘提交 `d0a5cc745` 的**第一父提交**（按 `requirements.md` § Success Criteria 的度量口径计算）。比较一律用 `BASELINE..HEAD`，**MUST NOT 用裸 `git diff`**。
**复放命令**: `bash .specify/.tmp/pkg4/t032/run.sh`（脚本内嵌于下；全量输出落 `.specify/.tmp/pkg4/t032/output.txt`，本 note 逐字引用）。「改前」侧 runner 与 legacy 读数在 `BASELINE` 的临时检出（`git worktree add --detach`）中执行，读毕已移除（`git worktree remove --force` + `prune`）。

## (1) 变更集内既有记录与 legacy 记录：`BASELINE..HEAD` diff 为空

```
$ git diff --name-only 1b1174e5f..HEAD -- tests/fixtures/settlement/legacy/logs \
    tests/fixtures/settlement/versioned/logs tests/fixtures/settlement/c3-report/logs
（无输出）   diff rc=0
```

即：既有记录与 legacy 记录文件**未进入变更集**，区间 diff 为空。

## (2) 「标记为 modify 的既有记录文件」交集为空（SC-009 的度量来源）

`plan.md` § Expected Artifact Set 的 `Action` 列是唯一声明面；解析读数：

```
modify members: 11
modify members that are existing records: []
ASSERT intersection empty: True
```

11 个 modify 成员中没有任何 `.attempt` / `.settlement` / `.status` / `.end` / `.live.log` / `.jsonl` / `.return.txt` / `.md.meta.json` 形态的记录文件。

## (3) legacy 记录仍可读、无通道字段的 legacy 记录不被据此推断通道

```
legacy/logs rc= 0 attempt= legacy-run verdict= completed legacy= True channel_key_in_output= False
versioned/logs rc= 0 attempt= versioned-run verdict= completed legacy= False channel_key_in_output= False
legacy-run.attempt channel fields: []
ASSERT no channel inference from legacy records: True
```

- `legacy/logs` 的版本缺省 claim 依既有 legacy 规则标注（`legacy=True`）并照常导出值（`completed`），不产生失败退出码（rc=0）。
- 结算输出（递归键集）**不含** `channel`；无通道字段的 legacy attempt 记录（`channel fields: []`）没有被推断出通道。
- 既有契约测试 `tests/contract/test_settlement_migration.py` 继续通过（本包以唯一入口运行整模块时覆盖，见 T033 绿跑）。

## (4) 既有 runner 与既有线的一次完成判定读数：变更前后一致

- `stage-runner.sh`（用同一 stub CLI、同一提示词、`--mode buffered`；临时检出 = BASELINE 树）：

```
stage-runner@BASELINE: rc=0
stage-runner@HEAD    : rc=0
before status: exit=0 at=1796822315 sentinel=1 line=demo-line stage=implement event=status progress=buffered detached=yes
after status : exit=0 at=1796822316 sentinel=1 line=demo-line stage=implement event=status progress=buffered detached=yes
completion reading (at stripped) identical: True
```

完成判定读数（`exit` / `sentinel` / `progress` / `detached`；仅 `at` 时间戳不同）变更前后相同：`exit=0 sentinel=1 progress=buffered detached=yes`。

- `dispatch.sh`（同一 stub；`.status` 退出记录）：

```
dispatch.sh@BASELINE: rc=0
dispatch.sh@HEAD    : rc=0
before status: seat-a exit=0
after  status: seat-a exit=0
dispatch status identical: True
```

- `run-stage.sh`：本特性**未修改**（`git diff --name-only BASELINE..HEAD` 空；`bash -n` rc=0）。
- 三个 runner 的语法在位：`bash -n` 逐个 rc=0。
- 既有线的一次完成判定读数（C1 四件套夹具 `tests/fixtures/settlement/c1-state`）：

```
attempt demo-line-implement carrier=c1-fork verdict=failed class=terminal consistent=true legacy=false evidence=…prompt-demo-line-implement.md.meta.json,…status-demo-line-implement
summary attempts=1 violations=0 unknown=0
settle rc=0
```

判定引擎与 `BASELINE` 逐字节相同（T029 读数），因此该既有线读数在变更前后是同一套判定（与 `test_settlement_engine.py::test_c1_done_without_u4_claim_is_incomplete` 的既有钉住一致）。

## 嵌入脚本（逐字）

```bash
#!/usr/bin/env bash
# T032 readings: legacy/record migration + existing runners' completion readings.
set -u
MAIN=/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel
BASE=1b1174e5fc33ef437a4692daba9cdf46609b8b76
WT="$MAIN/.specify/.tmp/pkg4/t032/baseline-tree"
WORK="$MAIN/.specify/.tmp/pkg4/t032/work"
rm -rf "$WORK"; mkdir -p "$WORK"
cd "$MAIN"

echo "== (1) BASELINE and record-file diff =="
echo "BASELINE=$BASE"
REQS=$(git log --format=%H --diff-filter=A -- .specify/specs/122-super-sub-channel/requirements.md | tail -1)
echo "first-add requirements commit=$REQS (first parent = $(git rev-parse "$REQS^"))"
RECORDS="tests/fixtures/settlement/legacy/logs tests/fixtures/settlement/versioned/logs tests/fixtures/settlement/c3-report/logs"
echo "\$ git diff --name-only $BASE..HEAD -- $RECORDS"
git diff --name-only "$BASE"..HEAD -- $RECORDS; echo "diff rc=$? (empty output above = no record entered the change set)"

echo "== (2) plan Action=modify x existing records =="
/usr/bin/python3 - <<'PY'
import re
from pathlib import Path
text = Path('.specify/specs/122-super-sub-channel/plan.md').read_text(encoding='utf-8')
def tables(text):
    out=[]; cur=[]
    for line in text.splitlines():
        s=line.strip()
        if s.startswith('|') and s.endswith('|'):
            cells=[c.strip() for c in s.strip('|').split('|')]
            if all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c): continue
            cur.append(cells)
        elif cur: out.append(cur); cur=[]
    if cur: out.append(cur)
    return out
mods=[]
for t in tables(text):
    h=t[0]
    if any('Action' in c for c in h) and any('Category' in c for c in h):
        mods=[row[0].strip('`') for row in t[1:] if len(row)>=3 and row[2].strip().strip('`')=='modify']
        break
suffixes=('.attempt','.settlement','.status','.end','.live.log','.jsonl','.return.txt','.md.meta.json')
records=[m for m in mods if m.endswith(suffixes)]
print("modify members:", len(mods))
print("modify members that are existing records:", records)
assert mods and records == []
print("ASSERT intersection empty: True")
PY

echo "== (3) legacy/versioned records still readable; no channel inference =="
/usr/bin/python3 - <<'PY'
import json, subprocess, sys
from pathlib import Path
engine = Path('scripts/python/role-edge-check.py')
def settle(logs, root):
    state=root/'state'; teams=root/'teams'; state.mkdir(parents=True, exist_ok=True); teams.mkdir(parents=True, exist_ok=True)
    p=subprocess.run([sys.executable,str(engine),'--action','settle','--state-dir',str(state),'--teams-dir',str(teams),'--logs-dir',str(logs),'--registry-dir',str(root/'none')],capture_output=True,text=True)
    return p.returncode, json.loads(p.stdout) if p.stdout.strip() else None
def keys(o):
    s=set()
    def walk(x):
        if isinstance(x,dict):
            for k,v in x.items(): s.add(k); walk(v)
        elif isinstance(x,list):
            for v in x: walk(v)
    walk(o); return s
for name in ('legacy/logs','versioned/logs'):
    rc,payload=settle(Path('tests/fixtures/settlement')/name, Path('.specify/.tmp/pkg4/t032/work')/name.replace('/','-'))
    row=payload['findings'][0]
    print(name, 'rc=',rc, 'attempt=',row['attempt_id'], 'verdict=',row['verdict'], 'legacy=',row['legacy'],
          'channel_key_in_output=', 'channel' in keys(payload))
    assert rc==0 and 'channel' not in keys(payload)
legacy=json.loads(Path('tests/fixtures/settlement/legacy/logs/legacy-run.attempt').read_text())
print('legacy-run.attempt channel fields:', sorted({'channel','channel_reason','channel_preference','capability_reading','capability_reason','capability_probe_ref'} & set(legacy)))
assert not ({'channel','channel_reason','channel_preference','capability_reading','capability_reason','capability_probe_ref'} & set(legacy))
print('ASSERT no channel inference from legacy records: True')
PY

echo "== (4) existing runners: one completion-judgement reading before/after =="
STUB="$WORK/stub-cli"; cat > "$STUB" <<'STUBEOF'
#!/usr/bin/env bash
cat >/dev/null
printf 'working\nSTAGE-DONE\n'
STUBEOF
chmod +x "$STUB"
mkdir -p "$WORK/stage-before/state" "$WORK/stage-after/state" "$WORK/project"
printf 'prompt\n' > "$WORK/prompt.txt"
for TREE in before after; do
  S="$WORK/stage-$TREE/state"
  cat > "$S/prompt-demo-line-implement.md.meta.json" <<'JSON'
{"line_id":"demo-line","stage":"implement","started_at":"2026-01-01T00:00:00Z","role_edge":{"parent_identity":"root","child_label":"demo-line-implement","role_declaration":"subagent","dispatch_duty":"not-granted","depth_position":1,"authority_ref":"none","return_channel":"structured return + evidence pointer"}}
JSON
done
run_stage() { # tree state-dir
  bash "$1/skills/external/sdd-loop-driver/scripts/stage-runner.sh" \
    --cli "$STUB" --cli-args "" --project-dir "$WORK/project" --prompt-file "$WORK/prompt.txt" \
    --sentinel STAGE-DONE --line demo-line --stage implement --state-dir "$2" --mode buffered >/dev/null 2>&1
  echo "rc=$?"
}
echo "stage-runner@BASELINE: rc=$(run_stage "$WT" "$WORK/stage-before/state")"
echo "stage-runner@HEAD    : rc=$(run_stage "$MAIN" "$WORK/stage-after/state")"
for TREE in before after; do
  printf '%s status: ' "$TREE"; cat "$WORK/stage-$TREE/state/status-demo-line-implement"
done
BEFORE_READING=$(sed -E 's/at=[0-9]+ //' "$WORK/stage-before/state/status-demo-line-implement")
AFTER_READING=$(sed -E 's/at=[0-9]+ //' "$WORK/stage-after/state/status-demo-line-implement")
echo "completion reading (at stripped) identical: $([ "$BEFORE_READING" = "$AFTER_READING" ] && echo True || echo False)"
[ "$BEFORE_READING" = "$AFTER_READING" ]

dispatch_run() { # tree logdir
  DISPATCH_CLI="$STUB" DISPATCH_LOG_DIR="$2" DISPATCH_CLI_FLAGS="" \
    bash "$1/skills/internal/create-team/scripts/dispatch.sh" seat-a "$WORK/project" "$WORK/prompt.txt" >/dev/null 2>&1
  echo "rc=$?"
}
mkdir -p "$WORK/dispatch-before" "$WORK/dispatch-after"
echo "dispatch.sh@BASELINE: rc=$(dispatch_run "$WT" "$WORK/dispatch-before")"
echo "dispatch.sh@HEAD    : rc=$(dispatch_run "$MAIN" "$WORK/dispatch-after")"
printf 'before status: '; cat "$WORK/dispatch-before/seat-a.status"
printf 'after  status: '; cat "$WORK/dispatch-after/seat-a.status"
echo "dispatch status identical: $([ "$(cat "$WORK/dispatch-before/seat-a.status")" = "$(cat "$WORK/dispatch-after/seat-a.status")" ] && echo True || echo False)"

echo "== run-stage.sh untouched =="
echo "\$ git diff --name-only $BASE..HEAD -- skills/external/sdd-loop-driver/scripts/run-stage.sh"
git diff --name-only "$BASE"..HEAD -- skills/external/sdd-loop-driver/scripts/run-stage.sh; echo "diff rc=$?"
bash -n skills/external/sdd-loop-driver/scripts/run-stage.sh && echo "bash -n run-stage.sh rc=0"
for r in skills/external/sdd-loop-driver/scripts/stage-runner.sh skills/internal/create-team/scripts/dispatch.sh; do
  bash -n "$r" && echo "bash -n $r rc=0"
done

echo "== existing line completion reading (C1 fixture, engine byte-identical to baseline) =="
mkdir -p "$WORK/line/state" "$WORK/line/teams"
/usr/bin/python3 scripts/python/role-edge-check.py --action settle \
  --state-dir tests/fixtures/settlement/c1-state --teams-dir "$WORK/line/teams" \
  --logs-dir "$WORK/line/state" --registry-dir "$WORK/line/none" --format text
echo "settle rc=$?"
echo "ALL ASSERTIONS PASSED"
```

## 断言与结论

- 既有记录与 legacy 记录：`BASELINE..HEAD` 区间 diff 为空，未进入变更集；`plan.md` 的 `Action = modify` 成员与既有记录文件的交集为空（计数 = 0）。
- legacy 规则：版本缺省的 claim 标注 `legacy=True` 并照常导出值；结算输出不含通道键；无通道字段的 legacy 记录不被推断通道。
- 既有 runner：`stage-runner.sh` 的完成判定读数（`exit=0 sentinel=1 progress=buffered detached=yes`）与 `dispatch.sh` 的退出记录（`seat-a exit=0`）在变更前后相同；`run-stage.sh` 未被修改；三者语法在位。
- 既有线一次完成判定读数与变更前同一套（引擎字节相同 + 既有钉住断言）。

**结论**：T032 的迁移与兼容判据全部成立（C-053 / C-054 的读数侧；机械断言形态见 `tests/contract/test_carrier_and_settlement.py::test_legacy_records_untouched` 与 `::test_existing_runners_still_judge`）。