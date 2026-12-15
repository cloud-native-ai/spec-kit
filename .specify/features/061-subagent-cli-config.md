# Feature Detail: 子代理 CLI 配置管理与按派发量化

**Feature ID**: 061  
**Name**: 子代理 CLI 配置管理与按派发量化（Subagent CLI Config Management & Per-Dispatch Quantification）  
**Description**: 为子代理派发补齐配置分层解析、CLI 能力校验与按派发量化记录——让 `_defaults.yaml / configs/<slug>.yaml / 内联参数` 真正生效，并让每次派发落一条带 `config_id` 的 `agent:<slug>` 记录  
**Status**: Implemented  
**Created**: 2026-10-18  
**Last Updated**: 2026-10-18

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 061（子代理 CLI 配置管理与按派发量化（Subagent CLI Config Management & Per-Dispatch Quantification））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 061（子代理 CLI 配置管理与按派发量化（Subagent CLI Config Management & Per-Dispatch Quantification））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

060 已定义 Agent 三层分类法与外部派发契约，并在 `.specify/agents/execution/configs/` 预留 `model / reasoning_effort / context_window / extra_flags` schema，但无解析、校验、透传实现——配置写了不生效。059 已实现 `exec-quant.py` 的单元级量化，但 `collect_llm()` 只硬编码 qoder 宿主机配置面适配器，无法区分不同子代理/不同 CLI 配置，也没有「声明配置 vs 实测生效值」的区分。

本 Feature 补齐两件事：**子代理命令行工具配置管理**与**每次派发一条量化记录**。配置按 `_defaults.yaml < configs/<slug>.yaml < 内联 dispatch 参数` 三层合并，按 CLI 能力矩阵校验并产出可复现的 effective config、`config_id`、`source_chain`、`cli_args` 与配置快照；派发后 `collect-dispatch` 以 `unit_id=agent:<slug>`、`run_id=派发 label` 落一条记录，按 `auto / declared / qoder-settings / none` 解析量化方法并将声明值与实测值分开标注。

## Latest Review

2026-10-18：implement 完成。33/33 tasks `[X]`；verification.md 的 SC-001..SC-006 全部 pass；GATE-1..7 全部通过（最终全量 24 failed / 3417 passed / 1 skipped，与冻结基线逐名零差异；7 个既有 `test_exec_quant_engine.py` 失败逐项对账为 unchanged）；生成三连零 NEW drift，8 对源↔镜像字节一致，`## Wrap-up` 零改动；运行时默认层 `.specify/agents/execution/configs/_defaults.yaml` 已播种且幂等；T030 驱动重读结论为兼容（直接 runner 不经过 run-agent，preflight ④ 新语义不阻断）。S6 真实派发未执行（授权门）。

## Key Changes

1. 新增 `scripts/python/execution-config.py`（stdlib-only）：`resolve / validate / list-configs`，三层合并、覆盖/清除/冲突拒收、CLI 能力矩阵、`config_id` 与配置快照。
2. 新增默认层 `.specify/agents/execution/configs/_defaults.yaml`，由 `templates/execution-config-defaults.yaml` 在 `specify init` 时播种（只在缺失时复制，永不覆盖）。
3. `exec-quant.py` 升级 `schema_version=2`：新增 `unit_type=agent`、`collect-dispatch`、`config` 组、`quality.exit_code`、`configured` provenance 与 `--unit-type agent` / `--config-id` 查询。
4. run-agent 派发前解析并展示配置、external 以 `-- <cli_args>` 透传、派发后非阻塞采集；dispatch-preflight ④ 改为校验已解析配置。
5. 真源扩格：create-agent 的 execution-config reference 承载分层/量化/默认层/能力矩阵/快照语义；subagent-definitions 增补三层配置与量化指针；qoder-cli 与 templates-and-agents 文档补录已验证事实。

## Implementation Notes

- CLI 能力矩阵在解析引擎内拥有唯一 owner；文档只引用、不复制表格。
- qodercli 支持 `--model / --reasoning-effort / --context-window` 全量；claude 仅 external + `declared / none`（显式旗标值被拒，`declared` 当前不可达；见 plan Phase 0 裁定 3）；codex/opencode 的 external stream-json 未验证 → 拒收并留扩展点。
- 量化非阻塞、append-only、凭据脱敏、64 KiB 单记录封顶沿用 059。
- stream-json 的 usage/duration 字段未经本机验证：存在才取，否则显式未采集，不猜测事件格式。
- 本特性会修改 run-agent / preflight / exec-quant，而无人值守驱动循环依赖这些面派发后续阶段；implement 后必须重新读取更新后的派发契约再派发 review。

## Future Evolution Suggestions

- 将配置与量化接线扩展到 create-team / run-team（本期显式排除）。
- 在 codex / opencode 的 stream-json 能力完成验证后登记旗标与 external 派发。
- 增加跨 run 聚合与配置维度的报表（本期只做记录，不做分析）。

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/061-subagent-cli-config.md`
- 需求简报（终态权威文档）: `/tmp/061-subagent-cli-config-brief.md`

## Related Specifications/Requirements

- `.specify/specs/061-subagent-cli-config/requirements.md`（本 Feature 首个规格）
  Quality Checklist: `.specify/specs/061-subagent-cli-config/checklists/requirements.md`
- Related Features: 060「驱动子代理」机制的技能化分解与公用化（Agent 三层分类法、Execution 拓扑声明与外部派发契约；本特性在其上补配置解析与按派发量化）、059 Agent+LLM 执行量化记录（exec-quant 引擎、存储与 wrap-up 挂点；本特性扩到 `unit_type=agent` 与 `collect-dispatch`）。
- Related Feature: 064 Subagent 并发归属、CLI 能力档案与生命周期解耦——064 的 CLI 能力档案只记录观测行为，派发资格/旗标/支持集仍以本 Feature 的 `CAPABILITY_MATRIX` 为唯一 owner；两者冲突时以矩阵为准，档案记录观测并产生反馈。

## Status Tracking

- **Draft**: requirements 已澄清（5 问全答，validator exit 0），注册行与本详情文件已落册（2026-10-18，clarify 会话顺延登记）。
- **Planned**: plan.md + Phase 1 产物落盘，Constitution Check 无未证成 Fail（2026-10-18；同作者门两 fresh-context 复核完成，corrections 已修，decisions 已记录）。
- **Implemented**: tasks.md 零未勾 `[ ]`；verification.md 逐 SC 记录状态。（2026-10-18 达成：33/33 `[X]`，SC 6/6 pass，GATE-1..7 pass）
- **Ready for Review**: deferred 解决/豁免；review 证据产出。
- **Completed**: 最终验收。
