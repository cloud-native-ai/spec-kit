# Contract: OSOT 单一 owner、指针接线、coverage 命令修正与分发（owner-and-wiring）

**Feature**: 126-analyze-report-persistence → Feature 126 Analyze Report Persistence（分析报告持久化）
**FR 覆盖**: FR-014, FR-015, FR-016, FR-017, FR-018, FR-019
**载体**: `shared/definitions/analyze-report-definitions.md`；`skills/internal/analyze-artifacts/**`；`templates/commands/analyze.md`；`skills/external/sdd-loop-driver/references/{stage-prompts,dispatch-recipes}.md`；`docs/reference/commands/analyze.md`

本契约固定持久化契约的唯一 owner 文档、消费面指针形态、既有 owner 边界、`--spec-dir` 接口修正、driver 接线与框架源分发。

## 条款

- **C-21** (single owner document): report/ledger/digest 的完整规范正文（路径约定与文件拼写、ledger 字段与最小记录 schema、stable ID 规则、disposition 封闭词表与残留规则、跨轮次规则与 round record 字段、after-text digest 契约与核对规则、只读例外）MUST 拥有恰一个权威 owner 文档：`shared/definitions/analyze-report-definitions.md`（镜像 `.specify/shared/definitions/analyze-report-definitions.md` 经 `scripts/python/sync-mirrors.py` 生成、byte-identical、不手改）；全仓定义点计数 MUST = 1（计数单元、五组契约签名字面、检索表面集与排除清单的机械谓词归 `requirements.md` FR-014；镜像、dated 设计来源 [含本规格 `requirements.md`、`contracts/`、`data-model.md`]、per-tool 副本与 guard copy 不计入）；owner 页 MUST 自声明其拥有的面并遵守双语表达、Ground Naming 与既有 `shared/definitions/*.md` 跨文件扫描约束（不引入决策批节标题、Close-out owner 标题、三层分类标记或新增 blocking 确认门措辞）；新增目录种类 `<spec-dir>/analyze-reports/` MUST 在同一变更内按 `shared/guidelines/directory-governance.md` §3 登记到 Feature specs 目录地图 `shared/definitions/framework-map.md` 的 Feature specs 行（镜像 `.specify/shared/definitions/framework-map.md` 经 `sync-mirrors.py` 生成，只做该行指针注记、不改既有规则正文）。(FR-014)
- **C-22** (pointer-only consumer surfaces): `skills/internal/analyze-artifacts/SKILL.md`、其 `references/`、`templates/commands/analyze.md`、`skills/external/sdd-loop-driver/references/stage-prompts.md`、`references/dispatch-recipes.md`、`docs/reference/commands/analyze.md` MUST 以路径/锚点引用 owner 文档，MUST NOT 复述规则表、封闭词表或字段枚举；分析消费面保留的 “findings JSONL” 措辞 MUST 指向真实落盘 ledger（`round-<NN>/findings.jsonl`）。(FR-014)
- **C-23** (existing owner boundaries and minimal read-only alignment): 既有 owner 边界 MUST 保留：`skills/internal/analyze-artifacts/` 继续拥有检测 passes、severity 推导、验证波方法与报告版式；`dispatch-recipes.md`/`efficiency-model.md` 继续拥有并发波、确定性归并与测试预算；既有 `shared/definitions/` 与 `shared/workflow/` 页正文不被改写（只允许指针加法与守卫钉值同步）。与持久化直接冲突的只读表述（`skills/internal/analyze-artifacts/SKILL.md` 的 sanctioned exception 句与 `references/validation-and-report.md` §6 的 “No file writes.” 句）MUST 以最小指针加法对齐到 owner 文档的只读例外（分析对象产物仍严格只读、获准写面指向 owner），且 MUST NOT 改写检测/severity/验证波方法正文或破坏既有测试钉值（`strictly read-only on artifacts` / `wrap-up engine entries` / 报告表列与传播面短语等）。(FR-015)
- **C-24** (coverage command CLI alignment): analyze 各规范面中的覆盖核算命令 MUST 使用 `scripts/python/account-clause-coverage.py` 实际接受的参数形态，唯一接口事实源 = 该引擎 argparse 声明与 `--help`（接受可选位置参数 `target` 或 `--spec-dir <spec-dir>`；`--spec` 触发 exit 2 `error: unrecognized option: --spec`）；全 analyze 面 MUST 统一采用 `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>`（只读、不传 `--freeze`）；`--spec-dir` MUST 同时满足既有 `tests/contract/test_clause_coverage.py::test_c5_analyze_skill_runs_the_accountant_as_a_fixed_read_only_step` 的 `--spec` 子串断言与 `--freeze` 禁止断言，该既有断言 MUST NOT 被削弱或改写；陈旧 `--spec <spec-dir>` 形态 MUST 从所有 analyze 面（源技能、镜像、命令模板与全部 per-tool 副本）清除，计数 = 0（2026-12-16 实测 7 文件）；确定性守卫 MUST 校核命令参数形态可被引擎解析（非 exit 2 参数错误）。(FR-016)
- **C-25** (driver wiring): `skills/external/sdd-loop-driver/references/stage-prompts.md` 的 analyze 阶段产物核验与 `references/dispatch-recipes.md` 的 analyze 门说明 MUST 改为指向 `<spec-dir>/analyze-reports/round-<NN>/` 最新轮次（现存 `round-NN` 最大编号）的持久化 `report.md` 与 `findings.jsonl`（按 C-21 owner 的路径指针与轮次定位规则）；阶段日志可保留为补充而不再是唯一产物；analyze 仍对分析对象产物只读（不要求 analyze 修改分析对象产物）并说明获准写面；driver 文案 MUST NOT 复述 ledger schema 或字段枚举。(FR-017)
- **C-26** (framework-source distribution): 对下游生效的改动 MUST 落框架源——`skills/internal/analyze-artifacts/**`、`skills/external/sdd-loop-driver/**`、`templates/commands/analyze.md`、`shared/definitions/analyze-report-definitions.md`、`scripts/python/analyze-report-check.py`、`docs/reference/commands/analyze.md`；运行期镜像与 per-tool 副本 MUST 由既有 `scripts/python/sync-mirrors.py` 与 `scripts/python/regen-command-copies.py` 生成（byte-identical、不手改）；`specify init` 既有复制路径（templates / skills / shared / scripts）负责把改动带到下游项目；MUST NOT 手改镜像或 per-tool 副本。(FR-018)
- **C-27** (live copy sync and docs alignment): 收尾时本仓 live 副本（`.specify/skills/internal/analyze-artifacts/**`、`.specify/skills/sdd-loop-driver/**`、`.specify/shared/` 对应镜像与全部 per-tool 命令副本）MUST 与框架源经生成器同步且一致；`docs/reference/commands/analyze.md` 与持久化冲突的表述（如 “Strictly read-only — does not modify any files”）MUST 对齐 owner 规则（只读于分析对象产物 + 声明写面指针），并保留 Readers/Reading scenario 声明；既有 spec 目录（125 及更早）MUST NOT 被改写。(FR-019)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-21 | FR-014 | owner 页在位、镜像 byte-identical、定义点机械检索计数 = 1（FR-014 谓词）；`analyze-reports/` 已登记 framework-map Feature specs 行 |
| C-22 | FR-014 | 消费面只含路径/锚点指针、无规则表复述检索 |
| C-23 | FR-015 | 既有守卫回退零、owner 页仅指针加法 diff |
| C-24 | FR-016 | 7 文件陈旧形态计数 0、引擎参数接受、既有守卫绿 |
| C-25 | FR-017 | driver 文案定位最新持久化 report/ledger、无 log-only 唯一措辞 |
| C-26 | FR-018 | 生成器 check rc 0 无新增漂移 + fresh init 断言 |
| C-27 | FR-019 | 镜像 parity 校验 + docs 表述与 owner 对齐 |
