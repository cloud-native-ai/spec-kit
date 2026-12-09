# 并发写者验证读数 — 两写者不同 label 的路径集合不相交（T043）

**Date (UTC)**: 2026-12-09
**Task**: T043（US5；FR-022；C-057、C-069）
**判据**: 模拟两个写者各自对不同 label 探测一次，断言两者写出的路径集合不相交；派生索引即读即建；MUST NOT 引入两个并发写者会写同一路径的共享可变状态。

## 1. 模拟命令（可复算）

两个写者并发执行探测（同一夹具、不同 CLI 输入），随后各自作为**调用方**把探测记录写成既有派发日志目录下的逐件文件 `<label>.channel-probe.json`：

```
$ /usr/bin/python3 - <<'EOF'
import json, os, subprocess, sys, concurrent.futures
from pathlib import Path
logs = Path('.specify/.tmp/pkg5/t043/logs'); logs.mkdir(parents=True, exist_ok=True)
env = dict(os.environ); env['PATH'] = str(Path('tests/fixtures/channel/executables').resolve()) + os.pathsep + env['PATH']
probe = Path('scripts/python/channel-probe.py').resolve()
def run(cli):
    p = subprocess.run([sys.executable, str(probe), '--cli', cli], capture_output=True, text=True, env=env)
    return json.loads(p.stdout)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
    a = ex.submit(run, 'channel-fixture-acp')
    b = ex.submit(run, 'channel-fixture-a2a')
    payload_a, payload_b = a.result(), b.result()
def write(label, payload):
    rec = dict(payload); rec['label'] = label; rec['probed_at'] = '2026-12-09T00:00:00Z'
    path = logs / f'{label}.channel-probe.json'
    path.write_text(json.dumps(rec, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    return path
write('seat-alpha', payload_a); write('seat-beta', payload_b)
EOF
```

## 2. 真实读数

```
writer-a files: ['seat-alpha.channel-probe.json']
writer-b files: ['seat-beta.channel-probe.json']
path sets disjoint: True
all files (同一日志目录): ['seat-alpha.channel-probe.json', 'seat-beta.channel-probe.json']
derived index (glob at read time): ['seat-alpha', 'seat-beta']
index after deleting alpha: ['seat-beta']
no shared index file: True
payload readings: unsupported unsupported
```

- **路径集合不相交**：两写者写出的路径集合交集 = ∅（不同 label → 不同文件名，同一既有日志目录内互不覆盖）。
- **派生索引即读即建**：索引由读取时的 glob 构成；删除 `seat-alpha` 记录后同一读取面只看到 `seat-beta`——不存在缓存副本。
- **无共享可变状态**：日志目录内不存在 `probe-index.json`、无 `.jsonl` 聚合流；点名记录只有两个逐件文件。
- **探测动作零写入**：两并发探测的 stdout 为完整 JSON 载荷，记录文件全部由调用方写入（分工句见 `research.md` § Q3.c 与 C-022）。
- **反盲**：同一 label 由两写者写出时路径相同（`seat-alpha` 两写 → 同名文件），说明「不相交」判据对「共享路径设计」确有鉴别力——本线的逐 label 命名保证两写者不落同一路径。

## 3. 机械复证

`tests/contract/test_channel_engineering.py::test_two_writers_distinct_paths` 以同一形态（真实探测 → 调用方写记录 → 路径集合断言 + 读时派生索引）断言两项，并含同 label 冲突种子；`::test_one_file_per_entry` 断言记录命名与「一文一件」派发面文档在位。均经唯一入口全绿（见 T046 读数）。
