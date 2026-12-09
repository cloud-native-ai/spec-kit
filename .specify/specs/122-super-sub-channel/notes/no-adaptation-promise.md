# 不承诺全宿主适配读数（T045）

**Date (UTC)**: 2026-12-09
**Task**: T045（US5；FR-029；C-067 / C-078）
**判据**: `research.md`（只读）中不存在「将为 X 适配协议通道」这类承诺句式；未适配的宿主 CLI 保持 stdio 通道，其能力事实只做记录。

## 1. 承诺句式扫描（否定感知，可复算）

检测器 = `tests/contract/test_research_artifact.py::_promise_sentences`：按句切分后匹配承诺模板（`(将|会|承诺|计划|拟|打算|will|shall|MUST) + (为|for) + … + (适配|adapt) + … + (协议通道|protocol channel)`），同一句内出现否定词（不 / not / never / MUST NOT / 不得 / 无 / 不做 / 禁止）则不判为承诺——负向陈述（如「本特性不为这些 CLI 适配协议通道」「上表不构成…承诺」）不应转红。

```
$ /usr/bin/python3 - <<'EOF'
# 导入上述测试模块并调用 _promise_sentences(research.md 全文)
EOF
PROMISE SENTENCES: []
```

- 承诺句计数 = **0**。
- 非盲 + 否定感知复证：种子句「框架将为 claude 适配协议通道。」→ 检出（True）；「本特性不为这些 CLI 适配协议通道。」→ 不检出（True）。

## 2. 事实记录面

```
STATEMENT PRESENT: True        # research.md 含「不做适配承诺」
CLI|claude|in_Q4=True
CLI|codex|in_Q4=True
CLI|opencode|in_Q4=True
CLI|hermes|in_Q4=True
CLI|copilot|in_Q4=True
```

- research.md § Q4 对五个宿主 CLI 只做协议支持现状的事实记录（结构化输出形态 / 服务端协议形态 / SDK 入口 / MCP 面 / 插件面），并写明「本节只做事实记录，不做适配承诺（FR-029）」。
- 未适配的 CLI 保持 stdio：research § Q3.d 的 `qodercli` 实测读数（`channel = stdio`）与 § Q4 的结构性观察（各宿主 CLI 的 ACP 面全部落在不可采纳的 `stdio-protocol` 载体形态）一致——能力事实只进入探测输入，不构成适配承诺或协议优先前提。
- 变更集内的框架面（`shared/`、`skills/`、`scripts/` 及其镜像）以同一检测器扫描：命中 0（T034 `::test_no_adaptation_promise` 对非豁免变更集文件执行同一扫描）。

**结论**：research.md 无适配承诺句式；未适配宿主 CLI 的 stance（保持 stdio 通道、事实只做记录）在位（FR-029 判据满足）。
