# Analyze Round 3 — Package `analyze-r3-a2` Findings

- line: `125-gitignore-discipline`
- run: `r20261214T125243Z-125a`
- package: `analyze-r3-a2`
- round: 3（全量重跑：Round 2 修复 `7b9d62e72` 触碰 3/3 域，按增量复检协议「超过半数域被触碰 → 强制全量重跑」，对全量严重级 C/H/M/L 重审）
- date: 2026-12-14
- mode: 有界只读全量检测（Round 3）；§5.5 独立验证波由编排者派发，本包未执行
- read domain（文件级互斥；仅作判定依据）:
  - `.specify/specs/125-gitignore-discipline/plan.md`
  - `.specify/specs/125-gitignore-discipline/data-model.md`
  - `.specify/specs/125-gitignore-discipline/quickstart.md`
  - `.specify/specs/125-gitignore-discipline/feature-ref.md`
  - `.specify/specs/125-gitignore-discipline/research.md`
  - `.specify/specs/125-gitignore-discipline/test-evidence/analyze/r2-a2-findings.md`（仅作 Round-2 residue 对照，不作判定对象）
- 口径 owner（仅方法）: `.specify/skills/internal/analyze-artifacts/SKILL.md`、`references/detection-and-severity.md`、`references/validation-and-report.md`
- 域状态（实测）: Round-2 修复提交 `7b9d62e72` 改动本域 5 份设计批件（plan/data-model/feature-ref/research；quickstart 未改）；`git status --porcelain` 为空。

## 异常行

未发现异常

## 严重级计数（Round-3 findings，含 carried-over）

| CRITICAL | HIGH | MEDIUM | LOW | Total |
|----------|------|--------|-----|-------|
| 0 | 0 | 6 | 4 | 10 |

- New findings（1）: MEDIUM 1（`r3-a2-F010`）。
- Carried-over（9）: MEDIUM 5 / LOW 4（其中 `r3-a2-F004` 为残余收窄后由 MEDIUM 降为 LOW）。

## Rerun delta（本域）

- **Resolved Since Last Run**: `r2-a2-F009`（`--no-index` 候选判定口径同步）、`r2-a2-F010`（dated-record 谓词同步）、`r2-a2-F011`（允许差异集/比较单元/基线定义同步）——均 fixed。
- **Partially fixed（残余 carried）**: `r2-a2-F004` 的定义与机械复算已补齐；残余「结构树未列 `notes/`」收窄为 `r3-a2-F004`（LOW）。
- **New Since Last Run**: `r3-a2-F010`（`check-ignore` 动作自身查询口径未随 `--no-index` 同步，新检出）。
- **Carried over**: `r3-a2-F001`…`r3-a2-F008` ← `r2-a2-F001`…`r2-a2-F008`；`r3-a2-F009` ← `r2-a2-F012`。

## Findings

### r3-a2-F001

- **id**: `r3-a2-F001`
- **severity**: MEDIUM
- **category**: inconsistency
- **carried_from**: `r2-a2-F001`（← `a2-F001`）
- **artifact**: `.specify/specs/125-gitignore-discipline/research.md:5,27,41`；`.specify/specs/125-gitignore-discipline/plan.md:55,74,142,431,470`
- **statement**: research.md 的 M 系列实测锚点仍缺 `M-07`（实有 10 个：M-01…M-06、M-08…M-11），但 research.md 自称记录 `M-01…M-11`，plan 多处同述，且 EP-005 的 Evidence 直接引用 `M-07`（五模块 `grep -c '^def test_'` → 11 / 18 / 4 / 4 / 3 = 40）；域内没有 M-07 条目可复核。另 M-10（L27）仍排在 M-03（L41）之前，编号未按出现序排列。
- **evidence**（可复算）:
  - `grep -oE 'M-[0-9]{2}' research.md | sort -u` → `M-01 M-02 M-03 M-04 M-05 M-06 M-08 M-09 M-10 M-11`（无 M-07，共 10 个）。
  - `grep -n 'M-07' plan.md data-model.md quickstart.md feature-ref.md research.md` → 仅 `plan.md:431`（EP-005 行）。
  - 自称/陈述锚：`research.md:5`（`M-01…M-11`）；`plan.md:55,74,142,470`。M-10 先于 M-03：`research.md:27` vs `:41`。
- **propagation_surface**: `plan → tasks / implementation（EP-005 前提的证据可追溯性）`

### r3-a2-F002

- **id**: `r3-a2-F002`
- **severity**: LOW
- **category**: inconsistency
- **carried_from**: `r2-a2-F002`（← `a2-F002`）
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:51,429`；`.specify/specs/125-gitignore-discipline/quickstart.md:36-38`；`.specify/specs/125-gitignore-discipline/research.md:103-120`
- **statement**: plan 的 PA6 与 EP-003 把 `run-tests.sh --collect-only … → 11 tests collected, rc 0；--help 列出 --names-out` 记为 `M-06`，但 research.md 的 M-06 块（L103–120，标题 `**M-06 镜像与生成器**`）只记录 sync-mirrors 镜像对、init `copy_local_templates` 与 generator，不含 run-tests/collect-only/names-out；quickstart S-2 前提 2（L36–38）又以 `test-evidence/research-measurements.txt` M-06 指称同一读数。读域内 M-06 锚点的内容与 plan 的引用不对应。
- **evidence**（可复算）:
  - `grep -nE 'run-tests|names-out|collect-only|11 tests' research.md` → 仅 `research.md:155`（Q7 泛述 `scripts/bash/run-tests.sh`）；M-06 块 L103–120 内零命中。
  - `plan.md:429`（EP-003 Evidence）：`M-06：SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_temp_directory_discipline.py → 11 tests collected, rc 0；--help 列出 --names-out（名称级失败清单）`。
  - `plan.md:51`（PA6）：`run-tests.sh --collect-only` 仅作机制测量记录于 M-06；`quickstart.md:37-38`：`见 test-evidence/research-measurements.txt M-06`。
- **propagation_surface**: `plan → tasks / implementation（EP-003 前提的证据可追溯性）`

### r3-a2-F003

- **id**: `r3-a2-F003`
- **severity**: MEDIUM
- **category**: inconsistency
- **carried_from**: `r2-a2-F003`（← `a2-F003`）
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:48`；`.specify/specs/125-gitignore-discipline/data-model.md:68,157`
- **statement**: 授权记录 `authority` 的 `record:` 形态校验规则三处逐级弱化仍未修：PA3 要求「仓库根相对 `.md` 路径」+「非空具名裁定」；E-6 要求「已存在仓库内 `.md` 路径」（去掉「仓库根相对」与「非空」）；V-05 只写「解析到仓库内存在的文件且裁定字面出现」（再去掉 `.md` 扩展名与根相对约束）。作为校验规则的 V-05 弱于实体约束与计划裁决，可导致实现接受非 `.md` 或非根相对路径，与 PA3/E-6 不一致。
- **evidence**（可复算）:
  - `plan.md:48`：`record:<仓库根相对 .md 路径>#<非空具名裁定>（路径可解析且裁定字面出现）`。
  - `data-model.md:68`：`record:<已存在仓库内 .md 路径>#<具名裁定>（裁定字面须出现在该文件）`。
  - `data-model.md:157`：`V-05 authority 的 record: 形态必须解析到仓库内存在的文件且裁定字面出现；…`（无 `.md`、无「仓库根相对」）。
- **propagation_surface**: `gate-interface.contract（C-08…C-13，cross-domain）/ tests/contract/test_gitignore_discipline.py / implementation`

### r3-a2-F004

- **id**: `r3-a2-F004`
- **severity**: LOW
- **category**: inconsistency
- **carried_from**: `r2-a2-F004`（← `a2-F004`；Round-2 修复后收窄，严重级由 MEDIUM 降为 LOW）
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:138-152`（`:147`）、`:36,41,471`；`.specify/specs/125-gitignore-discipline/data-model.md:71,149`
- **statement**: Round-2 修复已补齐「证据落点类」定义与机械复算（`plan.md:36,41,471` 与 `data-model.md:71,149` 统一为路径族谓词：`test-evidence/`、`notes/` 下全部文件 + spec 根 `coverage-baseline.txt`），原「无定义 / 不可机械复算」缺陷闭合；残余：plan 的 Documentation 结构树（L138–152，仅 L147 `test-evidence/`）仍未列 `notes/`，允许差异集的路径族在结构树中没有落位。
- **evidence**（可复算）:
  - `grep -n 'notes/' plan.md` → 仅 `36,41,471`；`sed -n '136,152p' plan.md` 的结构树无 `notes/` 条目。
  - `grep -n 'notes/' data-model.md` → `71,149`（路径族谓词两处完整展开）。
- **propagation_surface**: `none`

### r3-a2-F005

- **id**: `r3-a2-F005`
- **severity**: MEDIUM
- **category**: coverage-gap
- **carried_from**: `r2-a2-F005`（← `a2-F005`）
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:446-448,454`（Inherited Blockers）；`.specify/specs/125-gitignore-discipline/research.md:167-175`（`:173`）
- **statement**: Inherited Blockers 三源抽取读数对第三源 `deferred_tasks=` 仍只枚举 `083`/`091`/`111` 并称均为空；依赖 `124` 有 `verification.md`（同段引 `124:SC-008_status`，plan:447 / research:171），却未给出 `124` 的 `deferred_tasks=` 读数；哨兵行（plan.md:454）与 research Q8（L173–175）亦未覆盖该缺读。若 `124` 存在非空 `deferred_tasks=`，将漏掉一行 Inherited Blocker，三源抽取读数不完整。
- **evidence**（可复算）:
  - `grep -n 'deferred_tasks' plan.md research.md` → `plan.md:447`（083/091/111）、`plan.md:454`、`research.md:173`（083/091/111）；均无 `124`。
  - 同段引 `124:SC-008_status（L311）`（`plan.md:447`、`research.md:171`），证明 `124` 的 verification 文件可读；三源枚举集合 {046,083,091,111,124} 中第三源只覆盖 {083,091,111}（046 已注明无 verification）。
- **propagation_surface**: `plan → tasks / implementation（Inherited Blockers 完整性）`

### r3-a2-F006

- **id**: `r3-a2-F006`
- **severity**: LOW
- **category**: inconsistency
- **carried_from**: `r2-a2-F006`（← `a2-F006`）
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:42`（Scale/Scope）；`.specify/specs/125-gitignore-discipline/plan.md:192-226`（EAS）
- **statement**: Scale/Scope 仍写「框架源 6 个编辑/新建面 + 6 个 `.specify/` 镜像」，但 EAS 的 `feature-delivery` 共 14 行：除 6 个框架源 + 6 个镜像外还含 2 个 live 编辑面 `.specify/constitution.md`（L208）与 `.specify/instructions.md`（L211）；摘要计数漏掉 2 个 live 交付面（6+6=12 ≠ 14）。
- **evidence**（可复算）:
  - EAS 分类计数：`standard-spec-stage 12 / feature-delivery 14 / pinned-test 5 / lifecycle-target 2`（合计 33 行、33 unique path；`plan.md:192-226`）。
  - `feature-delivery` 14 行 = 6 框架源 + 6 `.specify/` 镜像 + `.specify/constitution.md`（L208）+ `.specify/instructions.md`（L211）。
  - `plan.md:42` 原文只列 `6 + 6`。
- **propagation_surface**: `none`

### r3-a2-F007

- **id**: `r3-a2-F007`
- **severity**: MEDIUM
- **category**: inconsistency
- **carried_from**: `r2-a2-F007`（← `a2-F007`）
- **artifact**: `.specify/specs/125-gitignore-discipline/quickstart.md:17-18`；`.specify/specs/125-gitignore-discipline/data-model.md:55-58,82,119,144`；`.specify/specs/125-gitignore-discipline/plan.md:123-132`（T-003）
- **statement**: quickstart S-1 第 2 步仍把落盘前校验压缩为「已忽略放行、未覆盖拒绝」二值：① 漏 `non-git` 第三判决（`check-ignore` 封闭三值、exit 2、I-05 禁止假绿）；② 未区分临时物与意图交付物——按 E-5 判定序，被忽略路径无有效 E-6 授权应判 `ignored`（拒绝），意图交付物被宽 pattern 命中须先修正规则或走授权（E-7 dated-record），不能笼统「已忽略放行」。与 E-5/E-10/I-05 的封闭判定序不一致。
- **evidence**（可复算）:
  - `quickstart.md:17-18` 原文：`2. 落盘前校验：以 git check-ignore 为唯一 oracle（gitignore-gate.py check-ignore）；已忽略放行、未覆盖拒绝并按上一步处置。`
  - `data-model.md:119`：`check-ignore 判决封闭三值：ignored / not-ignored / non-git`；`data-model.md:57`：忽略集合中有有效 E-6 授权才 `ignored-authorized`，否则 `ignored`；`data-model.md:144` I-05 禁止 `non-git` 假绿。
  - `data-model.md:82`：`dated-record … 被宽 pattern 命中须修正规则或走 git add -f 授权（无授权判 ignored）`。
- **propagation_surface**: `quickstart S-1 → implement 场景测试与操作者推演`

### r3-a2-F008

- **id**: `r3-a2-F008`
- **severity**: LOW
- **category**: inconsistency
- **carried_from**: `r2-a2-F008`（← `a2-F008`）
- **artifact**: `.specify/specs/125-gitignore-discipline/research.md:133-138`（M-08 / Q6）；`.specify/specs/125-gitignore-discipline/plan.md:301-323`（F-5）
- **statement**: research Q6 仍称 `git check-ignore` 的既有同形命中为「6 个既有使用点」，并列出 5 个文件加「等」；而 plan Fact Impact Sweep F-5 的实测命中为 16 行、跨 10 个文件（另含未点名的 `test_summary_writeset.py`、`test_non_disposable_seam.py`、`test_goal_migration.py`、`test_trigger_telemetry.py`、`test_specify_gitignore_install.py`）。两处读数不能互相复算一致（6 ≠ 16 行，亦 ≠ 10 文件）。
- **evidence**（可复算）:
  - `research.md:133` 原文：`git check-ignore 的 6 个既有使用点（test_script_interface_contract.py 注释、test_root_gitignore_anchoring.py、test_temp_directory_discipline.py、test_tools_domain.py、test_directory_governance.py 等…）`。
  - `awk '/^### F-5 /{f=1} /^### F-6 /{f=0} f && /^  - coincidental/{n++} END{print n}' plan.md` → 16；同段 distinct `tests/...` 文件路径 → 10。
- **propagation_surface**: `none`

### r3-a2-F009

- **id**: `r3-a2-F009`
- **severity**: MEDIUM
- **category**: inconsistency
- **carried_from**: `r2-a2-F012`
- **artifact**: `.specify/specs/125-gitignore-discipline/plan.md:36`（Storage）；`.specify/specs/125-gitignore-discipline/data-model.md:71-72`（E-6）、`:149`（I-10）；`.specify/specs/125-gitignore-discipline/plan.md:192-226`（EAS）
- **statement**: 授权记录承载面仍允许落在「运行 session / closeout 记录」（plan.md:36 与 data-model.md:71），而 I-10（data-model.md:149）的证据落点类只覆盖本 spec 子树 `test-evidence/`、`notes/` 下全部文件 + spec 根 `coverage-baseline.txt`，EAS 33 行亦无 session / closeout 路径；若授权记录落到运行 session / closeout 记录，将落在允许差异集（I-10 / SC-009）之外，且该承载面在域内无路径定义。
- **evidence**（可复算）:
  - `grep -nE 'session|closeout' plan.md data-model.md` → 本域相关仅 `plan.md:36` 与 `data-model.md:71`（「运行 session / closeout 记录」）。
  - `data-model.md:149` I-10 引文（证据落点类 = 两子树全部文件 + spec 根 `coverage-baseline.txt`）；EAS 33 unique path 中无 session/closeout 行。
- **propagation_surface**: `plan → tasks / implementation（授权记录落点）/ SC-009 范围核对`

### r3-a2-F010

- **id**: `r3-a2-F010`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/125-gitignore-discipline/data-model.md:18,57,111,119,134`；`.specify/specs/125-gitignore-discipline/research.md:78,83-86,185-189`；`.specify/specs/125-gitignore-discipline/quickstart.md:17`；`.specify/specs/125-gitignore-discipline/plan.md:18,112-114`
- **statement**: Round-2 的 `--no-index` 口径同步只锚定了 `classify` 的候选判定（`data-model.md:57`、`plan.md:112-114` T-002）与 `tracked-ignored` 扫描；`check-ignore` 动作自身对已跟踪/已暂存路径的 git 查询口径（是否传 `--no-index`）在域内仍未定义——E-10 只列判决三值（`data-model.md:119`）与退出码，E-1 仅说 oracle = `git check-ignore`（`data-model.md:18`），research M-05 的原始例示为 `git check-ignore --stdin -z`（`research.md:78`），quickstart S-1 第 2 步以 `gitignore-gate.py check-ignore` 作落盘前唯一 oracle（`quickstart.md:17`）。默认查询与 `--no-index` 会使已跟踪且被忽略路径的判决在 `not-ignored` / `ignored` 间翻转，域内无法判定应取哪一口径。
- **evidence**（可复算）:
  - `grep -nE 'check-ignore.*--no-index|--no-index.*check-ignore' plan.md data-model.md research.md quickstart.md feature-ref.md` → 命中全部绑定 `classify` 候选判定 / `tracked-ignored` 扫描或测量记录（`plan.md:114,119`；`data-model.md:57`；`research.md:84-85,187-188`）；`check-ignore` 动作无 `--no-index` 规定。
  - `data-model.md:119` 仅 `check-ignore 判决封闭三值：ignored / not-ignored / non-git`；`research.md:78` 使用 `git check-ignore --stdin -z`；`quickstart.md:17` 落盘前校验调用 `gitignore-gate.py check-ignore`。
- **propagation_surface**: `plan → implementation（gitignore-gate.py check-ignore 动作查询口径）/ tests/contract/test_gitignore_discipline.py`

## Round-2 residue dispositions（本域 12 条，全量）

| Round-2 id | R2 severity | disposition | reason |
|------------|-------------|-------------|--------|
| `r2-a2-F001` | MEDIUM | deferred | 未修（carried → `r3-a2-F001`）：M-07 仍缺、M-10 仍先于 M-03（research.md:5,27,41；plan.md:431）。 |
| `r2-a2-F002` | LOW | deferred | 未修（carried → `r3-a2-F002`）：M-06 块（research.md:103-120）仍不含 collect-only/names-out 读数；plan.md:51,429 仍引 M-06。 |
| `r2-a2-F003` | MEDIUM | deferred | 未修（carried → `r3-a2-F003`）：PA3/E-6/V-05 三处 `record:` 校验仍逐级弱化（plan.md:48；data-model.md:68,157）。 |
| `r2-a2-F004` | MEDIUM | deferred | 部分修复：定义与机械复算已由 `7b9d62e72` 补齐（plan.md:36,41,471；data-model.md:71,149 统一路径族谓词）；残余「结构树未列 `notes/`」（plan.md:138–152）仍存在 → `r3-a2-F004`（降为 LOW）。 |
| `r2-a2-F005` | MEDIUM | deferred | 未修（carried → `r3-a2-F005`）：`deferred_tasks=` 读数仍只列 083/091/111，缺 124（plan.md:447,454；research.md:173）。 |
| `r2-a2-F006` | LOW | deferred | 未修（carried → `r3-a2-F006`）：plan.md:42 仍写「6 + 6」，EAS `feature-delivery` 仍为 14 行。 |
| `r2-a2-F007` | MEDIUM | deferred | 未修（carried → `r3-a2-F007`）：quickstart.md:17-18 仍为二值「已忽略放行、未覆盖拒绝」。 |
| `r2-a2-F008` | LOW | deferred | 未修（carried → `r3-a2-F008`）：research.md:133 仍称 6 个使用点；F-5 复算仍为 16 行 / 10 文件。 |
| `r2-a2-F009` | HIGH | fixed | `--no-index` 口径已同步：plan.md:112-115,118-121（T-002 decision/antithesis/expected_sacrifice）、data-model.md:57（E-5 判定序 1）、research.md:82-86,185-189（M-05/C-D3）；旧「默认查询」仅余 antithesis 与实测背景（plan.md:115,119；research.md:82,185-186）。 |
| `r2-a2-F010` | HIGH | fixed | 「带日期」旧措辞已清（五文件 `带日期` 0 hit、`dated landing` 0 hit）；dated-record 改按 FR-015(3)/C-15(3) + C-23 路径族谓词或 `--intended`/`--intended-file` 判定：data-model.md:82、research.md:158、feature-ref.md:82；证据落点类展开见 plan.md:36,41,471 与 data-model.md:71,149。 |
| `r2-a2-F011` | HIGH | fixed | 比较单元 / 允许差异集 / 基线已定义且三处一致：plan.md:41、data-model.md:149、feature-ref.md:85（比较单元 = EAS 四类 + 证据落点类；允许差异集 = EAS 33 具名成员 ∪ 证据落点类路径族谓词，机械复算；基线 `aaccec31d`；依赖映射仅校验镜像/投影对子集）；`由被编辑源` 0 hit。 |
| `r2-a2-F012` | MEDIUM | deferred | 未修（carried → `r3-a2-F009`）：session/closeout 承载面仍在（plan.md:36；data-model.md:71），I-10 / EAS 允许差异集未含该路径。 |

- **Residue counts**: fixed = 3 / deferred = 9 / rejected = 0（12/12 复核）。

## Coverage / Linkage 核对摘要（域内可复算）

| 核对项 | 读数 | 结论 |
|--------|------|------|
| 修复重点 1 — `--no-index` 判定口径 | classify 三处一致（plan.md:114 T-002 / data-model.md:57 E-5 / research.md:84,187 C-D3）；`check-ignore` 动作自身口径无规定 | classify 已闭合（F009 fixed）；`check-ignore` 动作口径缺口见 `r3-a2-F010`（NEW） |
| 修复重点 2 — 证据落点路径族谓词 | plan.md:36,41,471 与 data-model.md:71,149 一致：`test-evidence/`、`notes/` 全部文件 + spec 根 `coverage-baseline.txt`；`带日期`/`dated landing` 0 hit | 一致闭合（F010 fixed）；结构树未列 `notes/` 见 `r3-a2-F004`（LOW） |
| 修复重点 3 — 允许差异集 = EAS 33 成员 ∪ 证据落点类 | plan.md:41、data-model.md:149、feature-ref.md:85 一致；EAS 实测 33 行 = 12/14/5/2、33 unique path | 一致，机械可复算（F011 fixed） |
| 修复重点 4 — 比较单元 / 基线定义 | `比较单元` 三处一致（EAS 四类 + 证据落点类）；基线 `aaccec31d` 三处一致 | 一致（F011 fixed） |
| 旧措辞残留扫描 | `带日期` / `dated landing` / `由被编辑源` 五文件各 0 hit；`默认 check-ignore` 仅余 antithesis/测量背景（plan.md:115,119；research.md:82,185-186） | 无旧措辞残留 |
| Constitution Check | 25 行（I–XXV），25/25 `✅ Pass`（plan.md:63-93）；判据范围声明 L61；Re-check L95 | 与 research M-01 的 live roster 25 条一致；原则正文比对为 cross-domain，未判定 |
| Decision Tensions | `## Constitution Check`(L57) → `## Decision Tensions`(L97) → `## Project Structure`(L134)；T-001..T-003 连续唯一、字段齐全、T-002 修复后结构完好 | anchor 结构满足；代价可解析性属 requirements / validator（cross-domain，未判定） |
| Expected Artifact Set | 33 行 = standard-spec-stage 12 + feature-delivery 14 + pinned-test 5 + lifecycle-target 2；33 unique path | 分类闭合；Scale/Scope 摘要计数 drift 见 `r3-a2-F006` |
| Fact Impact Sweep → EAS | affected 4 测试文件 / 6 fact entries（F-6、F-6b、F-7、F-8、F-9、F-10）全部落 EAS `pinned-test` | 覆盖闭合（plan.md:95 ⑤ 成立） |
| Mirror Obligations | 6 源行 ↔ 6 镜像 + 1 no-mirror 行；基线计数 23/540/163/20/139/139 在 plan / quickstart / feature-ref / research 四处一致 | 一致 |
| Execution Premises | EP-001..EP-006；EP-001/002/004/006 锚 M-01/02/05/06 可定位；EP-003 → M-06 内容不匹配（`r3-a2-F002`）；EP-005 → M-07 缺失（`r3-a2-F001`） | 4/6 锚点可定位，2 条待修 |
| Inherited Blockers | 依赖声明 5 份；三源读数 2 行 + 哨兵 1 行；`deferred_tasks=` 仍缺 124（`r3-a2-F005`） | 待补 |
| data-model 连续编号 | E-1…E-11（11）、I-01…I-10（10）、V-01…V-12（12） | 无缺号/重号；与 plan.md:466 一致 |
| feature-ref FR→条款 | FR-001…FR-023 共 23 行；C-01…C-24 全部被 ≥1 FR 覆盖；文件列与 EAS 契约条款区间无错配 | 域内映射闭合；条款正文一致性 cross-domain |
| feature-ref SC→证据 | SC-001…SC-010 共 10 行，均非空；SC-006 / SC-009 已承接修复措辞 | 完整；证据文件本体 cross-domain |
| feature-ref 镜像/边界 | 交付根 6 行 / 镜像映射 6 源行 + 1 no-mirror 行 / 跨特性边界 5 行（046/083/091/111/124） | 与 plan EAS、Inherited Blockers 依赖集一致 |
| research 结构 | Q1–Q8（8）、C-D1…C-D6（6）、M 锚点 10/11（缺 M-07，`r3-a2-F001`） | 除 M 锚点外编号闭合 |

## Cross-domain 边界（需提及、未作为判定依据）

- `cross-domain`: `.specify/specs/125-gitignore-discipline/requirements.md`（23 FR / 10 SC / FR-015(3) / Measurement Sources）— 未读；r3-a2-F003/F007/F010 的跨域对照对象需由覆盖该域的分析包/验证器核对。
- `cross-domain`: `.specify/specs/125-gitignore-discipline/contracts/*.md`（C-01…C-24 正文；C-09/C-11 查询语义、C-15(3)、C-23 路径族谓词）— 未读；r3-a2-F003/F007/F010 与 C-23 展开以域内指针为准。
- `cross-domain`: `.specify/specs/125-gitignore-discipline/tasks.md` — 存在但不在读域；plan→tasks 覆盖链闭合性未判定。
- `cross-domain`: `.specify/constitution.md`（25 条原则正文、v1.22.0）— 未读；Constitution Check 仅做行数/编号/内部一致性核对。
- `cross-domain`: `tests/**`（Fact Impact Sweep 行号/当前值/钉值）与 `test-evidence/research-measurements.txt`（M-06/M-07 原始读数是否存续）— 未读。
- `cross-domain`: `.specify/features.md`、`.specify/features/125-gitignore-discipline.md`（Feature 125 登记行与详情文件）— 未读；域内 feature id/name `125 / Gitignore Discipline（忽略纪律）` 自洽。
- `cross-domain`: decision-tension / acceptance-hardening / closed-set-claims 等 owner 规则文档 — 未读；Decision Tensions 与 containment claim 仅按 analyze-artifacts 口径与域内文本核对。
