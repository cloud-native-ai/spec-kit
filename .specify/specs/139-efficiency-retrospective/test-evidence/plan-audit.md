# Plan-stage same-author audit — 139-efficiency-retrospective (2026-12-24)

Condition: same-author（plan artifacts — `plan.md`、`research.md`、`data-model.md`、`contracts/` ×3、`quickstart.md`、`feature-ref.md`，以及生命周期两载体 plan 注记 — 由本会话同一执行者撰写，并同时由该执行者完成 Constitution Check 与 Post-Generation Quality Gate 自评）。按 `.specify/shared/workflow/objective-analysis-gate.md` 将检测委派给两个全新上下文、严格只读的子代理，二者作用域互不相交（不写盘、不派发驱动；派发载荷注入 fast-fail 子句；回传要求显式 `ANOMALY:` 行）：

- **Audit A — plan compliance & scope**：`plan.md` Constitution Check（26 行 vs 宪法标题）、Decision Tensions（6 条记录语法/可采纳性/SC Source 映射）、Project Structure + EAS（27 成员、类别/动作、lifecycle target、镜像对）、Fact Impact Sweep（含 brief 要求的全仓非测试交付面扫描）、Execution Premises、Inherited Blockers、Phase 1 计数、SC Acceptance Coverage、生命周期载体。
- **Audit B — artifact consistency & testability**：`contracts/*` × `data-model.md` × `quickstart.md` × `feature-ref.md` × `research.md` 内部一致性、条款连续性/引用组/FR-SC 覆盖、SSOT（不得复述 requirements 拥有的闭集/谓词/优先序）、quickstart route/前提/teardown 与命令有效性、overlap 表与 overlap-plan.json 一致性、占位符/审议标记卫生。

两个审计均完成并返回显式 `ANOMALY:` 行（`AUDIT-A-DONE` / `AUDIT-B-DONE`）；未由审计者修改任何文件。审计前提由编排者在派发前机械派生（EAS 行数 27=10/13/2/2；条款 14/12/12=38；requirements 22 FR / 11 SC；决策张力 6 条；Sweep 9+1 类；overlap=30/22 same/8 nested/28 specs/checked 121/current_paths 2）。

## Audit A — findings and disposition

| # | Propagation | Severity | Location | Issue | Disposition |
|---|-------------|----------|----------|-------|-------------|
| A1 | `feature-ref.md` / `plan.md` | major | `plan.md:24` | Scale/Scope 写 EAS 固定成员 28，实际 EAS 表 27，且与 `plan.md:368` 的 27 自相矛盾；`feature-ref.md` §8 继承为 10+14+2+2=28 | **Fixed**：`plan.md:24` 改 27（并同步事实类为 10）；`feature-ref.md` §8 改 feature-delivery 13、合计 27；`eas-members.txt` 实测 27 与表一致 |
| A2 | `feature-ref.md` / `tasks.md` | major | `feature-ref.md:165` | §8 写 feature-delivery 固定成员 14，实际 13 | **Fixed**：见 A1；逐类列出 13 项（脚本 2 + framework-map 2 + A/B/C 固定骨架 9） |
| A3 | `plan.md` / `verification.md` | major | `plan.md:228-326` | 缺 brief 要求的全仓非测试交付面扫描与读数（只扫 `tests/`；未列只读面判不改与 022/136/137/138 边界） | **Fixed**：`plan.md` § Fact Impact Sweep 增 F-10（scope=全仓工作树、排除 `.git` 与 dated 只读面；含只读面 diff=0、计划实现路径 absent 预期、093/136/137/138 状态未动、features 133 一致）；原始读数落 `test-evidence/fullrepo-scan.txt`；Reading/Phase 1/feature-ref §6 同步为 10 事实类 |
| A4 | `test-evidence/*` / plan closure | minor | `plan.md:358,367,370,385-386`、`quickstart.md:6,24`、`feature-ref.md:102,167`、载体 | 引用 `plan-gates.txt` / `plan-audit.md` / `plan.jsonl` / `plan-gitignore-gate.txt`，审计时四文件未落盘 | **Fixed**：在最终 capture 前生成四文件（并由重叠/门禁复跑读数填充）；`plan-audit.md` 即本文件 |
| A5 | `.specify/features/139-efficiency-retrospective.md` | minor | 详情 `## Status Tracking` | 缺 plan 行；与 `feature-ref.md` §8 声明不符 | **Fixed**：补 `## Latest Review` plan 记录与 Status Tracking `2026-12-24 \| plan \| Planned` 行；`feature-ref.md` 声明与文件一致 |

## Audit B — findings and disposition

| # | Propagation | Severity | Location | Issue | Disposition |
|---|-------------|----------|----------|-------|-------------|
| B1 | `scripts/python/retrospective-closure-check.py` | major | contracts C-07/C-08/C-11/C-15/C-17/C-19/C-21/C-30/C-31/C-32；data-model I-07/I-09 | SSOT：契约/数据模型复述 requirements 拥有的闭集枚举、谓词公式、失配优先级、冲突优先序、维度表等（C-15 复制 loss/F/F_rep/F_non/三分支公式；C-11 复制失配优先级列表；C-32 复制冲突优先序 ①②③④；C-31 复制 D1–D8；C-08 复制 verdict/mismatch 子集） | **Fixed**：C-15 改指针（`requirements.md` § 分类取值与谓词 为唯一 owner）；C-11 改指针到 § 分类取值与谓词 + § 判定细则 → § 判定边界与合法配对；C-32 改指针到 § 稳定键、归并与冲突；C-31 改维度 owner 指针；C-08 改引 § 证据指针与缺口 证据路由（正向判定与静态反证集合以 owner 为准，计划只拥正向运行证据根集合）；C-07/C-17/C-19/C-21 去除枚举复制改「触发判定/取值 owner」指针；data-model I-07/I-09 改引 owner；C-30 扩展为运行时解析闭域+配对+谓词+证据路由+repairability 映射+可行性域，仍禁止脚本第二份常量 |
| B2 | `scripts/python/retrospective-closure-check.py` | major | `data-model.md:207,229,53` | V-05 未覆盖 I-05 的共享聚合记录文件禁令（无规则可发现 `retrospective/records.json` 等聚合文件） | **Fixed**：改 E-02 载体禁令、I-05 与 V-05（`record-json-invalid`）：`retrospective/` 除固定文件与 `records/*.json` 外不得存在其他 `.json`；`records/*.json` 每个恰对应一个 `key` |
| B3 | `tests/contract/test_retrospective_closure_contract.py` | major | `quickstart.md` S-7 | 空证据行突变正则对标准 markdown 表是 no-op，无法触发零空证据规则；且假定真实 bundle 已触发 re-examine | **Fixed**：重写 S-7：前提改为契约测试夹具构造器生成的**触发 re-examine** 合规 bundle；用逐行解析表格数据行的 Python 将首个数据行 `evidence` 置 `-`（断言恰改一行），并把 `**feasibility**` 改 `maybe`；首轮 assert exit 0、突变后 assert exit 1 且 finding=`reexamination-report-invalid` |
| B4 | `tests/contract/test_retrospective_closure_contract.py` | major | `quickstart.md` S-6 | 删除字典序第一条记录不保证对应 spec 失去其唯一记录，`spec-without-records` 不必然触发 | **Fixed**：S-6 改为 python 删除 `source_spec==first` 的**全部**记录，保证至少一个 IN spec 无记录，finding 必含 `spec-without-records` |
| B5 | `tests/contract/test_retrospective_closure_contract.py` | major | `quickstart.md` S-4 | 直接复制真实 bundle 并硬编码 `disposition='repair'`、不改 F/F_rep/F_non/input/占位与维修条目，首次运行未必 pass；`F_non empty` 文案与谓词不一致 | **Fixed**：S-4 前提改为契约测试夹具构造器生成的**单支 `repair`** 合规 bundle（F/F_rep/F_non/input/gap_count 自洽、维修条目 1:1、re-examine 占位合法），移除硬编码突变；场景只验证首轮 pass 与删除占位后 block |
| B6 | `test-evidence/*` | major | 同 A4 | 四个被引证据文件在审计时缺席 | **Fixed**：同 A4，全部落盘 |
| B7 | `tasks.md` | major | `plan.md:24 vs 368; feature-ref.md:165; eas-members.txt` | EAS 计数 28/27/14 三方矛盾 | **Fixed**：同 A1/A2；`eas-members.txt` member_count=27 |
| B8 | `none` | minor | `scope-and-records.contract.md` C-11 | 引用不存在的 `requirements.md § 失配` 标题 | **Fixed**：改为 `requirements.md` § 分类取值与谓词 的失配行与 § 判定细则 → § 判定边界与合法配对 |
| B9 | `tasks.md` | minor | `feature-ref.md` §5 SC-001…SC-011 | SC→clause 映射与条款尾标不一致（SC-008 误引 C-16、漏 C-26；SC-002/004/005/007 漏 C-30；SC-009 漏 C-13 等） | **Fixed**：§5 各行改为按 `clause_extract` 尾标机械派生后的精确条款集（程序比对 0 差异） |
| B10 | `none` | minor | `research.md` M-07/M-08 | M-07 写 136 test-evidence 141 文件实为顶层条目（递归 150）；M-08 写「九个」却列 12 个文件 | **Fixed**：M-07 改递归文件计数（093=117、136=150、138=224）并说明顶层差异；M-08 改为「requirements 现状锚点的九个在位 + 三个补充（serial/effective/run-determination），合计 12 文件」 |
| B11 | `none` | minor | `data-model.md` E-02 | 载体行「最多一个顶层键 schema」与字段表多顶层字段矛盾 | **Fixed**：改为「UTF-8 JSON 对象，顶层含 `schema` 及 E-02 字段表所列全部必填字段」，并写明聚合文件禁令 |

## Anomaly lines returned by detectors

- Audit A: `ANOMALY: [A1] …28 vs 27…; [A2] …14 vs 13…; [A3] …缺全仓非测试交付面扫描…; [A4] …四证据文件缺席…; [A5] …Status Tracking 缺 plan 行…`
- Audit B: `ANOMALY: plan-stage artifacts and lifecycle records claim plan-gates.txt / plan-audit.md / plan.jsonl / plan-gitignore-gate.txt … do not exist …`
- 处置：全部纠正类（与已记录意图一致的机械修正，无两种读法之争），已在 capture 前修复并重跑确定性门；无遗留裁定项。

## Post-fix re-verification (2026-12-24)

- `validate-requirements.py`：status ok；7 checks pass；0 error / 0 warning；scanned 443 lines / 33 definition rows / 0 shared strings；rc 0。
- `clause_extract.py`：3 files `md-bold-closed`；clauses 14+12+12=38；C-01…C-38 唯一且连续；rc 0；FR→clause 22/22 与 SC→clause 11/11 全覆盖；feature-ref §4/§5 与尾标机械比对 0 差异。
- `validate-decision-tensions.py --spec ...`：status ok；6 records；0 error / 0 warning；channel HIGH-or-0 high=0；rc 0。
- `pre-analyze-check.py --stage plan --spec-dir ... --repo .`：decision=pass；errors=0；advisories=29（全部为预期 missing-path：计划实现交付路径与 quickstart 临时夹具/新守卫/新脚本路径）；waived=0；fr=22 sc=11 clauses=38 files=10；rc 0。
- `overlap-check.py --json-out .../overlap-plan.json`：decision=overlap；checked=121；current_paths=2；overlaps=30（22 same-path / 8 nested；28 specs）；rc 1；逐条裁决见 feature-ref §7。
- `flow-class-check.py --action lookup --unit-id spec:139-efficiency-retrospective`：execution / - / source=declaration；rc 0。
- `sync-mirrors.py --check`：rc 0（templates 22 / skills/external 540 / skills/internal 163 / agents 20 / scripts 147 / shared 153 byte-identical；6 projections ok）。
- EAS snapshot recompute：member_count=27；list_sha256 与 `test-evidence/eas-members.txt` 头一致（见 plan-gates.txt）。
- E3：`test-evidence/plan.jsonl` `not-run-docs-only`（stage_base=`7a2c7bbcb211dad29bfd739c6ef84b62b6acfed4`）；未运行测试套件、未 `--full`。

**Downgrade note**：审计为 detection-only（检测代理未给严重度之外的验证轮）；全部修复由 plan 作者执行，并以确定性门复跑（上节）验证，未追加第三轮子代理验证。same-author 条件成立；检测按 A/B 分工；审计返回 16 条审计行（Audit A 5 行：3 major + 2 minor；Audit B 11 行：7 major + 4 minor；跨审计重叠 3 组，去重 13 项问题），全部在最终门禁 capture 前处置。完整读数落 `test-evidence/plan-gates.txt`。
