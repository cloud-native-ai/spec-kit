# Contract: after-text digest 与确定性检查器（digest-and-checker）

**Feature**: 126-analyze-report-persistence → Feature 126 Analyze Report Persistence（分析报告持久化）
**FR 覆盖**: FR-012, FR-013, FR-021
**载体**: `<spec-dir>/analyze-reports/round-<NN>/digest.json`；`scripts/python/analyze-report-check.py`（镜像 `.specify/scripts/python/analyze-report-check.py`）

本契约固定 digest 文件 schema、after-text/sha256 语义、match/stale/missing-digest/invalid 判定规则与确定性检查器的 CLI/退出码/结构化输出。

## 条款

- **C-16** (digest file format): 系统 MUST 持久化 `<spec-dir>/analyze-reports/round-<NN>/digest.json`（JSON），结构 MUST 为 `{"schema_version": 1, "round": <NN>, "entries": {"<ID>": {"locus": "<repo-relative-path>:<line>", "after_text": "<line text>", "sha256": "<hex>"}}}`；`entries` MUST 按 stable finding ID 键入，与 ledger 使用同一 ID 空间（不另立第二套 ID）；digest 证据 MUST 随同轮 ledger 一同可查，MUST NOT 只存在于报告叙述或对话中。(FR-012)
- **C-17** (after_text and sha256 semantics): `locus` MUST 符合 C-09 文法；`after_text` MUST 为 locus 处修复后该行去除行终止符后的原文（保留首尾空白，逐字比较）；`sha256` MUST 为 `after_text` UTF-8 字节的小写 hex SHA-256；`sha256` 自相矛盾（与 `after_text` 复算不符）MUST 判为 `stale`。(FR-012)
- **C-18** (deterministic verification verdicts): 对声明 `disposition: "fixed"` 的每个 ledger ID，检查器 MUST 要求 `digest.json` `entries` 中存在同 ID 条目：缺失 → 判 `missing-digest`（不通过、非 fixed、不构成关闭证据）；有条目时，当且仅当文件存在、行号在范围内、当前行文本（去行终止符）与 `after_text` 逐字相等且 `sha256` 等于 `sha256(after_text)` 时判 `match`（通过）；文件缺失、行号漂移或越界、行文本不同或 `sha256` 自相矛盾一律判 `stale` 并报告；条目存在但结构无效（缺少 `locus`/`after_text`/`sha256` 任一键、`locus` 不符合 C-09 文法 [含按最后一个冒号切分畸形、路径为空、行号非数字或非正行号] 或 `sha256` 非 64 位小写 hex）判 `invalid`；对以 `status: "carried"` 保留的上一轮 `fixed` 行本条同样适用：本轮 `digest.json` `entries` 的同 ID 携带条目即其核对对象。**权威轮比对规则**：① 存在权威轮时，携带条目 MUST 与权威轮条目逐字一致（`locus`/`after_text`/`sha256` 三键相同）并对其做 `match`/`stale` 核对；不一致且不构成下述 re-anchor 判 `invalid`（不计 fixed）；② **re-anchor 转换**：携带条目（或本轮新提交条目）与旧权威轮条目不同，但结构有效且对当前文件核对为 `match` 时，本轮成为新的权威轮（取代旧权威轮，Resolved 恢复），不判 `invalid`；③ **无权威轮时**（上一轮 `fixed` 声明从未有 `match` 轮）：按 C-11 携带最近 `fixed` 声明条目并标 `unverified`（条目标记，不是 verdict；digest verdict 封闭集仍为 `match`/`stale`/`missing-digest`/`invalid`；不判 `match` 关闭证据、不计 Resolved），或本轮补交一条新的结构有效条目并对当前文件核对为 `match` 时本轮成为首个权威轮；两者皆无时判 `missing-digest`（不计 fixed）。`stale`/`missing-digest`/`invalid` 均 MUST NOT 计为 fixed、也 MUST NOT 关闭门禁；判决 MUST 由程序退出码/结构化输出给出，MUST NOT 由模型主观判定。(FR-013)
- **C-19** (checker script and CLI): MUST 提供确定性检查器 `scripts/python/analyze-report-check.py`（stdlib Python >=3.8、只读、无网络、无常驻服务；镜像 `.specify/scripts/python/analyze-report-check.py` 经 `scripts/python/sync-mirrors.py` 生成并保持 byte-identical）；CLI MUST 为 `python3 scripts/python/analyze-report-check.py --spec-dir <spec-dir> [--round <NN>] [--repo <repo-root>] [--json]`；默认 `--round` = `<spec-dir>/analyze-reports/` 下最大 `round-NN`；默认 `--repo` = `<spec-dir>` 最近的含 `.specify/` 祖先（locus 按仓库根相对路径解析）；退出码封闭：0 = 全部通过、1 = 校验失败（输出失败项与逐条 digest verdict `match`/`stale`/`missing-digest`/`invalid`）、2 = 输入/参数错误（spec 目录、`analyze-reports/` 或目标轮次缺失等）；`--json` MUST 给出结构化判定；满足 Script Interface Contract：`-h/--help`（含 `usage` / `options` / `side-effects` / `exit-codes` 四标签与等价 `-h` 正文）、`--version`（从 `pyproject.toml` 有界读取）、未声明选项非零拒绝（exit 2）。(FR-021)
- **C-20** (checker mechanical coverage): 检查器 MUST 对持久化 ledger/digest 做机械校验并给出程序判决：JSONL 逐行可解析；C-08 最小必填字段；ID 形态 `^[A-Z]-\d{2}$` 与唯一性/不复用；disposition 封闭集与必需 `reason`；C/H-only residue row 集合完整（存在前轮时对比上一轮 open MEDIUM/LOW）；上一轮 ID 无静默丢失；保留已关闭行的表示（`status: "carried"`、disposition 不变）；保留 `fixed` 行携带条目同权威轮条目逐字一致，以及无权威轮分支（携带最近 `fixed` 声明条目 `unverified` / 本轮补交 valid+`match` 条目成为首个权威轮）与 re-anchor 转换（新 valid+`match` 条目取代旧权威轮、Resolved 恢复）的判决；rerun delta 派生（New/Resolved/Carried over 三桶互斥、Resolved 跨轮持久、保留 `rejected` 行排除）；`fixed` 的 digest 存在性与 C-18 的 `match`/`stale`/`missing-digest`/`invalid` 判定；输入不可解析/缺失错误按 C-19 退出码 2 返回。(FR-021)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-16 | FR-012 | digest.json schema/键入断言与同 ID 空间 |
| C-17 | FR-012 | after_text/sha256 复算 fixture |
| C-18 | FR-013 | match / stale / missing-digest / invalid 四态 + 保留 fixed 行携带条目一致（含无权威轮分支与 re-anchor） + 程序判决断言 |
| C-19 | FR-021 | CLI 四选项 + 0/1/2 退出码 + `--help/--version`/未知选项探针 |
| C-20 | FR-021 | 校验项目逐项 fixture（红/绿，含保留已关闭行、无权威轮/re-anchor 与互斥 delta 派生） |
