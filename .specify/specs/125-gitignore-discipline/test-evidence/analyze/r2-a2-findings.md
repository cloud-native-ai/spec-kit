# Analyze Round 2 — Package `analyze-r2-a2` Findings

- line: `125-gitignore-discipline`
- run: `r20261214T125243Z-125a`
- package: `analyze-r2-a2`
- round: 2（全量重跑：Round 1 修复触碰 2/3 域，按增量复检协议强制全量；全量严重级 C/H/M/L 重审）
- date: 2026-12-14
- mode: 有界只读全量检测（Round 2）；§5.5 独立验证波由编排者派发，本包未执行
- read domain（文件级互斥；仅作判定依据）:
  - `.specify/specs/125-gitignore-discipline/plan.md`
  - `.specify/specs/125-gitignore-discipline/data-model.md`
  - `.specify/specs/125-gitignore-discipline/quickstart.md`
  - `.specify/specs/125-gitignore-discipline/feature-ref.md`
  - `.specify/specs/125-gitignore-discipline/research.md`
  - `.specify/specs/125-gitignore-discipline/test-evidence/analyze/a2-findings.md`（仅 Round-1 residue 对照，不作判定对象）
- 口径 owner（仅方法）: `.specify/skills/internal/analyze-artifacts/SKILL.md`、`references/detection-and-severity.md`、`references/validation-and-report.md`
- 域状态（实测）: 读域 5 份设计批件自 `9f1e77d8a` 后无变更（`git log --oneline -1 -- <5 files>` → `9f1e77d8a`；Round-1 修复提交 `763cdc3f9` 在 5 个读域路径上 `--name-only` 为空）；`git status --porcelain -- <5 files>` 为空。

## 异常行

未发现异常

## 严重级计数（Round-2 findings，含 carried-over）

| CRITICAL | HIGH | MEDIUM | LOW | Total |
|----------|------|--------|-----|-------|
| 0 | 3 | 6 | 3 | 12 |

- New findings（4）: HIGH 3 / MEDIUM 1；Carried-over（8）: MEDIUM 5 / LOW 3。

## Rerun delta（本域）

- **Resolved Since Last Run**: 无（0/8；Round-1 finding 的文本锚点在当前读域文件中全部仍成立）。
- **New Since Last Run**: `r2-a2-F009`、`r2-a2-F010`、`r2-a2-F011`、`r2-a2-F012`。
- **Carried over**: `r2-a2-F001`…`r2-a2-F008` ← `a2-F001`…`a2-F008`。

## Findings

### r2-a2-F001

- **id**: `r2-a2-F001`
- **severity**: MEDIUM
- **category**: inconsistency
- **carried_from**: `a2-F001`
- **artifact**: `.specify/specs/125-gitignore-discipline/research.md:5,10,14,27,41,62,77,88,100,121,162`；`.specify/specs/125-gitignore-discipline/plan.md:55,74,142,431,470`
- **statement**: research.md 的 M 系列实测锚点缺 `M-07`（实有 10 个：M-01…M-06、M-08…M-11），但 research.md 自称记录 `M-01…M-11`，plan 亦多处声明 `research.md` 含 `M-01…M-11`，且 EP-005 的 Evidence 直接引用 `M-07`（五模块 `grep -c '^def test_'` → 11 / 18 / 4 / 4 / 3 = 40）；读域内没有 M-07 条目可复核。另 M-10 出现在 Q1（L27）先于 M-03（L41），编号未按出现序排列。
- **evidence**（可复算）:
  - `grep -oE 'M-[0-9]{2}' research.md | sort -u` → `M-01 M-02 M-03 M-04 M-05 M-06 M-08 M-09 M-10 M-11`（无 M-07，共 10 个）。
  - `grep -n 'M-07' plan.md data-model.md quickstart.md feature-ref.md research.md` → 仅 `plan.md:431`（EP-005 行）。
  - 自称/陈述锚：`research.md:5`（`M-01…M-11`）；`plan.md:55,74,142,470` 同述。
- **propagation_surface**: `plan → tasks / implementation（EP-005 前提的证据可追溯性）`

### r2-a2-F002

- **id**: `r2-a2-F002`
- **severity**: LOW
- **category**: inconsistency
- **carried_from**: `a2-F002`
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:51,429`；`.specify/specs/125-gitignore-discipline/quickstart.md:36-38`；`.specify/specs/125-gitignore-discipline/research.md:100-117`
- **statement**: plan 的 PA6 与 EP-003 把 `run-tests.sh --collect-only … → 11 tests collected, rc 0；--help 列出 --names-out` 记为 `M-06`，但 research.md 的 M-06 块（L100–L117，标题 `**M-06 镜像与生成器**`）只记录 sync-mirrors 镜像对、init `copy_local_templates` 与 generator，不含 run-tests/collect-only/names-out；quickstart S-2 前提 2（L36–L38）又以 `test-evidence/research-measurements.txt` M-06 指称同一读数。读域内 M-06 锚点的内容与 plan 的引用不对应（原始读数文件为 cross-domain，未读；仅判读域内锚点不一致）。
- **evidence**（可复算）:
  - `grep -nE 'run-tests|names-out|collect-only|11 tests' research.md` → 仅 `research.md:152`（Q7 泛述 `scripts/bash/run-tests.sh`，与 collect-only 测量无关）；M-06 块内零命中。
  - `plan.md:429`（EP-003 Evidence 行）：`M-06：SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_temp_directory_discipline.py → 11 tests collected, rc 0；--help 列出 --names-out（名称级失败清单）`。
  - `plan.md:51`：`run-tests.sh --collect-only` 仅作机制测量记录于 M-06`；`quickstart.md:38`：`见 test-evidence/research-measurements.txt M-06`。
- **propagation_surface**: `plan → tasks / implementation（EP-003 前提的证据可追溯性）`

### r2-a2-F003

- **id**: `r2-a2-F003`
- **severity**: MEDIUM
- **category**: inconsistency
- **carried_from**: `a2-F003`
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:48`（PA3）；`.specify/specs/125-gitignore-discipline/data-model.md:68`（E-6）、`:157`（V-05）
- **statement**: 授权记录 `authority` 的 `record:` 形态校验规则三处逐级弱化：PA3 要求「仓库根相对 `.md` 路径」；E-6 要求「已存在仓库内 `.md` 路径」（去掉「仓库根相对」）；V-05 只写「解析到仓库内存在的文件且裁定字面出现」（再去掉 `.md` 扩展名与根相对约束）。作为校验规则的 V-05 弱于实体约束与计划裁决，可导致实现接受非 `.md` 或非根相对路径，与 PA3/E-6 不一致。
- **evidence**（可复算）:
  - `grep -n 'authority.*record:' plan.md data-model.md` → `plan.md:48`、`data-model.md:68`。
  - `plan.md:48`：`record:<仓库根相对 .md 路径>#<非空具名裁定>（路径可解析且裁定字面出现）`。
  - `data-model.md:68`：`record:<已存在仓库内 .md 路径>#<具名裁定>（裁定字面须出现在该文件）`。
  - `data-model.md:157`：`V-05 authority 的 record: 形态必须解析到仓库内存在的文件且裁定字面出现；…`（无 `.md`、无「仓库根相对」）。
- **propagation_surface**: `gate-interface.contract（C-08…C-13，cross-domain）/ tests/contract/test_gitignore_discipline.py / implementation`

### r2-a2-F004

- **id**: `r2-a2-F004`
- **severity**: MEDIUM
- **category**: inconsistency
- **carried_from**: `a2-F004`
- **artifact**: `.specify/specs/125-gitignore-discipline/data-model.md:149`（I-10）；`.specify/specs/125-gitignore-discipline/plan.md:147,471`
- **statement**: I-10 把「本 spec 子树 `test-evidence/` 与 `notes/` 下的带日期证据文件」列为允许差异集的证据落点类，但 `notes/` 在五份读域文件中仅此一处出现：plan 的规格子树结构树（L138–L152）与 Phase 1 证据表（L471）只登记 `test-evidence/`，EAS（L192–L227）无 `notes/` 路径。该允许路径类无定义、无 owner、无结构树位置，允许差异集无法从 plan 机械复算，SC-009 的范围闭合判据因此引入一个未定义的目录类。
- **evidence**（可复算）:
  - `grep -rn 'notes/' plan.md data-model.md quickstart.md feature-ref.md research.md` → 唯一命中 `data-model.md:149`。
  - `plan.md:147`：`├── test-evidence/       # 阶段证据（research-measurements / plan-gates / plan-audit / plan.jsonl 等）`；`plan.md:471`：`| Evidence (dated landing class) | test-evidence/ | … |`。
  - EAS 分类计数 `standard-spec-stage 12 / feature-delivery 14 / pinned-test 5 / lifecycle-target 2`（33 行）中无 `notes/`。
- **propagation_surface**: `scope containment 检查（SC-009）/ plan → tasks / implementation`

### r2-a2-F005

- **id**: `r2-a2-F005`
- **severity**: MEDIUM
- **category**: coverage-gap
- **carried_from**: `a2-F005`
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:446-448,454`（Inherited Blockers）；`.specify/specs/125-gitignore-discipline/research.md:162-170`（L168）
- **statement**: Inherited Blockers 三源抽取读数对第三源 `deferred_tasks=` 只枚举 `083`/`091`/`111` 并称均为空；依赖 `124` 有 `verification.md`（同段引用其 L311 的 `SC-008_status`），却未给出 `124` 的 `deferred_tasks=` 读数；哨兵行（plan.md:454）与 research Q8（L168）亦未覆盖该缺读。若 `124` 存在非空 `deferred_tasks=`，将漏掉一行 Inherited Blocker，三源抽取读数不完整。
- **evidence**（可复算）:
  - `grep -n 'deferred_tasks' plan.md research.md` → `plan.md:447`（083/091/111）、`plan.md:454`、`research.md:168`（083/091/111）；均无 `124`。
  - 同段 `plan.md:447` / `research.md:166` 引 `124:SC-008_status（L311）`，证明 `124` 的 verification 文件可读；三源枚举集合 {046,083,091,111,124} 中第三源只覆盖 {083,091,111}（046 已注明无 verification）。
- **propagation_surface**: `plan → tasks / implementation（Inherited Blockers 完整性）`

### r2-a2-F006

- **id**: `r2-a2-F006`
- **severity**: LOW
- **category**: inconsistency
- **carried_from**: `a2-F006`
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:42`（Scale/Scope）；`.specify/specs/125-gitignore-discipline/plan.md:192-227`（EAS；live 面见 `:208,211`）
- **statement**: Scale/Scope 写「框架源 6 个编辑/新建面 + 6 个 `.specify/` 镜像」，但 EAS 的 `feature-delivery` 共 14 行：除 6 个框架源 + 6 个镜像外还含 2 个 live 编辑面 `.specify/constitution.md`（L208）与 `.specify/instructions.md`（L211）；摘要计数漏掉 2 个 live 交付面（6+6=12 ≠ 14）。
- **evidence**（可复算）:
  - EAS 行分类计数：`standard-spec-stage 12 / feature-delivery 14 / pinned-test 5 / lifecycle-target 2`（合计 33 行；`plan.md:192-227`）。
  - `feature-delivery` 14 行 = 6 框架源 + 6 `.specify/` 镜像 + `.specify/constitution.md` + `.specify/instructions.md`（`grep -n '`.specify/constitution.md`\|`.specify/instructions.md`' plan.md` → L208、L211）。
  - `plan.md:42` 原文只列 `6 + 6`。
- **propagation_surface**: `none`

### r2-a2-F007

- **id**: `r2-a2-F007`
- **severity**: MEDIUM
- **category**: inconsistency
- **carried_from**: `a2-F007`
- **artifact**: `.specify/specs/125-gitignore-discipline/quickstart.md:17-18`（S-1 步骤 2）；`.specify/specs/125-gitignore-discipline/data-model.md:55-58`（E-5）、`:82`（E-7 dated-record）、`:119`（E-10）、`:144`（I-05）；`.specify/specs/125-gitignore-discipline/plan.md:119-131`（T-003）
- **statement**: quickstart S-1 第 2 步把落盘前校验压缩为「已忽略放行、未覆盖拒绝」二值：① 漏 `non-git` 第三判决（`check-ignore` 封闭三值、exit 2、I-05 禁止假绿）；② 未区分临时物与意图交付物——按 E-5 判定序，被忽略路径无有效 E-6 授权应判 `ignored`（拒绝），意图交付物被宽 pattern 命中须先修正规则或走授权（E-7 dated-record），不能笼统「已忽略放行」。与 E-5/E-10/I-05 的封闭判定序不一致。
- **evidence**（可复算）:
  - `quickstart.md:17-18` 原文：`2. 落盘前校验：以 git check-ignore 为唯一 oracle（gitignore-gate.py check-ignore）；已忽略放行、未覆盖拒绝并按上一步处置。`
  - `data-model.md:119`：`check-ignore 判决封闭三值：ignored / not-ignored / non-git`；`data-model.md:55-58` 判定序：忽略集合中有授权才 `ignored-authorized`，否则 `ignored`；`data-model.md:144` I-05 禁止 `non-git` 假绿。
  - `data-model.md:82`：`被宽 pattern 命中须修正规则或走 git add -f 授权`。
- **propagation_surface**: `quickstart S-1 → implement 场景测试与操作者推演`

### r2-a2-F008

- **id**: `r2-a2-F008`
- **severity**: LOW
- **category**: inconsistency
- **carried_from**: `a2-F008`
- **artifact**: `.specify/specs/125-gitignore-discipline/research.md:130-132`（M-08 / Q6）；`.specify/specs/125-gitignore-discipline/plan.md:301-322`（F-5）
- **statement**: research Q6 称 `git check-ignore` 的既有同形命中为「6 个既有使用点」，并列出 5 个文件加「等」；而 plan Fact Impact Sweep F-5 的实测命中为 16 行、跨 10 个文件（另含未点名的 `test_summary_writeset.py`、`test_non_disposable_seam.py`、`test_goal_migration.py`、`test_trigger_telemetry.py`、`test_specify_gitignore_install.py`）。两处读数不能互相复算一致（6 ≠ 16 行，亦 ≠ 10 文件）。
- **evidence**（可复算）:
  - `research.md:130-132` 原文：`git check-ignore 的 6 个既有使用点（test_script_interface_contract.py 注释、test_root_gitignore_anchoring.py、test_temp_directory_discipline.py、test_tools_domain.py、test_directory_governance.py 等…）`。
  - `awk '/^### F-5 /{f=1} /^### F-6 /{f=0} f' plan.md | grep -c '^  - coincidental'` → 16；同段 distinct `tests/...` 文件路径 → 10。
- **propagation_surface**: `none`

### r2-a2-F009

- **id**: `r2-a2-F009`
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:112-114,119,121`（T-002）；`.specify/specs/125-gitignore-discipline/research.md:82-83,180-183`（M-05 / C-D3）；`.specify/specs/125-gitignore-discipline/data-model.md:57`（E-5 判定序 1）
- **statement**: 「check-ignore 默认查询」旧措辞残留（Round-1 修复已触及契约判定与包含性口径，cross-domain: requirements / contracts，本包未读、不作判定依据）：本域仍把 `classify` 候选路径的忽略判定锚定在默认 `git check-ignore --stdin -z`（不传 `--no-index`，即默认不报告已跟踪路径）——plan T-002 decision（L114）、research M-05（L82–83）与 C-D3（L180–183）、data-model E-5 判定序第 1 步（L57「默认 `git check-ignore` 的忽略集合」）。本域文字未随 Round-1 修订同步；若按本域文字实现或写守卫，`classify` 的判决序与已跟踪路径包含性将偏离修订后的契约口径。
- **evidence**（可复算）:
  - `grep -n '默认.*check-ignore\|默认查询\|不传 `--no-index`' plan.md data-model.md research.md quickstart.md feature-ref.md` → `plan.md:112,114,119`；`data-model.md:57`；`research.md:82,83,180,181`。
  - `plan.md:114`：`classify 对候选路径的忽略判定用默认 git check-ignore --stdin -z（不传 --no-index）…`；`plan.md:119`：`实测：默认 rc=1 空输出（不报告），--no-index rc=0 输出该路径（报告）`；`data-model.md:57`：`路径在默认 git check-ignore 的忽略集合中 → …`。
  - 跨域修订本体（requirements / contracts）为 `cross-domain`，本包未读；本 finding 的证据仅锚定本域旧措辞文本与 Round-1 已记录的修复范围（FR-006/015 一致性、契约判定与包含性）。
- **propagation_surface**: `plan → tasks / implementation（gitignore-gate.py classify 判定序与已跟踪路径包含性）/ tests/contract/test_gitignore_discipline.py`

### r2-a2-F010

- **id**: `r2-a2-F010`
- **severity**: HIGH
- **category**: ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:36,471`；`.specify/specs/125-gitignore-discipline/data-model.md:71-72,82,149`；`.specify/specs/125-gitignore-discipline/research.md:154`；`.specify/specs/125-gitignore-discipline/feature-ref.md:82,85`
- **statement**: 「带日期证据谓词」旧措辞残留且域内无可判谓词：五份文件中「带日期」只作定语出现——plan.md:36 与 data-model.md:71「带日期记录面」、data-model.md:149 I-10「本 spec 子树 `test-evidence/` 与 `notes/` 下的带日期证据文件」、plan.md:471「Evidence (dated landing class)」、data-model.md:82 的 `dated-record` 例外条件只写「evidence / verification / review / history 等有意跟踪记录」；无一处定义「带日期」的判定条件（文件名/内容/字段）。本域未承接 Round-1 修订后的带日期谓词（cross-domain），使 I-10 证据落点类（允许差异集边界）与 FR-015 例外（research.md:154）无法机械判定，SC-006 / SC-009 判据不可复算。
- **evidence**（可复算）:
  - `grep -n '带日期\|dated landing\|dated-record' plan.md data-model.md quickstart.md feature-ref.md research.md` → `plan.md:36,471`；`data-model.md:71,82,149`（全部出现处，无定义行）。
  - `plan.md:36`：`授权记录落在既有带日期记录面（阶段 test-evidence/ 或运行 session / closeout 记录）…`；`data-model.md:149`：`…test-evidence/ 与 notes/ 下的带日期证据文件…`；`data-model.md:82`：`dated-record | evidence / verification / review / history 等有意跟踪记录 | …`。
  - `grep -n 'FR-015' research.md` → `research.md:154`（FR-015 五项例外条件成立/不成立）；`grep -n 'SC-006\|SC-009' feature-ref.md` → L82、L85。
- **propagation_surface**: `SC-006 / SC-009（带日期证据归类与例外判定）/ plan → tasks / implementation`

### r2-a2-F011

- **id**: `r2-a2-F011`
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:41`（Constraints）；`.specify/specs/125-gitignore-discipline/data-model.md:149`（I-10）；`.specify/specs/125-gitignore-discipline/feature-ref.md:85`（SC-009）
- **statement**: 「允许差异集派生」旧措辞残留且不可机械复算：plan.md:41 只写「由被编辑源+依赖映射派生的允许差异集」；data-model.md:149 只写「允许差异集由被编辑源叠加 `sync-mirrors.py` / `generate-instructions.sh` 依赖映射派生」；feature-ref.md:85 只写「允许差异集归类记录」。三处均未展开被编辑源→生成产物的依赖 fan-out 映射，也未定义 SC-009 要求的「产物类比较单元」（`比较单元` 域内仅 plan.md:41 出现一次、无定义），I-10 亦无基线指称（`aaccec31d` 仅见 plan.md:41 与 feature-ref.md:85）。本域文字未随 Round-1 修订后的 allowed-delta 派生口径同步（cross-domain），SC-009 的 containment 判据在域内无机械可判输入。
- **evidence**（可复算）:
  - `grep -nF '允许差异集' plan.md data-model.md quickstart.md feature-ref.md research.md` → 3 行：`plan.md:41`、`data-model.md:149`、`feature-ref.md:85`。
  - `grep -nF '比较单元' plan.md data-model.md quickstart.md feature-ref.md research.md` → 仅 `plan.md:41`（「产物类比较单元」，无定义）。
  - `grep -nF 'aaccec31d' plan.md data-model.md quickstart.md feature-ref.md research.md` → 仅 `plan.md:41`、`feature-ref.md:85`；`data-model.md:149` 未含基线指称。
- **propagation_surface**: `SC-009 scope containment（允许差异集归类）/ plan → tasks / implementation`

### r2-a2-F012

- **id**: `r2-a2-F012`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:36`（Storage）；`.specify/specs/125-gitignore-discipline/data-model.md:71-72`（E-6）、`:149`（I-10）；`.specify/specs/125-gitignore-discipline/plan.md:192-227`（EAS）
- **statement**: 授权记录承载面与允许变更边界不一致：plan.md:36 与 data-model.md:71-72 允许授权记录落在「阶段 `test-evidence/` 文件或运行 session / closeout 记录」，而 I-10（data-model.md:149）的证据落点类只覆盖「本 spec 子树 `test-evidence/` 与 `notes/` 下的带日期证据文件」，EAS 33 行无 session / closeout 路径；若授权记录落到运行 session / closeout 记录，将落在允许变更集之外（与 I-10 / SC-009 的范围闭合冲突），且该承载面在域内无路径定义。
- **evidence**（可复算）:
  - `grep -n 'session' plan.md data-model.md quickstart.md feature-ref.md research.md` → 仅 `plan.md:36`、`data-model.md:71`（「运行 session / closeout 记录」）。
  - `data-model.md:149` I-10 引文（证据落点类仅 `test-evidence/` 与 `notes/` 下的带日期证据文件）；EAS 分类计数 33 行中无 session/closeout 行。
- **propagation_surface**: `plan → tasks / implementation（授权记录落点）/ SC-009 范围核对`

## Round-1 residue dispositions（本域 8 条，全量）

| Round-1 id | R1 severity | disposition | reason |
|------------|-------------|-------------|--------|
| `a2-F001` | MEDIUM | deferred | 未修复（carried → `r2-a2-F001`）：读域 5 文件自 `9f1e77d8a` 后无变更；M-07 仍缺、EP-005 仍引 M-07。 |
| `a2-F002` | LOW | deferred | 未修复（carried → `r2-a2-F002`）：PA6/EP-003/quickstart S-2 仍将 collect-only 读数记为 M-06；research M-06 块仍不含该内容。 |
| `a2-F003` | MEDIUM | deferred | 未修复（carried → `r2-a2-F003`）：PA3 / E-6 / V-05 三处 `record:` 校验仍逐级弱化（V-05 仍无 `.md` 与根相对）。 |
| `a2-F004` | MEDIUM | deferred | 未修复（carried → `r2-a2-F004`）：`notes/` 仍仅见于 data-model.md:149，plan 结构树/EAS 仍无定义与落位。 |
| `a2-F005` | MEDIUM | deferred | 未修复（carried → `r2-a2-F005`）：Inherited Blockers `deferred_tasks=` 读数仍只列 083/091/111，124 仍缺读。 |
| `a2-F006` | LOW | deferred | 未修复（carried → `r2-a2-F006`）：plan.md:42 仍写「6 + 6」，EAS `feature-delivery` 仍为 14 行。 |
| `a2-F007` | MEDIUM | deferred | 未修复（carried → `r2-a2-F007`）：quickstart.md:17-18 仍为二值「已忽略放行、未覆盖拒绝」。 |
| `a2-F008` | LOW | deferred | 未修复（carried → `r2-a2-F008`）：research.md:130-132 仍称 6 个使用点；F-5 复算仍为 16 行 / 10 文件。 |

- **Residue counts**: fixed = 0 / deferred = 8 / rejected = 0（8/8 复核仍成立；本域未被 Round-1 修复触碰）。

## Coverage / Linkage 核对摘要（域内可复算）

| 核对项 | 读数 | 结论 |
|--------|------|------|
| Constitution Check 行数/结构 | 25 行（I–XXV），25/25 `✅ Pass`（plan.md:63-93）；判据范围声明 L61；Re-check L95 | 与 research M-01 的 live roster 25 条及末条 `XXV. Commission Fidelity` 一致；原则名称/正文对 `.specify/constitution.md` 的比对为 cross-domain，未判定 |
| Decision Tensions 锚位/记录 | `## Constitution Check`(L57) → `## Decision Tensions`(L97) → `## Project Structure`(L134)；T-001..T-003 连续唯一、字段齐全、`binding_constraints` 双极、`expected_sacrifice` 非空 | anchor 结构满足；代价可解析性（SC-002/003/006 Source ↑/↓）属 requirements.md / `validate-decision-tensions.py`（cross-domain，未判定） |
| Expected Artifact Set | 33 行 = standard-spec-stage 12 + feature-delivery 14 + pinned-test 5 + lifecycle-target 2 | 分类闭合；Scale/Scope 摘要计数 drift 见 r2-a2-F006 |
| Fact Impact Sweep → EAS | affected 4 测试文件 / 6 fact entries（F-6、F-6b、F-7、F-8、F-9、F-10）全部落 EAS `pinned-test` | 覆盖闭合（plan.md:95 ⑤ 成立） |
| Mirror Obligations | 6 源行 ↔ 6 镜像 + 1 no-mirror 行；基线计数 23/540/163/20/139/139 在 plan / quickstart / feature-ref / research 四处一致 | 一致；与 quickstart S-3 判定口径一致 |
| Execution Premises | EP-001..EP-006；EP-001/002/004/006 锚 M-01/02/05/06/09 可定位；EP-003 → M-06 内容不匹配（r2-a2-F002）；EP-005 → M-07 缺失（r2-a2-F001） | 4/6 锚点可定位，2 条待修 |
| Inherited Blockers | 依赖声明 5 份；三源读数 2 行 + 哨兵 1 行；`deferred_tasks=` 缺 124（r2-a2-F005） | 待补 |
| data-model 连续编号 | E-1…E-11（11）、I-01…I-10（10）、V-01…V-12（12） | 无缺号/重号；与 plan.md:466 一致 |
| feature-ref FR→条款 | FR-001…FR-023 共 23 行；C-01…C-24 全部被 ≥1 FR 覆盖；文件列与 EAS 契约条款区间无错配 | 域内映射闭合；条款正文一致性 cross-domain |
| feature-ref SC→证据 | SC-001…SC-010 共 10 行，均非空 | 完整；证据文件本体 cross-domain |
| feature-ref 镜像/边界 | 交付根 6 行 / 镜像映射 6 源行 + 1 no-mirror 行 / 跨特性边界 5 行（046/083/091/111/124） | 与 plan EAS、Inherited Blockers 依赖集一致 |
| research 结构 | Q1–Q8（8）、C-D1…C-D6（6）、M 锚点 10/11（缺 M-07，r2-a2-F001） | 除 M 锚点外编号闭合 |
| 旧措辞重点核对 | check-ignore 默认查询（r2-a2-F009）/ 带日期证据谓词（r2-a2-F010）/ 允许差异集派生（r2-a2-F011） | 三类旧措辞残留均检出（均需与 Round-1 修订后的 requirements/contracts 对齐） |

## Cross-domain 边界（需提及、未作为判定依据）

- `cross-domain`: `.specify/specs/125-gitignore-discipline/requirements.md`（23 FR / 10 SC / Measurement Sources / FR-006/015 修复后措辞）— 未读；r2-a2-F009/F010/F011 的跨域对照对象，需由覆盖该域的分析包/验证器核对。
- `cross-domain`: `.specify/specs/125-gitignore-discipline/contracts/*.md`（C-01…C-24 正文；gate-interface 判定与包含性、guard-and-wiring C-23 允许差异集口径）— 未读。
- `cross-domain`: `.specify/specs/125-gitignore-discipline/tasks.md` — 存在但不在读域；plan→tasks 覆盖链闭合性未判定。
- `cross-domain`: `.specify/constitution.md`（25 条原则正文、v1.22.0）— 未读；Constitution Check 仅做行数/编号/内部一致性核对。
- `cross-domain`: `tests/**`（Fact Impact Sweep 行号/当前值/钉值、pinned-test 基线）与 `test-evidence/research-measurements.txt`（M-06/M-07 原始读数是否存续）— 未读。
- `cross-domain`: `.specify/features.md`、`.specify/features/125-gitignore-discipline.md`（Feature 125 登记行与详情文件）— 未读；域内 feature id/name `125 / Gitignore Discipline（忽略纪律）` 自洽。
- `cross-domain`: decision-tension / acceptance-hardening / closed-set-claims 等 owner 规则文档 — 未读；Decision Tensions 与 containment claim 仅按 analyze-artifacts 口径与域内文本核对。
