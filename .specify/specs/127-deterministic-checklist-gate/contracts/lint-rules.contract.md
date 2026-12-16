# Contract: 三条机械 lint 规则（lint-rules）

**Feature**: 127-deterministic-checklist-gate → Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门）
**FR 覆盖**: FR-009、FR-010、FR-011、FR-012、FR-013、FR-014
**载体**: `scripts/python/validate-checklist.py`（`--lint` 模式实现与常量 owner）与 `shared/guidelines/checklist-methodology.md`（规则叙述/示例 owner）

## 条款

- **C-17** (scope-predicate-extraction): `scope-predicate-drift` 对 FR/SC 定义行与 checklist 项提取三维谓词——`quantifier`（闭含量词短语集 `QUANTIFIERS`：all/every/each/any/no/none/only/both/at least/at most/exactly/always/never/所有/每个/任一/仅/至少/至多/恰好/全部）、`condition`（闭含引导词 `CONDITION_LEADERS`：when/if/unless/whenever/while/only when/only if/except/当/若/除非 引出的从句，裁到逗号/分号/句末）、`subject`（定义行首个规范情态动词之前的主体短语；问句项取首助动词 `QUESTION_AUXILIARIES` 之后至首个 `PREDICATE_LEADERS` 词之前的主体短语；闭集 `QUESTION_AUXILIARIES` = Are/Is/Do/Does/Did/Can/Could/Will/Would/Should/Shall/May/Must/Has/Have/Had（16 项），闭集 `PREDICATE_LEADERS` = defined/define/specified/documented/quantified/clarified/addressed/included/excluded/required/consistent/measurable/measured/covered/identified/validated/verified/tracked/mapped/referenced/resolved/tested/described/listed（24 项））；归一化键 = ASCII 小写、去 Markdown 标记与反引号、空白折叠、去尾标点后的规范化短语集合。 (FR-011)
- **C-18** (scope-predicate-comparison): 比对对 = 同一被引用 FR/SC 与其 checklist 项之间（项内 `FR-nnn`/`SC-nnn`/`Req §...` 锚）以及配对 FR 与其承载 SC 之间（SC 行 `承载：`/`承载` 列表点名的 FR，或 FR 行点名的 SC）；仅当双端在某维均有非空提取值且归一化集合不等时报告 `label=scope-predicate-drift` 的 error finding 并点名源行与目标行；问题式省略/单端缺该维不报；`## Clarifications` 历史行与纯叙述行不参与比对。 (FR-011)
- **C-19** (modal-verb-consistency): `modal-verb-consistency` 依据闭合情态集 `MODAL_VERBS` 与三档强度（强档 `MUST`/`MUST NOT`/`SHALL`/`SHALL NOT`；中档 `SHOULD`/`SHOULD NOT`；弱档 `MAY`）检查 FR/SC 定义行（排除 `## Clarifications`）：定义行缺失规范情态动词或使用小写/混合大小写变体（如 `must`、`Should`）报 finding；FR 与其承载 SC 或引用 checklist 项双端均带规范情态动词且档位不同时报 finding 并点名双方行号；纯叙述行与无规范情态动词的问题式 checklist 项（含句首问句助动词情态）不参与判定。 (FR-012)
- **C-20** (credential-channel-triggers): `credential-channel-cross-reference` 对 FR/SC 定义行（排除 `## Clarifications`）按闭合触发集 `CREDENTIAL_TERMS = {credential, credentials, 凭据}` 与 `CHANNEL_TERMS = {channel, channels, 通道}` 识别触发行（ASCII 大小写不敏感、词边界匹配；CJK 按子串）；触发行内每个被引用的 FR/SC/§ 锚 MUST 可解析，悬空报 finding；不命中触发集的行不产生任何 finding。 (FR-013)
- **C-21** (credential-channel-pairing): 携带 credential 触发词的行引用携带 channel 触发词的行（或反向）构成声明配对；被引用行 MUST 回引引用方（单向缺失报 finding）；若被引用行改引其他互补触发行或自引则报冲突 finding；所有 finding 以 `label=credential-channel-cross-reference` 发出并点名触发行与目标行号。 (FR-013)
- **C-22** (lint-red-green-fixtures): 三条 lint 规则各自至少有一对红/绿 fixture：红 fixture 产生对应规则名 label 的 finding 且以退出码 1 收束，绿 fixture 零 finding 且退出码 0；fixture 经唯一测试入口 `scripts/bash/run-tests.sh` 运行、确定性无网络。 (FR-009, FR-010, FR-014)
- **C-23** (lint-interface-parity): `--lint` 模式沿用校验器的同一位置参数、`--requirements`、`--repo`、`--json`、`-h/--help`、`--version`、未知选项拒绝、退出码 0/1/2 与零写盘契约，并输出同一 JSON 载荷 schema（`checks`/`findings` 的 label 为 lint 规则名）。 (FR-010)
