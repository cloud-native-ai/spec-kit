# 逐脚本接口三项读数（T039）

**Date (UTC)**: 2026-12-09
**Task**: T039（US5；FR-023；C-058；SC-011）
**对象**: 本变更集内新增或修改的功能性脚本——`scripts/python/channel-probe.py`（新增，只读探测）与两个既有 shell runner（`skills/internal/create-team/scripts/dispatch.sh`、`skills/external/sdd-loop-driver/scripts/stage-runner.sh`，均为附加字段写入）。三者均由本特性改动，均按「新增或修改」计入本读数；规则 owner 为 `shared/definitions/script-interface-definitions.md`，本文件只记录读数。

## 读数命令（逐脚本、逐项）

```
$ W=.specify/.tmp/pkg5/t039
$ for f in scripts/python/channel-probe.py \
           skills/internal/create-team/scripts/dispatch.sh \
           skills/external/sdd-loop-driver/scripts/stage-runner.sh; do
    d="$W/$(basename "$f")"; mkdir -p "$d"
    if [[ "$f" == *.py ]]; then RUN=(/usr/bin/python3 "$f"); else RUN=(bash "$f"); fi
    "${RUN[@]}" --help                         >"$d/help.out"    2>"$d/help.err";  echo "$f help rc=$?"
    "${RUN[@]}" --version                      >"$d/version.out" 2>"$d/version.err"; echo "$f version rc=$?"
    "${RUN[@]}" --planted-undeclared-option    >"$d/bogus.out"   2>"$d/bogus.err"; echo "$f bogus rc=$?"
  done
```

每次调用都以一个**空临时目录为 cwd**；该目录内新增文件仅为本次捕获 stdout/stderr 的重定向文件，脚本自身零写入。整组读数前后对仓库做两次 `git status --porcelain`（排序后 sha256 比较）：

```
before: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
after:  e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
worktree-delta-empty: True
```

## 逐脚本三项读数

| 脚本 | `--help` | `--version` | 未声明选项 | 结论 |
|---|---|---|---|---|
| `scripts/python/channel-probe.py` | rc=**0**，stdout 1398 B，stderr 0 B，零写入 | rc=**0**，`channel-probe.py 0.0.22`（单行） | rc=**2**，`error: unrecognized option: --planted-undeclared-option`；`--help --planted-undeclared-option` 同 rc=2（识别标志未救回未声明选项） | 三项满足 |
| `skills/internal/create-team/scripts/dispatch.sh` | rc=**0**，stdout 398 B，stderr 0 B，零写入 | rc=**0**，`dispatch.sh 0.0.22`（单行） | rc=**2**，同上错误行；`--help` 混合同 rc=2 | 三项满足 |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | rc=**0**，stdout 1263 B，stderr 0 B，零写入 | rc=**0**，`stage-runner.sh 0.0.22`（单行） | rc=**2**，同上错误行；`--help` 混合同 rc=2 | 三项满足 |

判据（SC-011）：每个新增或修改的功能性脚本的 `--help` / `--version` 为零副作用应答（退出码 0 且无写入）、未声明选项以非零退出被拒——三脚本逐项成立。

**唯一入口复证**：同一读数在 T034 的契约测试 `tests/contract/test_channel_engineering.py::test_script_interface_contract` 内按同一判据断言（每脚本在空临时 cwd 运行、断言目录保持为空），经 `scripts/bash/run-tests.sh` 全绿（见 T046 读数）。
