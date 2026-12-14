# Analyze Round 1 — Package `analyze-a2` Findings

- line: `125-gitignore-discipline`
- run: `r20261214T125243Z-125a`
- package: `analyze-a2`
- date: 2026-12-14
- mode: 有界只读检测（Round 1）；§5.5 独立验证波由编排者派发，本包未执行
- read domain（仅以下 5 份文件作为判定依据）:
  - `.specify/specs/125-gitignore-discipline/plan.md`
  - `.specify/specs/125-gitignore-discipline/data-model.md`
  - `.specify/specs/125-gitignore-discipline/quickstart.md`
  - `.specify/specs/125-gitignore-discipline/feature-ref.md`
  - `.specify/specs/125-gitignore-discipline/research.md`
- 口径 owner（仅方法，不作判定对象）: `.specify/skills/internal/analyze-artifacts/SKILL.md`、`references/detection-and-severity.md`、`references/validation-and-report.md`

## 异常行

未发现异常

## 严重级计数

| CRITICAL | HIGH | MEDIUM | LOW | Total |
|----------|------|--------|-----|-------|
| 0 | 0 | 5 | 3 | 8 |

## Findings

### a2-F001

- **id**: `a2-F001`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/research.md:5,27,41,62,77,88,100,121,162`；`.specify/specs/125-gitignore-discipline/plan.md:74,142,431,470`
- **statement**: research.md 的 M 系列实测锚点缺 `M-07`（实有 10 个：M-01…M-06、M-08…M-11），但 research.md 自称记录 `M-01…M-11`，plan 亦多处声明 `research.md` 含 `M-01…M-11`，且 EP-005 的 Evidence 直接引用 `M-07`（五模块 `grep -c '^def test_'` → 11 / 18 / 4 / 4 / 3 = 40）；读域内没有 M-07 的实测条目可复核。另 M-10 出现在 Q1（L27）先于 M-03（L41），编号未按出现序排列。
- **evidence**（可复算）:
  - `grep -oE 'M-[0-9]{2}' research.md | sort -u` → `M-01 M-02 M-03 M-04 M-05 M-06 M-08 M-09 M-10 M-11`（无 M-07，共 10 个）。
  - `grep -n 'M-07' plan.md data-model.md quickstart.md feature-ref.md research.md` → 仅 `plan.md:431`（EP-005 行）。
  - `research.md:5` 写 `（M-01…M-11）`；`plan.md:470` 写 `Research | research.md | Q1–Q8 + M-01…M-11 + C-D1…C-D6`；`plan.md:142` 同；`plan.md:74` 写 `Phase 0 读数全部来自实读与执行（M-01…M-11）`。
- **propagation_surface**: `plan → tasks / implementation（EP-005 前提的证据可追溯性）`

### a2-F002

- **id**: `a2-F002`
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:51,429`；`.specify/specs/125-gitignore-discipline/quickstart.md:36-38`；`.specify/specs/125-gitignore-discipline/research.md:100-117`
- **statement**: plan 的 PA6 与 EP-003 把 `run-tests.sh --collect-only … → 11 tests collected, rc 0；--help 列出 --names-out` 记为 `M-06`，但 research.md 的 M-06 块（L100–L117，标题 `**M-06 镜像与生成器**`）只记录 sync-mirrors 镜像对、init `copy_local_templates` 与 generator，不含 run-tests/collect-only/names-out；quickstart S-2 前提 2 又以 `test-evidence/research-measurements.txt` M-06 指称同一读数。读域内 M-06 锚点的内容与 plan 的引用不对应（原始读数文件为 cross-domain，未读；仅判读域内锚点不一致）。
- **evidence**（可复算）:
  - `grep -nE 'run-tests|names-out|collect-only|11 tests' research.md` → 仅 `research.md:152`（Q7 提及 `scripts/bash/run-tests.sh`，与 collect-only 测量无关）；M-06 块内零命中。
  - `plan.md:429`（EP-003 Evidence 行）原文：`M-06：SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_temp_directory_discipline.py → 11 tests collected, rc 0；--help 列出 --names-out（名称级失败清单）`。
  - `plan.md:51`：`run-tests.sh --collect-only 仅作机制测量记录于 M-06`；`quickstart.md:38`：`见 test-evidence/research-measurements.txt M-06`。
- **propagation_surface**: `plan → tasks / implementation（EP-003 前提的证据可追溯性）`

### a2-F003

- **id**: `a2-F003`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:48`（PA3）；`.specify/specs/125-gitignore-discipline/data-model.md:68`（E-6）、`:157`（V-05）
- **statement**: 授权记录 `authority` 的 `record:` 形态校验规则三处逐级弱化：PA3 要求「仓库根相对 `.md` 路径」；E-6 要求「仓库内 `.md` 路径」（去掉「仓库根相对」）；V-05 只写「解析到仓库内存在的文件且裁定字面出现」（再去掉 `.md` 扩展名与根相对约束）。作为校验规则的 V-05 弱于实体约束与计划裁决，可导致实现接受非 `.md` 或非根相对路径，与 PA3/E-6 不一致。
- **evidence**（可复算）:
  - `plan.md:48`：`record:<仓库根相对 .md 路径>#<非空具名裁定>（路径可解析且裁定字面出现）`。
  - `data-model.md:68`：`record:<已存在仓库内 .md 路径>#<具名裁定>（裁定字面须出现在该文件）`。
  - `data-model.md:157`：`V-05 authority 的 record: 形态必须解析到仓库内存在的文件且裁定字面出现；…`（无 `.md`、无「仓库根相对」）。
- **propagation_surface**: `gate-interface.contract（C-08…C-13，cross-domain）/ tests/contract/test_gitignore_discipline.py / implementation`

### a2-F004

- **id**: `a2-F004`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/data-model.md:149`（I-10）；`.specify/specs/125-gitignore-discipline/plan.md:147,471`
- **statement**: I-10 把「本 spec 子树 `test-evidence/` 与 `notes/` 下的带日期证据文件」列为允许差异集的证据落点类，但 `notes/` 在五份读域文件中仅此一处出现：plan 的规格子树结构树（L138–L152）与 Phase 1 证据表（L471）只登记 `test-evidence/`，EAS 亦无 `notes/` 路径。该允许路径类无定义、无 owner、无结构树位置，允许差异集无法从 plan 机械复算，SC-009 的范围闭合判据因此引入一个未定义的目录类。
- **evidence**（可复算）:
  - `grep -rn 'notes/' plan.md data-model.md quickstart.md feature-ref.md research.md` → 唯一命中 `data-model.md:149`。
  - `plan.md:147`：`├── test-evidence/       # 阶段证据（research-measurements / plan-gates / plan-audit / plan.jsonl 等）`；`plan.md:471`：`| Evidence (dated landing class) | test-evidence/ | … |`。
  - `plan.md:192-227` 的 Expected Artifact Set 33 行中无 `notes/`。
- **propagation_surface**: `scope containment 检查（SC-009）/ plan → tasks / implementation`

### a2-F005

- **id**: `a2-F005`
- **severity**: MEDIUM
- **category**: coverage-gap
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:446-448,454`（Inherited Blockers）；`.specify/specs/125-gitignore-discipline/research.md:162-170`（M-09 / Q8）
- **statement**: Inherited Blockers 三源抽取读数对第三源 `deferred_tasks=` 只枚举 `083`/`091`/`111` 并称均为空；依赖 `124` 有 `verification.md`（其 L311 的 `SC-008_status` 被同一读数引用），却未给出 `124` 的 `deferred_tasks=` 读数；哨兵行（plan L454）与 research Q8 处置行亦未覆盖该缺失。若 `124` 存在非空 `deferred_tasks=`，将漏掉一行 Inherited Blocker，三源抽取读数不完整。
- **evidence**（可复算）:
  - `plan.md:446-448`：`…；deferred_tasks= 在 083/091/111 均为空（0 行）；046 无 verification。合计 2 行待处置，全部 not-applicable。`
  - `research.md:168`：`非空 deferred_tasks=：083 / 091 / 111 的 deferred_tasks= 均为空 → 0 行。`
  - 同段 `plan.md:447` / `research.md:166` 引 `124:SC-008_status（L311）`，证明 `124` 的 verification 文件可读，第三源对其缺读。
  - 三源枚举集合 {046,083,091,111,124} 中，`deferred_tasks=` 读数只覆盖 {083,091,111}（046 已注明无 verification）。
- **propagation_surface**: `plan → tasks / implementation（Inherited Blockers 完整性）`

### a2-F006

- **id**: `a2-F006`
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:42`（Scale/Scope）；`.specify/specs/125-gitignore-discipline/plan.md:192-227`（Expected Artifact Set）
- **statement**: Scale/Scope 写「框架源 6 个编辑/新建面 + 6 个 `.specify/` 镜像」，但 Expected Artifact Set 的 `feature-delivery` 共 14 行：除 6 个框架源 + 6 个镜像外还含 2 个 live 编辑面 `.specify/constitution.md` 与 `.specify/instructions.md`（feature-ref L22 亦登记为 live 投影）。摘要计数漏掉 2 个 live 交付面（6+6=12 ≠ 14）。
- **evidence**（可复算）:
  - EAS 行分类计数：`standard-spec-stage 12 / feature-delivery 14 / pinned-test 5 / lifecycle-target 2`（合计 33 行；`plan.md:192-227`）。
  - `feature-delivery` 14 行 = 6 框架源 + 6 `.specify/` 镜像 + `.specify/constitution.md` + `.specify/instructions.md`。
  - `plan.md:42` 原文只列 `6 + 6`。
- **propagation_surface**: `none`

### a2-F007

- **id**: `a2-F007`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/quickstart.md:17-18`（S-1 步骤 2）；`.specify/specs/125-gitignore-discipline/data-model.md:55-58`（E-5）、`:82`（E-7 dated-record）、`:119`（E-10）、`:144`（I-05）；`.specify/specs/125-gitignore-discipline/plan.md:119-131`（T-003）
- **statement**: quickstart S-1 第 2 步把落盘前校验压缩为「已忽略放行、未覆盖拒绝」二值：① 漏 `non-git` 第三判决（`check-ignore` 封闭三值、exit 2、I-05 禁止假绿）；② 未区分临时物与意图交付物——按 E-5 判定序，被忽略路径无有效 E-6 授权应判 `ignored`（拒绝），意图交付物被宽 pattern 命中须先修正规则或走授权（E-7 dated-record），不能笼统「已忽略放行」。与 E-5/E-10/I-05 的封闭判定序不一致。
- **evidence**（可复算）:
  - `quickstart.md:17-18` 原文：`2. 落盘前校验：以 git check-ignore 为唯一 oracle（gitignore-gate.py check-ignore）；已忽略放行、未覆盖拒绝并按上一步处置。`
  - `data-model.md:119`：`check-ignore 判决封闭三值：ignored / not-ignored / non-git`；`data-model.md:55-58` 判定序：忽略集合中有授权才 `ignored-authorized`，否则 `ignored`；`data-model.md:144` I-05 禁止 `non-git` 假绿。
  - `data-model.md:82`：`被宽 pattern 命中须修正规则或走 git add -f 授权`。
- **propagation_surface**: `quickstart S-1 → implement 场景测试与操作者推演`

### a2-F008

- **id**: `a2-F008`
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/research.md:130-135`（M-08 / Q6）；`.specify/specs/125-gitignore-discipline/plan.md:301-322`（F-5）
- **statement**: research Q6 称 `git check-ignore` 的既有同形命中为「6 个既有使用点」，并列出 5 个文件加「等」；而 plan Fact Impact Sweep F-5 的实测命中为 16 行、跨 10 个文件（另含未点名的 `test_summary_writeset.py`、`test_non_disposable_seam.py`、`test_goal_migration.py`、`test_trigger_telemetry.py`、`test_specify_gitignore_install.py`）。两处读数不能互相复算一致（6 ≠ 16 行，亦 ≠ 10 文件）。
- **evidence**（可复算）:
  - `research.md:130-132` 原文：`git check-ignore 的 6 个既有使用点（test_script_interface_contract.py 注释、test_root_gitignore_anchoring.py、test_temp_directory_discipline.py、test_tools_domain.py、test_directory_governance.py 等…）`。
  - `awk '/^### F-5 /{f=1} /^### F-6 /{f=0} f' plan.md | grep -c '^  - coincidental'` → 16；同段 distinct 文件路径 → 10。
- **propagation_surface**: `none`

## Coverage / Linkage 核对摘要（域内可复算）

| 核对项 | 读数 | 结论 |
|--------|------|------|
| Constitution Check 行数 | 25 行（I–XXV），25/25 `✅ Pass`（plan.md:63-93） | 与 research M-01 的 live roster 25 条及末条 `XXV. Commission Fidelity` 一致；原则名称/正文对 `.specify/constitution.md` 的比对为 cross-domain，未判定 |
| Decision Tensions 锚位 | `## Constitution Check`(L57) → `## Decision Tensions`(L97) → `## Project Structure`(L134) | 直接后继锚位满足；T-001..T-003 连续、唯一、字段齐全、`binding_constraints` 双极、`expected_sacrifice` 非空 |
| Decision Tensions 代价可解析性 | `SC-002/003/006 Source ↑/↓`（plan.md:109,120,131） | 读域内无 Measurement Sources 定义；解析判定属 requirements.md / `validate-decision-tensions.py`（cross-domain，未作为判定依据） |
| Expected Artifact Set | 33 行 = standard-spec-stage 12 + feature-delivery 14 + pinned-test 5 + lifecycle-target 2 | 分类闭合；Scale/Scope 摘要计数 drift 另见 a2-F006 |
| Fact Impact Sweep → EAS | affected 4 测试文件（15 行命中 / 6 个 affected F 条目）全部在 EAS `pinned-test` | 覆盖闭合（plan.md:95 ⑤ 成立） |
| Mirror Obligations | 6 源行 ↔ 6 镜像 + 1 no-mirror 行；基线计数 23/540/163/20/139/139 | 与 quickstart S-3、feature-ref、research M-06 四份文件一致 |
| data-model 连续编号 | E-1…E-11（11）、I-01…I-10（10）、V-01…V-12（12） | 无缺号/重号；与 plan Phase 1 汇总（plan.md:466）一致 |
| feature-ref FR→条款 | FR-001…FR-023 共 23 行、无重复缺号；C-01…C-24 全部被 ≥1 FR 覆盖；文件列与 EAS 契约条款区间无错配 | 域内映射闭合；条款正文一致性 cross-domain |
| feature-ref SC→证据 | SC-001…SC-010 共 10 行，均非空 | 完整；证据文件本体 cross-domain |
| research 结构 | Q1–Q8（8）、C-D1…C-D6（6）、M 系列 10/11（缺 M-07，见 a2-F001） | 除 M 锚点外编号闭合 |
| Execution Premises 证据锚 | EP-001/2/4/6 → M-01/02/05/06 在 research.md 可定位；EP-003 → M-06 内容不匹配（a2-F002）；EP-005 → M-07 缺失（a2-F001） | 4/6 锚点可定位，2 条待修 |

## Cross-domain 边界（需提及、未作为判定依据）

- `cross-domain`: `.specify/constitution.md`（25 条原则正文、v1.22.0）— Constitution Check 仅做行数/编号/内部一致性与 research M-01 交叉核对。
- `cross-domain`: `.specify/specs/125-gitignore-discipline/requirements.md`（23 FR / 10 SC / A-01…A-14 / 10 RS / clarify 11 行 vs plan L69「clarify 6 裁决」/ FR-005 记号级澄清 / Measurement Sources）— 未读；两处计数（11 行 vs 6 裁决）在读域内无法对账。
- `cross-domain`: `.specify/specs/125-gitignore-discipline/contracts/*.md`（C-01…C-24 正文；plan L95 ③ 的 gate-interface ↔ data-model 一致性、E-10 与 PA2 的选项面文字比对）— 未读。
- `cross-domain`: `.specify/specs/125-gitignore-discipline/tasks.md` — 存在但不在读域；plan→tasks 覆盖链闭合性未判定，留待覆盖该域的分析包。
- `cross-domain`: `tests/**`（Fact Impact Sweep 行号/当前值/钉值、pinned-test 基线）与 `test-evidence/research-measurements.txt`（M-06/M-07 原始读数是否存续）— 未读。
- `cross-domain`: `.specify/features.md`、`.specify/features/125-gitignore-discipline.md`（Feature 125 登记行与详情文件）— 未读；域内 feature id/name `125 / Gitignore Discipline（忽略纪律）` 自洽。
- `cross-domain`: decision-tension / acceptance-hardening 等 owner 规则文档 — 未读；Decision Tensions 与 Inherited Blockers 的合理性仅按 analyze-artifacts 口径内的缺陷类与域内文本核对。
