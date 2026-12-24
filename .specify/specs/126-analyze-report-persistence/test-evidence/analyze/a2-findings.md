# Analyze Findings — 126-analyze-report-persistence / analyze-a2

- **Line / Run / Package**: `126-analyze-report-persistence` / `r20261216T075255Z-126a` / `analyze-a2` (round 1)
- **Date**: 2026-12-16
- **Read domain (5 files)**: `plan.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `research.md` under `.specify/specs/126-analyze-report-persistence/`
- **Methodology owners (口径)**: `.specify/skills/internal/analyze-artifacts/SKILL.md`, `references/detection-and-severity.md`, `references/validation-and-report.md`
- **Cross-domain note**: `requirements.md`, `contracts/`, `tasks.md`, `checklists/`, `.specify/features*`, `.specify/constitution.md` and `test-evidence/*` contents are outside this package's read domain (`cross-domain`); they are not used as judgment basis for any finding below.
- **Counts**: CRITICAL **0** · HIGH **0** · MEDIUM **7** · LOW **4** (total **11**)
- **Pass coverage**: A (duplication) none; B: F005; C: F006, F011; D (constitution) none detectable within domain (constitution.md cross-domain); E/F: F001–F004, F007–F010; G (feature linkage) cross-domain (registry outside read domain); H (checklist) cross-domain (checklists/ outside read domain); I (decision tensions) no defect found (T-001…T-004 complete, correctly anchored, ids sequential).

## a2-F001 — [F] MEDIUM — SC-003 证据映射写 digest verdict「三态」，漏 `invalid`

- **id**: `a2-F001`
- **severity**: MEDIUM
- **category**: F
- **artifact**: `.specify/specs/126-analyze-report-persistence/feature-ref.md:83` (SC-003 row)
- **claim**: SC-003 的证据映射只列 digest 三态（`match`/`stale`/`missing-digest`），漏掉 design 封闭四值 verdict 中的 `invalid`，与 data-model、plan、quickstart 的四值判定不一致。
- **locations**: `.specify/specs/126-analyze-report-persistence/feature-ref.md:83`; `.specify/specs/126-analyze-report-persistence/data-model.md:126,187`; `.specify/specs/126-analyze-report-persistence/plan.md:17`; `.specify/specs/126-analyze-report-persistence/quickstart.md:54-55`
- **evidence**: feature-ref.md:83 = `| SC-003 | 检查器 fixture 输出（match/stale/missing-digest 三态 + 退出码/结构化判定）（C-16…C-20） |`；data-model.md:126 = `verdicts | 封闭四值 | match / stale / missing-digest / invalid`；data-model.md:187 = `V-03：digest fixture 断言 match / stale（…）/ missing-digest / invalid 四态`；plan.md:17 = `--json 含逐条 verdict match/stale/missing-digest/invalid`；quickstart.md:55 = `match/stale/missing-digest/invalid`。
- **propagation_surface**: `SC-003 evidence → verification/guard fixtures (invalid-state coverage)`

## a2-F002 — [F] MEDIUM — `越界` stale 触发条件在 fixture 矩阵/摘要中缺失，且「四条件」与 5 种失败形态不匹配

- **id**: `a2-F002`
- **severity**: MEDIUM
- **category**: F
- **artifact**: `.specify/specs/126-analyze-report-persistence/data-model.md:174` (I-11)
- **claim**: I-11 把 `越界` 列为 `stale` 触发条件（共列 5 种失败形态）却写「四条件全真 → match」；V-03 的 stale fixture 列表、plan Summary 与 research Q9 只列 4 种且均漏 `越界`，guard 可能缺越界用例。
- **locations**: `.specify/specs/126-analyze-report-persistence/data-model.md:174,187`; `.specify/specs/126-analyze-report-persistence/plan.md:17`; `.specify/specs/126-analyze-report-persistence/research.md:126`
- **evidence**: data-model.md:174 = `文件缺失/行漂移/越界/文本不同/sha256 矛盾 → stale；四条件全真 → match`；data-model.md:187 = `stale（文件缺失、行漂移、文本变化、sha256 矛盾）`（无越界）；plan.md:17 = `文件缺失/行漂移/文本不同/sha256 矛盾判 stale`；research.md:126 = `文件缺失/行漂移/文本不同/sha256 矛盾 → stale`。
- **propagation_surface**: `guard fixtures (V-03) → SC-003 verification`

## a2-F003 — [F] MEDIUM — research.md 正文无 M-10 / C-D5 标签，但 plan 多处声称覆盖 M-01…M-10、C-D1…C-D5

- **id**: `a2-F003`
- **severity**: MEDIUM
- **category**: F
- **artifact**: `.specify/specs/126-analyze-report-persistence/research.md:5` (header range claim)
- **claim**: plan 多处把 `M-01…M-10、C-D1…C-D5` 归给 `research.md`，但 research.md 正文只定义 M-01…M-09 与 C-D1…C-D4 标签，无 M-10 / C-D5 条目；research.md:5 只把该范围归给 `test-evidence/research-measurements.txt`（cross-domain raw file）。
- **locations**: `.specify/specs/126-analyze-report-persistence/research.md:5,10,17,62,96,111`; `.specify/specs/126-analyze-report-persistence/plan.md:53,72,152,399`
- **evidence**: research.md body labels observed = `M-01`(10), `M-02 + C-D1`(17), `C-D2`(21), `M-03`(28), `M-04`(40), `M-05`(54), `C-D4`(62), `M-06`(70), `M-07`(82), `C-D3`(96), `M-08`(102), `M-09`(111) — `grep -nE 'M-[0-9]{2}|C-D[0-9]' research.md` 无正文 `M-10` / `C-D5` 定义行；plan.md:399 = `| Research | research.md | Q1–Q9 + M-01…M-10 + C-D1…C-D5 |`；plan.md:53 = `（research.md M-01…M-10、C-D1…C-D5）`。
- **propagation_surface**: `plan → tasks/review provenance citations (PA10 / Constitution VIII)`

## a2-F004 — [F] LOW — Inherited Blockers 读数「六份候选的详情」与实际「五份详情」不一致

- **id**: `a2-F004`
- **severity**: LOW
- **category**: F
- **artifact**: `.specify/specs/126-analyze-report-persistence/plan.md:376` (Inherited Blockers reading)
- **claim**: plan 称「六份候选的详情均无 `## Deferred` 节」「六份详情/详情候选」，但六候选之一是 105 且同文与 research 均明言 105 无独立详情文件，实际详情只有五份（research 称「五份详情」）。
- **locations**: `.specify/specs/126-analyze-report-persistence/plan.md:371,376,383`; `.specify/specs/126-analyze-report-persistence/research.md:112`
- **evidence**: plan.md:376 = `六份候选的详情均无 ## Deferred 节`；plan.md:383 = `六份详情/详情候选均无 ## Deferred`；plan.md:371 = `105：…（无独立 105 详情文件；features.md 105 行 Details 指向 024 详情）`；research.md:112 = `五份详情均无 ## Deferred 节`。
- **propagation_surface**: `plan → verification/review traceability (Inherited Blockers evidence, M-09)`

## a2-F005 — [B] MEDIUM — quickstart `<spec-dir>` 占位符在 S-1 与 S-3 指代不一致（路径重复前缀）

- **id**: `a2-F005`
- **severity**: MEDIUM
- **category**: B
- **artifact**: `.specify/specs/126-analyze-report-persistence/quickstart.md:44` (S-3 command)
- **claim**: S-1 把 `<spec-dir>` 定义/示例为完整路径 `.specify/specs/126-analyze-report-persistence`，而 S-3 命令写 `--spec-dir .specify/specs/<spec-dir>`；按 S-1 代入会得到重复的 `.specify/specs/` 前缀，占位符含义前后不一致。
- **locations**: `.specify/specs/126-analyze-report-persistence/quickstart.md:11,16,18,23,44`
- **evidence**: quickstart.md:11 = `对任一特性 spec 目录 <spec-dir>（如 .specify/specs/126-analyze-report-persistence）运行 analyze 时`；quickstart.md:44 = `python3 scripts/python/analyze-report-check.py --spec-dir .specify/specs/<spec-dir> [--round <NN>] …`；S-1 其余引用均为 `<spec-dir>/analyze-reports/…`（:16/:18/:23）。
- **propagation_surface**: `quickstart S-3 command → implement/manual validation invocation`

## a2-F006 — [C] MEDIUM — `round.json` 的 `carried[].reason` 在 disposition=`open` 时取值未指定

- **id**: `a2-F006`
- **severity**: MEDIUM
- **category**: C
- **artifact**: `.specify/specs/126-analyze-report-persistence/data-model.md:97` (E-8 `carried` field)
- **claim**: E-8 要求每条 carried finding 的条目形如 `{"id","disposition","reason"}`，但 disposition 封闭集含 `open`，而 `reason` 仅对 `deferred`/`rejected` 与 residue row 要求非空；未定义 carried 且 disposition 为 `open` 时 `reason` 是否可省略/空串/null，也未说明 `carried` 列表是否包含 open finding。
- **locations**: `.specify/specs/126-analyze-report-persistence/data-model.md:47,50,56-61,97,168`; `.specify/specs/126-analyze-report-persistence/quickstart.md:30-31`
- **evidence**: data-model.md:47 = `disposition | 封闭四值 | 是 | open / fixed / deferred / rejected`；:50 = `reason | string | 条件 | deferred / rejected 与全部 residue row 必填非空`；:97 = `carried | 列表 | 条目 {"id", "disposition", "reason"}（逐 carried finding）`；:168 I-05 同条件；quickstart.md:30-31 = `round 1 中仍存在的 finding 在 round 2 沿用原 ID、status: "carried"`。
- **propagation_surface**: `round.json schema → guard V-12 / implement (incremental round record)`

## a2-F007 — [F] LOW — EP-003 引用的 M-09 基线读数在 research.md 中不存在（run-tests/--names-out/--full 零命中）

- **id**: `a2-F007`
- **severity**: LOW
- **category**: F
- **artifact**: `.specify/specs/126-analyze-report-persistence/plan.md:358` (EP-003 row)
- **claim**: EP-003 把 `bash scripts/bash/run-tests.sh --help` 的输出（usage/options/side-effects/exit-codes、`--names-out`/`--full`）归为「M-09 基线读数」，但 research.md 的 M-09 只记依赖抽取与 flow-class/validate-requirements/pre-analyze-check/git-clean，research.md 全文无 run-tests / --names-out / --full 记录。
- **locations**: `.specify/specs/126-analyze-report-persistence/plan.md:358`; `.specify/specs/126-analyze-report-persistence/research.md:111-119`
- **evidence**: plan.md:358 = `bash scripts/bash/run-tests.sh --help 实测给出 usage/options/side-effects/exit-codes 与 --names-out/--full（M-09 基线读数）`；research.md:111-117 的 M-09 仅含依赖文件与基线门（flow-class lookup / validate-requirements / pre-analyze-check / git clean）；`grep -nE 'run-tests|names-out|--full' research.md` → 0 行。
- **propagation_surface**: `Execution Premises EP-003 (unverified) → tasks/implement test-entry setup`

## a2-F008 — [F] MEDIUM — 「7 个 analyze 面」同一称谓指代两个不同集合（M-01 七个文档面 vs 7 个陈旧形态文件）

- **id**: `a2-F008`
- **severity**: MEDIUM
- **category**: F
- **artifact**: `.specify/specs/126-analyze-report-persistence/data-model.md:134` (E-12 `stale_form`)
- **claim**: 术语「7 个 analyze 面」在域内指代两个不同集合：research M-01 的「七个 analyze 面」是 7 个文档面（含 `references/detection-and-severity.md` 与 `docs/reference/commands/analyze.md`，不含镜像/副本），而 plan/data-model 用它指含陈旧 `--spec` 形态的 7 个文件（源 SKILL、镜像 SKILL、命令模板、4 份 per-tool 副本）；清理/计数口径可能被误施于错误集合。
- **locations**: `.specify/specs/126-analyze-report-persistence/research.md:10-16,17-22`; `.specify/specs/126-analyze-report-persistence/plan.md:19,124,130`; `.specify/specs/126-analyze-report-persistence/data-model.md:134,179`
- **evidence**: research.md:10 = `M-01（实测）：七个 analyze 面的行数与关键锚点——`（后列 7 个文档面，含 detection-and-severity.md「本线不改」、docs/reference/commands/analyze.md、stage-prompts.md、dispatch-recipes.md）；research.md:17 = `M-02 + C-D1：陈旧 … 形态实测分布在 7 个文件：源技能、.specify/ 镜像、命令模板，以及 4 份 per-tool 副本`；data-model.md:134 = `stale_form | 禁用 | --spec <spec-dir>（引擎 exit 2）在 7 个 analyze 面计数 = 0`；plan.md:19 = `7 个 analyze 面陈旧 --spec <spec-dir> 形态…实测 7 文件 / 4 份 per-tool 副本`。
- **propagation_surface**: `guard primitive / V-06 stale-form count`

## a2-F009 — [F] LOW — Constitution Check XVI 把 C-D3（未触碰基线）与 C-D4（约束）混入「实测差异就地纠正并披露」

- **id**: `a2-F009`
- **severity**: LOW
- **category**: F
- **artifact**: `.specify/specs/126-analyze-report-persistence/plan.md:80` (Constitution Check row XVI)
- **claim**: XVI 行把 C-D3（research 明言既有基线条件、与本线无关、本线不触碰）与 C-D4（实测约束）与 C-D1/C-D2 并列为「实测差异就地纠正并披露」，混淆已纠正差异与仅披露的既有基线/约束。
- **locations**: `.specify/specs/126-analyze-report-persistence/plan.md:80`; `.specify/specs/126-analyze-report-persistence/research.md:62,96`
- **evidence**: plan.md:80 = `实测差异就地纠正并披露（C-D1 7 文件/4 副本；C-D2 .prompt.md 副本；C-D3 既有 manifest 条件；C-D4 跨文件扫描/目录登记约束）`；research.md:96 = `C-D3 既有基线条件，与本线无关，本线不触碰`；research.md:62 = `C-D4（实测约束）…`。
- **propagation_surface**: `none`（Constitution Check evidence wording only）

## a2-F010 — [F] LOW — Structure Decision 的「新增 3 个文件 + 镜像/四份 per-tool 副本」与 EAS 的 create/modify 标注不一致

- **id**: `a2-F010`
- **severity**: LOW
- **category**: F
- **artifact**: `.specify/specs/126-analyze-report-persistence/plan.md:192` (Structure Decision)
- **claim**: 「新增 3 个文件——…（及其按 MIRROR_PAIRS/生成器必需的 `.specify/` 镜像与四份 per-tool 副本）」把四份 per-tool 副本与镜像笼统并入新增面；EAS 中四份 per-tool 副本全部为 `modify`，仅 owner/checker 两个镜像为 `create`，其余镜像亦为 `modify`。
- **locations**: `.specify/specs/126-analyze-report-persistence/plan.md:192,214-233`（especially 215,217 create；223-226 per-tool modify；219,221,228,230,233 mirror modify）
- **evidence**: plan.md:192 = `新增 3 个文件——owner 页 …、只读检查器 … 与守卫模块 …（及其按 MIRROR_PAIRS/生成器必需的 .specify/ 镜像与四份 per-tool 副本）`；plan.md:223-226 = 四份 per-tool 副本 `| feature-delivery | modify |`；plan.md:215/217 = 两个镜像 `create`；plan.md:219/221/228/230/233 = 五个镜像 `modify`。
- **propagation_surface**: `plan → implement change-set accounting (EAS / C-33 closed set)`

## a2-F011 — [C] MEDIUM — 零 finding 轮的 digest.json/round.json 最小 schema（`schema_version`/`round`）在示例与 V-13 断言中缺失

- **id**: `a2-F011`
- **severity**: MEDIUM
- **category**: C
- **artifact**: `.specify/specs/126-analyze-report-persistence/data-model.md:175` (I-12) / `quickstart.md:21`
- **claim**: E-7 声明 digest.json 字段为 `schema_version`、`round`、`entries`，但零 finding 轮的字面示例只给 `{"entries": {}}`（quickstart）或 `entries: {}`（I-12），V-13 的零 finding fixture 断言也只列空 entries/verdict/passes_run/sampling；未说明零 finding 轮是否豁免 `schema_version`/`round`，也未要求断言它们。
- **locations**: `.specify/specs/126-analyze-report-persistence/data-model.md:75-77,175,197`; `.specify/specs/126-analyze-report-persistence/quickstart.md:21-22`
- **evidence**: data-model.md:75-77 = `schema_version | 整数 | 1`、`round | 整数 | <NN>`、`entries | 映射 | 键 = E-3 finding ID`；quickstart.md:21 = ``digest.json` `{"entries": {}}``；data-model.md:175 = `digest entries: {}`；data-model.md:197 = `V-13：零 finding fixture 断言四件文件、0 行 ledger、空 entries、verdict/passes_run/sampling（C-04）`。
- **propagation_surface**: `zero-finding guard fixture (V-13) / SC-001 verification`
