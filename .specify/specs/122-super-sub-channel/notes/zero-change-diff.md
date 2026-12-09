# T029 — 零改动比对读数（zero-change diff）

**Date (UTC)**: 2026-12-09
**Task**: T029（US4；FR-005、FR-016、FR-020）
**比较基线**: `notes/pre-change-measurements.md`（T001，改前冻结，采于任何框架源编辑之前）
**比较单位**: 成员级/段落级与文件级——**MUST NOT 以 owner 页整文件 diff 代替**（本特性使该文件整体 diff 非空：只新增通道节、preamble 一句与 Terminology Boundaries 一行）

## (a) § Termination 与 § Carrier Evidence 段落字节读数（同 T001 抽取命令复算）

```
$ W=.specify/.tmp/pkg4/t029
$ awk '/^## Termination \(终止与结算\)$/{f=1; print; next} f && /^## /{exit} f{print}' \
    shared/definitions/superagent-definitions.md > "$W/termination-post.txt"
$ awk 'index($0,"### Carrier Evidence")==1{f=1; print; next} f && /^### /{exit} f{print}' \
    shared/definitions/superagent-definitions.md > "$W/carrier-post.txt"
$ wc -l -c "$W/termination-post.txt" "$W/carrier-post.txt"
   79 13784 .specify/.tmp/pkg4/t029/termination-post.txt
   15  2044 .specify/.tmp/pkg4/t029/carrier-post.txt
$ sha256sum "$W/termination-post.txt" "$W/carrier-post.txt"
76aa65c6b5f06196fcf343be19a56dbde2a7e435a9b68e456334945aed8a2467  termination-post.txt
fd2a09e3b0448f63d13136d9c2c776768105dfad6e09f5d856d39c075f03956d  carrier-post.txt
```

与 T001 冻结基线的逐项比对：

| 段 | 改前读数（T001） | 改后读数 | diff |
|----|------------------|----------|------|
| § Termination（`## Termination` → 下一 `## ` 前） | 79 行 / 13784 B / `76aa65c6…2467` | 79 行 / 13784 B / `76aa65c6…2467` | **空** |
| § Carrier Evidence（`### Carrier Evidence` → 下一 `### ` 前） | 15 行 / 2044 B / `fd2a09e3…956d` | 15 行 / 2044 B / `fd2a09e3…956d` | **空** |

**加做成员级基线 diff（更强判据）**：把 `git show 1b1174e5f:shared/definitions/superagent-definitions.md`（`BASELINE`）用同一抽取命令抽出后与改后段落 `diff -u`：

```
$ diff -u termination-baseline.txt termination-post.txt ; echo rc=$?
rc=0
$ diff -u carrier-baseline.txt carrier-post.txt ; echo rc=$?
rc=0
```

两段在 `BASELINE` → `HEAD` 之间**逐字节相同**。

## (b) 三个文件级零改动对象的 `sha256sum` 复算（C-048 / DoD-8 ①）

```
$ sha256sum scripts/python/role-edge-check.py tests/contract/test_role_edge_engine.py \
    scripts/python/execution-config.py
7a65358e4061bb39666402512681bd095e69a9e9fcbd7d1c3bb9e352791e0aa7  scripts/python/role-edge-check.py
70fc42345cb2642bfb137ca73eaa818dfbe6cd8d31828e2433ef70a2278f79c5  tests/contract/test_role_edge_engine.py
f0124afe1d9806b010de2013b6a67b3893d9025b5ab11f4de4121023922c6952  scripts/python/execution-config.py
```

与 T001(b) 的冻结值逐项相同（diff 为空）。运行时镜像对亦逐字节相同：

```
$ cmp -s scripts/python/role-edge-check.py .specify/scripts/python/role-edge-check.py ; echo $?
0
$ cmp -s scripts/python/execution-config.py .specify/scripts/python/execution-config.py ; echo $?
0
```

## 断言与结论

- § Carrier Evidence 与 § Termination：T001 字节读数逐项相等、`BASELINE..HEAD` 成员级 diff 为空。
- `scripts/python/role-edge-check.py`、`tests/contract/test_role_edge_engine.py`、`scripts/python/execution-config.py`：三个 `sha256sum` 与改前基线逐项相等。

**结论**：T029 的四项成员级/文件级比较全部为空——载体证据与结算语义所在段落、判定引擎与其契约测试、执行配置在变更集落位后保持零改动（FR-005 / FR-016 / FR-020）。