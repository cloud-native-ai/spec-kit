# Feature Detail: Agent+LLM 执行量化记录(Execution Quant Recording)

**Feature ID**: 059  
**Name**: Agent+LLM 执行量化记录(Execution Quant Recording)  
**Description**: Record per-unit and per-dispatch agent/LLM metrics in per-entry JSON files, with scoring, redaction, bounded reads, and explicit local aggregation.
**Status**: Implemented  
**Created**: 2026-10-16  
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 059（Agent+LLM 执行量化记录(Execution Quant Recording)）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 059（Agent+LLM 执行量化记录(Execution Quant Recording)）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

The engine records per-unit and per-external-dispatch agent/LLM metrics with explicit `not_evaluated` for unavailable values, redaction, size limits, and non-blocking collection. Records now use per-entry JSON files with legacy JSONL retained as a read-only fallback. `collect-dispatch` binds metrics to execution-config snapshots, and `aggregate` produces an explicit, replayable, append-only local counts view without scoring, thresholds, or network transmission.

## Latest Review

2026-11-22 implementation audit: `collect`, `list-records`, `score`, `collect-dispatch`, and `aggregate` are present. Storage is per-entry JSON with legacy JSONL read compatibility; dispatch collection binds config snapshots, and local aggregation is count-only, replayable, append-only, and network-free. The earlier plan-era `records.jsonl`/`scores.jsonl` design and “aggregation is future work” statements are superseded.

- **2026-10-16 implemented via `/speckit.implement`**(Planned → Implemented,DoD Status green):16 任务全 [X];交付 = `scripts/python/exec-quant.py`(collect/list-records/score;D2 采纳窗口 90min、D8 父链归属、D6 origin 白名单、D7 qoder 配置面、D9 64KiB 封顶+凭据脱敏、V8 非阻塞)+ 注册表 1 Class + 4 Objects + h-exec-quant(order 15)+ Binding(all)+ `_ENGINE_SIBLINGS` 追加 + 056 对账面分区 + 72 编译面各 +1 行(431→503/预算 853)+ 契约测试 48 项;GATE-1..6 全绿(`comm -13` 对冻结基线为空、双 validate 0、双镜像 `--check` 0、预算/传播序测试绿);quickstart 五场景实跑留痕(SC-001 恰一条 adopted 记录 / SC-002 未采标记 5、零空缺 / SC-003 零新增失败名 / SC-004 打包零量化条目+凭据值级零命中);运行披露:compile-embeds 读 `.specify` 镜像注册表故注册表投影先行于编译(终态钉不变);US2 born-red 因 T005 引擎一次成型不可后补,以变异演练证明判别力(red-first-evidence.md 第三节)。
- **2026-10-16 planned via `/speckit.plan`**(Draft → Planned):plan.md + Phase 1 产物落盘(data-model 6 实体 / 8 校验规则 V1–V8;contracts 2 份;quickstart 5 场景;feature-ref FR/SC 全映射)。Constitution v1.13.0 动态枚举 16 项全 Pass;同作者委托复评(fresh-context 只读子代理)发现 3 处缺陷(动作名 `list` 与 feedback 既有同名 / union 读取机制误述 / 窗口常量非合法重复),全部属 correction 就地修复并披露于 plan Re-check 行。实测基线:wrap-up 72 面 / 431 非空行 / 预算 853(余量 422);`sync-mirrors --check` 与 `regen-command-copies --check` 均 exit 0。
- requirements + clarify 阶段(2026-10-16):validator exit 0,Feature 登记义务顺延至 clarify 会话补齐(已作为上游偏差披露);clarify 2 问全答(Feature 绑定 = 本 Feature 自身新建落册 / 引擎名定名锁定)。

## Key Changes

1. 新增 scripts 层确定性采集引擎 `exec-quant.py`(定名,clarify Q2 锁定):采集(挂 wrap-up 点,HandlerBinding engine-kind 非阻塞 handler)、列出(单元/类型/时间过滤 + 机器可读)、打分补录三个动作面。
2. 新增执行量化记录与专属 durable 存储:身份三元组 `(unit_id, unit_type, run_id)`,append-only、机器可读,位于项目 memory 层、feedback store 之外,不入打包路径。
3. 三字段组采集契约:agent 程序(宿主可解析时全采,按宿主如实降级)、LLM 详细(候选值/生效值区分,不可得落显式未采标记 `not_evaluated`)、质量(时长/token 自同 run 运行判定记录携带并标注来源,错误次数自声明来源枚举,打分双通道按来源区分)。
4. 新增 probe 注册行(伞形 probe 注册表 scripts 切片 Class + Objects),派生视图重建而非手抄。
5. 非回归与安全边界:既有 feedback / probe / 运行判定行为不变;量化存储结构性排除于打包与上送;凭据型环境值白名单排除 + 记录体尺寸封顶。

## Implementation Notes

- 简报四开放点已于 requirements 阶段以 A1–A4 裁决闭合:单元粒度 = 运行判定同语义三元组,不细化到子步骤;存放 = 独立 durable 存储不入 feedback store;触发 = 既有 wrap-up probe 挂点(零新增每命令模板面、零新增确认门);打分 = 用户手动 + 运行判定推导并存、按来源区分。
- A6 组合裁决:与运行判定并行携带、标注来源,不重复测量;运行判定记录的 schema 与改进流程契约不变,其记录仍是时长/token 的唯一权威。
- 采集可行性锚点(2026-10-16 同机实测,dated record 仅作可行性输入):agent 程序信息可全采;LLM 详细分级可采——env 端点变量均为候选而非生效,生效端点仅记可判定证据,未设置的 reasoning effort 不可测得,落显式未采标记。
- 采集非阻塞:采集失败不使单元运行失败或劣化,失败在运行输出可见(同 feedback 非阻塞语义)。
- Current storage follows the conflict-free store pattern: one JSON file per record, legacy JSONL as a read-only fallback, and no shared mutable aggregate rewritten by concurrent runs.
- `collect-dispatch` records only external dispatches and binds each record to an execution-config snapshot; `aggregate` derives local counts without altering the source records.
- Unavailable values remain `not_evaluated`; collection failures stay visible but non-blocking, and sensitive values are redacted.

## Future Evolution Suggestions

- Richer scoring models and visualization without changing the count-only local aggregate boundary.
- Record retention and cleanup policies for the per-entry store.
- Optional sub-step granularity when a unit requires more than one execution record.

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/059-exec-quant-recording.md

## Related Specifications/Requirements

- .specify/specs/059-exec-quant-recording/requirements.md(本 Feature 首个规格)
  Quality Checklist: .specify/specs/059-exec-quant-recording/checklists/requirements.md
- .specify/specs/059-exec-quant-recording/plan.md + Phase 1 产物(data-model.md / contracts/ / quickstart.md / feature-ref.md)
- Related Features: 056 Probe-Handler 体系(采集挂点与 HandlerBinding 注册契约的承载基础设施,消费关系非归属)、055 冲突无关的 Feedback/Memory 存储(存储层先例,量化存储独立于 feedback store)。
- Cross-reference: Feature 061 子代理 CLI 配置管理与按派发量化（requirement 061, Draft 2026-10-18）——把 exec-quant 扩到 `schema_version=2`、`unit_type=agent` 与 `collect-dispatch`，并新增配置组与退出码；059 的既有 unit 记录行为与状态不变（保持 Implemented）。

## Status Tracking

- **Draft**: requirement 059 已澄清,validator exit 0,注册行与本详情文件已落册(2026-10-16)。
- **Planned**: plan.md + Phase 1 产物落盘,Constitution Check 无未证成 Fail(2026-10-16)。
- **Implemented**: (current) tasks.md 16 任务零未勾 `[ ]`;verification.md 逐 SC 记录状态(2026-10-16)。
- **Ready for Review**: deferred 解决/豁免;review 证据产出。
- **Completed**: 最终验收。
