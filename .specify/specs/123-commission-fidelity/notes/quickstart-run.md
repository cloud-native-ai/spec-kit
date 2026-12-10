# Quickstart run — 123-commission-fidelity（implement 后复跑 S-1）

**Date**: 2026-12-10 · **Tree**: implement 收口包的候选树（T031 时点）· **Teardown**: 无（全部命令只读，无临时资源、无后台进程、无落盘副本需回收）

本文件按 T031 复跑 `quickstart.md` § S-1 的第 1 / 2 / 3 / 4 条命令并粘贴真实输出。第 2 条的期望在实现后由 `exit=1` 变为 `exit=0`（quickstart.md § S-1 第 2 条声明的落地前提）；第 1 / 3 / 4 条读数应不变。S-2 / S-3 仍为 `disclaimed`（落位尚未发生），本线不执行、不重写其 dated record。

## S-1 第 1 条 — 定位草案节（期望：读数不变）

```bash
grep -n '^## 待落位原则草案' .specify/specs/123-commission-fidelity/requirements.md
```

实测输出（2026-12-10）：

```text
46:## 待落位原则草案：XXV. Commission Fidelity（委托保真）
```

与 `quickstart.md` 的 plan 阶段 dated record（行号 46）一致：**读数不变**。

## S-1 第 2 条 — owner 文档路径的存在性（实现后期望 `exit=0`）

```bash
test -e shared/definitions/commission-fidelity-definitions.md; echo "exit=$?"
```

实测输出（2026-12-10，本线实现后）：

```text
exit=0
```

**期望成立**：owner 文档已由本线 implement 落盘于框架源 `shared/definitions/`，并经 `sync-mirrors.py --write --only shared` 生成镜像；落位运行开始前的前置检查（须 `exit=0`）现已满足。

## S-1 第 3 条 — 草案节的指针与零表行（期望：读数不变）

```bash
python3 - <<'EOF'
from pathlib import Path
t = Path(".specify/specs/123-commission-fidelity/requirements.md").read_text(encoding="utf-8")
i = t.index("## 待落位原则草案"); j = t.find("\n## ", i+3)
sec = t[i:] if j < 0 else t[i:j]
print("table_rows=%d" % len([l for l in sec.splitlines() if l.strip().startswith("|")]))
print("has_owner_pointer=%s" % ("shared/definitions/commission-fidelity-definitions.md" in sec))
EOF
```

实测输出（2026-12-10）：

```text
table_rows=0
has_owner_pointer=True
```

与 plan 阶段 dated record 逐值一致：**读数不变**（草案节零表行、含 owner 指针）。

## S-1 第 4 条 — 镜像基线与 owner 对（相对判据：与编辑前基线比较，无新增漂移）

```bash
python3 scripts/python/sync-mirrors.py --check --only shared; echo "rc=$?"
```

实测输出（2026-12-10，本线实现后）：

```text
scope --only: shared
ok    shared/ == .specify/shared/ (139 files, byte-identical)
rc=0
```

对照：编辑前 dated record 为 `ok shared/ == .specify/shared/ (138 files, byte-identical)`、rc=0。文件数 138 → 139 的增量为本特性新增的 owner 对（④ 与 ⑤）；`--check` 仍 rc=0、逐字节一致，**无新增漂移**。两处 owner 文件的逐字节比较另见 `test-evidence/t025-mirror-final.txt`（`cmp` exit 0）。

## S-2 / S-3 — 未执行（disclaimed 保持）

落位运行（`/speckit.constitution`）与落位后核验尚未发生，本线不执行；`quickstart.md` § S-2 / § S-3 的前提列表与期望保持原样，不重写、不回填。
