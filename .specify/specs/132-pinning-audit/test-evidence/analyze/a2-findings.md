# analyze-a2 findings — 132-pinning-audit

- line: `132-pinning-audit`
- run: `r20261218T024023Z-132a`
- package: `analyze-a2`（executor_id `132-pinning-audit-analyze-a2`）
- round: 1
- flow_class: execution
- read_domain: `.specify/specs/132-pinning-audit/plan.md` · `.specify/specs/132-pinning-audit/data-model.md` · `.specify/specs/132-pinning-audit/quickstart.md` · `.specify/specs/132-pinning-audit/feature-ref.md` · `.specify/specs/132-pinning-audit/research.md`
- write_surface: `.specify/specs/132-pinning-audit/test-evidence/analyze/a2-findings.md`
- severity_counts: CRITICAL=0 · HIGH=1 · MEDIUM=2 · LOW=2（共 5 条：a2-F001…a2-F005）
- anomaly: 未发现异常

## Passes Run & Sampling

检测 passes（只读；判定依据仅限读域 5 文件；不修改任何产品工件）：

- A duplication — 运行；读域内重复出现的镜像基线读数（`research.md` M-02/M-03 ↔ `plan.md` Mirror Obligations ↔ `feature-ref.md` 镜像映射 ↔ `quickstart.md` S-2）逐项一致，属 dated record/引用形态，未触发 stale-copy 报告。
- B ambiguity — 运行；读域 5 文件 grep 无 `TODO` / `TKTK` / `???` / `FIXME` / `XXX` 占位符。
- C underspecification — 运行；产出 a2-F003、a2-F005。
- D constitution alignment — 跳过：`.specify/constitution.md` 在读域外（brief 标注 constitution 对 a1/a2 为域外），未作判定。
- E coverage gaps（读域内）— 运行；`feature-ref.md` 的 FR→条款映射 20 行覆盖 FR-001…FR-020，条款并集覆盖 C-01…C-33 全 33 条；SC→证据映射 10 行覆盖 SC-001…SC-010；`quickstart.md` 覆盖 S-1…S-5；读域内无覆盖缺口。requirements.md / tasks.md 与条款覆盖会计在读域外；`account-clause-coverage.py` 是 brief 列明的包 a3 额外义务，本包 a2 不承担、未运行。
- F inconsistency — 运行；产出 a2-F001、a2-F002、a2-F004。
- G feature relevance / accuracy — 运行（仅读域内元数据）：读域 5 文件对 Feature 132 ID/名称、绑定 Feature 120、`Draft → Planned`、`Total Features 124` 相互一致；`.specify/features.md` / `.specify/features/<ID>.md` 在读域外，未裁决（cross-domain）。
- H checklist pass — 跳过：读域不含 `checklists/*.md`。
- I decision tension records — 运行；确定性读数 `python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → rc 0，`status: ok`，6 个 label 全部 pass（count 0：`dtr-anchor` / `dtr-section-missing` / `dtr-record-incomplete` / `dtr-tension-id` / `dtr-rejected-form` / `expected-sacrifice-unmapped`），`scanned: 450 lines, 3 record(s)`，`channel: value_domain=HIGH-or-0, high=0`，0 error / 0 warning；`plan.md` 中 `## Decision Tensions`（T-001…T-003）是 `## Constitution Check` 的直接后继并后接 `## Project Structure`，字段完整。

其他只读抽样读数（工具输出仅作读数；凡涉及读域外内容者不构成对读域外文件的判定）：

- `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/132-pinning-audit --repo .` → rc 0，`decision=pass`，`errors=0`，`advisories=129`（两类：`missing-path`、`external-clause`），summary `fr=20 / sc=10 / tasks=48 / clauses=33 / files=13`。
- 读域内计数复算：`data-model.md` `### E-` 11 行、`- **I-` 13 行、`- **V-` 16 行；`plan.md` `### T-` 3 行；`feature-ref.md` `| FR-` 20 行、`| SC-` 10 行、交付根 17 行、镜像映射 7 行、跨特性 5 行；`plan.md` Constitution Check 表 26 行（I…XXVI）；以上与 `plan.md` §Phase 1 摘要声明计数（11/13/16、4 契约 33 条款、17 delivery roots、7 mirror rows、20 FR / 10 SC rows、5 scenarios）一致。
- 读域 5 文件间术语/键集抽查（11 键 / 必填 7 键、10 标签、2 kinds、2 forms、3 族、5 条 non_observable、四态退出码 0/1/2/3、C-01…C-33 合同区间归属、E-5a/E-5b 分组与锚点、quickstart 命令 `declaration_reader.py --action get --fact … --repo …` 的 CLI 形态与 `--help` 一致）除下列 findings 外一致。

## Findings

### a2-F001 · HIGH · inconsistency
- id: a2-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/data-model.md:64`, `.specify/specs/132-pinning-audit/data-model.md:138`, `.specify/specs/132-pinning-audit/data-model.md:18`, `.specify/specs/132-pinning-audit/data-model.md:77`, `.specify/specs/132-pinning-audit/data-model.md:120`
- statement: 同一谓词「主 `site` 不在 `sites` 内」被两条规则归入两个不同 finding 标签：E-5a 判为 `emphasis-incomplete`，而 E-1 把「含主 `site`」列为 `sites` 字段约束、V-03 对同一条件判「违规」，且 E-6 将字段矩阵违规定义为 `invalid-declaration`（I-01 要求畸形约束合并为恰一条 `invalid-declaration`），二者互不相容。
- evidence:
  - `data-model.md:64`：「…主 `site` 不在 `sites` 内 → `emphasis-incomplete`；…」
  - `data-model.md:138`：「**V-03** — `form=pointer` 缺 `owner` → 违规；`kind=pin` 带 `sites` → 违规；`kind=emphasis` 缺 `sites` / `sites` 少于 2 项 / 含空项 / 主 `site` 不在 `sites` → 违规。」
  - `data-model.md:18`：「`sites` | iff `kind=emphasis` | `\|` 分隔的 ≥2 个 locator，无空项，含主 `site`；`kind=pin` 禁止」
  - `data-model.md:77`：「`invalid-declaration`（语法/字段矩阵违规，一块一条、消息列全部违规；或邻接性不符；锚在该声明）」
  - `data-model.md:120`：「**I-01** — 一块一条声明；畸形约束合并为恰一条 `invalid-declaration`，消息列出全部违规。」
- propagation_surface: `scripts/python/pin-audit.py`（标签发射决策）、`tests/contract/test_pin_audit_engine.py`（标签断言）；`contracts/` 在读域外，是否另有裁决未核（cross-domain）。

### a2-F002 · MEDIUM · inconsistency
- id: a2-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/research.md:21`, `.specify/specs/132-pinning-audit/research.md:31`, `.specify/specs/132-pinning-audit/plan.md:48`, `.specify/specs/132-pinning-audit/plan.md:359`
- statement: 「基线已知红项」的枚举与同文件 M-10 及 plan F-10 实测不一致：`research.md:31` 只列 `test_pinning_distribution.py` 两测并称「二者」，而 M-10（`research.md:21`）与 F-10（`plan.md:359`）另记录 `tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members` 在 plan 起点基线已红。
- evidence:
  - `research.md:31`：「**基线已知红项（不计入本特性回归）**：`tests/contract/test_pinning_distribution.py` 的 `test_framework_map_rows`（…）与 `test_container_audit_empty_delta`（…）。二者在 plan 起点基线即红；…」
  - `research.md:21`（M-10）：「…`tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members` 相对其基线 diff 2900 路径（含 4 条 scanner-like，基线已红）；…」
  - `plan.md:48`（PA7）：「…既有基线红项（`test_pinning_distribution.py` 两测）不修复、不新增失败名（`research.md` R8、C-31/C-32）。」
  - `plan.md:359`（F-10）：「coincidental `tests/contract/test_stateful_skill_surfaces.py:466,508` — reason: 该容器审计在 plan 起点已红（baseline diff 2900 路径、4 条 scanner-like，含 4 个既有脚本）；新增脚本只落在同一已红断言内，测试名不变；121 规格目录不改写。」
- propagation_surface: `plan.md` PA7 → 实现起点冻结基线失败名集合期望（`tasks.md` / `verification.md` 的 SC-007 证据）。

### a2-F003 · LOW · underspecification
- id: a2-F003
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/data-model.md:149`, `.specify/specs/132-pinning-audit/research.md:38`, `.specify/specs/132-pinning-audit/data-model.md:44`
- statement: research R4 要求的启动校验条件「`instruction_surface` 在场」未出现在 data-model V-14 的校验枚举中（V-14 的「缺键」是否覆盖 statement 子键在 data-model 内未定义），且 R4 的 closed-set 相等断言/失配条件同样不在 V-14 清单内（仅见 E-8 / I-08 / PA4）。
- evidence:
  - `research.md:38`（R4）：「`pinning-scan-surface` 事实在启动时校验 `rule` = [[STR-003]]、`families` 非空且每项带 `name`/`source`/`runtime`、`instruction_surface` 在场、`exclusions` 至少 3 条、`non_observable` 恰 5 条；任一违背 → 退出 2。」
  - `data-model.md:149`（V-14）：「**V-14** — 事实加载与结构校验在审计前完成：缺键 / `rule` 非 [[STR-003]] / 家族为空 / 家族行缺 `name`/`source`/`runtime` / `exclusions` 少于 3 条 / `non_observable` ≠ 5 → 退出 2 且不输出读数。」
  - `data-model.md:44`（E-3）：「`pinning-scan-surface.yaml`（[[STR-004]]） | `mapping` | `rule` = [[STR-003]]、3 族 source/runtime、`instruction_surface` = `.specify/instructions.md`、至少 3 条 `exclusions`、5 条 `non_observable`」
- propagation_surface: `scripts/python/pin-audit.py`（启动事实校验）、`tests/contract/test_pin_audit_declarations.py`（漂移反例）；`contracts/` 在读域外，是否已钉住未核（cross-domain）。

### a2-F004 · MEDIUM · inconsistency
- id: a2-F004
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/data-model.md:75`, `.specify/specs/132-pinning-audit/data-model.md:64`, `.specify/specs/132-pinning-audit/data-model.md:77`
- statement: E-6 将声明类 finding 的 `identity` 一概定义为「声明 site locator」，而 E-5a 为 `emphasis-incomplete` 的「`sites` 列出的站点无 pin 声明」子情形指定 `identity = 该缺失站点条目`（并非该 emphasis 声明的 site locator），E-6 未记录该例外，同一字段存在两个取值规则。
- evidence:
  - `data-model.md:75`（E-6）：「| `identity` | 声明类 finding 为声明 site locator；`unreadable-carrier` 为 `—` |」
  - `data-model.md:64`（E-5a）：「…`sites` 列出的站点无 pin 声明 → `emphasis-incomplete`（identity = 该缺失站点条目）；…」
  - `data-model.md:77`（E-6 锚点）：「…`emphasis-incomplete`（E-5a 三种情形；锚在相关 emphasis 声明）；…」
- propagation_surface: `scripts/python/pin-audit.py`（`findings[].identity` 输出）、`tests/contract/test_pin_audit_engine.py`（identity 断言）。

### a2-F005 · LOW · underspecification
- id: a2-F005
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/data-model.md:91`, `.specify/specs/132-pinning-audit/quickstart.md:85`, `.specify/specs/132-pinning-audit/plan.md:77`
- statement: 固定缺席陈述被要求「同时含英文句与中文句」，但读域内只给出中文逐字文案（`声明缺席既非遵从也非缺陷；本审计只观测交付面`），英文固定句的逐字文本在读域内未给出，域内无法判定其可测断言。
- evidence:
  - `data-model.md:91`：「…文本形态含 `scope:`、`declarations:`、`findings:`、`budget:`、`exceptions:`、`unreadable:`、`not observable:` 清单与固定缺席陈述（同时含英文句与中文句 `声明缺席既非遵从也非缺陷；本审计只观测交付面`）。…」
  - `quickstart.md:85`：「…文本输出含五条 `not observable` 与缺席陈述「声明缺席既非遵从也非缺陷；本审计只观测交付面」；…」
  - `plan.md:77`（Constitution Check XV）：「…缺席陈述双语可见；…」
- propagation_surface: `scripts/python/pin-audit.py`（文本输出固定陈述）、`tests/contract/test_pin_audit_engine.py`（文本/诚实腿断言）；`contracts/` 与 120 owner 页在读域外，是否已给英文逐字未核（cross-domain）。

## Severity Summary

| Severity | Count | Finding IDs |
|----------|-------|-------------|
| CRITICAL | 0 | — |
| HIGH | 1 | a2-F001 |
| MEDIUM | 2 | a2-F002, a2-F004 |
| LOW | 2 | a2-F003, a2-F005 |

- 共 5 条发现：未发现 CRITICAL；发现 HIGH 1 条（a2-F001）。
- 本包只做检测，未执行独立验证波（validation wave）；按 SKILL §7，CRITICAL/HIGH 的确认由后续验证波负责。
- 异常行：未发现异常。
