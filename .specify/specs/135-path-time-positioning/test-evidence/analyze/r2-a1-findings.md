# Analyze R2 A1 Findings — Feature 135 Path-Time Positioning（文件路径的时空定位）

- **Line / Run / Package / Round**: `135-path-time-positioning` / `r20261222T101738Z-135a` / `analyze-r2-a1` / round 2（full re-run；repair-r1 触碰 3/3 域并改契约面）
- **Read domain（文件级互斥，仅作判定依据）**: `.specify/specs/135-path-time-positioning/requirements.md`; `checklists/requirements.md`; `checklists/requirements-quality-2026-12-22.md`; `.specify/features.md`（135 行及表头/计数）; `.specify/features/135-path-time-positioning.md`; `test-evidence/analyze/a1-findings.md`（仅 carried disposition / residue）; `test-evidence/repair-r1.md`（仅 carried disposition / residue）
- **Calibration owners（只读，格式/严重级）**: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **Write surface**: this file only（未修改任何既有文件；不提交、不 push、不派发、不加载驱动技能、不写状态脊/journal、不切分支）
- **Concurrency reading**: `requested=24 / effective=1 / effective_reason=single-unit`
- **判死读数**: 本包为分析包，非验证器（未派发独立验证器；证据边界见文末）
- **New verdict counts**: CRITICAL 0 · HIGH 0 · MEDIUM 2 · LOW 2 · **total 4**（≤50；无 overflow）
- **Carried dispositions**: fixed 4 / deferred 6 / rejected 0 · **residue rows: 6**（prior MEDIUM 4 / prior LOW 2）

## 检查覆盖摘要（Coverage Summary）

- **FR / SC / US / 结构实测（程序计数，2026-12-22）**：**23 FR**（FR-001…FR-023）、**10 SC**（SC-001…SC-010；`Path: final` 6 / `supporting` 4）、**6 用户故事**、**27 条 Given/When/Then 验收场景**、**26 条 Edge Cases**（lines 212–237；brief 的「46 条?」未命中，域内 requirements/两份 checklist/详情文件一致声明 26，无漂移）、**17 条 A 裁定**（A-01…A-17）、**8 行 RS**、**6 条 EP**（verified 5 / unverified 1〔EP-005〕）、**4 条 Open Questions**（Q-03/Q-04 `resolved`；Q-01/Q-02 `deferred`）、**9 条 Clarifications**（Session 2026-12-22）、**6 个 Shared Strings**（STR-001…STR-006）、**13 行相邻概念边界表**（:272–284，实测 13 数据行）、**14 行采用分类面类表**（:292–305，实测 14 数据行）、**9 条显式排除项**、**8 条 Key Entities**。
- **FR↔SC 覆盖**：23/23 FR 至少被一条 SC bullet 引用（逐 SC 程序抽取：SC-001 FR-002/003/004；SC-002 FR-005/006；SC-003 FR-007/008/009/019；SC-004 FR-005/010/011/012；SC-005 FR-013/014；SC-006 FR-015/016/017/020；SC-007 FR-018/019/022；SC-008 FR-021；SC-009 FR-002/022；SC-010 FR-001/022/023；无遗漏）；**Measurement Sources 10/10**（SC-001 Source…SC-010 Source）。
- **委托原文逐字（实测复算）**：`requirements.md:18` 按窗口 `User description: "` … 行末 `"` 提取 payload＝**114 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`**，与 FR-001 :243、SC-010 :399、`checklists/requirements.md:41`、详情 :25 的声明逐字节一致；repair-r1 未改 `**Input**`（repair-r1.md:5,76）。
- **确定性校验器复跑（只读，`python3 -B` + 禁字节码）**：
  - `validate-requirements.py .specify/specs/135-path-time-positioning/requirements.md` → `status: ok`，7 项检查全 pass（0），`462 lines, 33 definition rows, 6 shared strings`，0 error / 0 warning，rc 0。
  - `validate-checklist.py .../checklists/requirements-quality-2026-12-22.md --requirements .../requirements.md` → `status: ok`，5 项检查全 pass（0），`104 lines, 40 items, 40 traceable, ratio 1.0`，0 error / 0 warning，rc 0。
  - `account-clause-coverage.py .specify/specs/135-path-time-positioning` → `status: ok`，rc 0；claimed clauses 62、FR 23/23 covered、FR uncovered 0、uncovered beyond baseline 0（`[clause-unparsable]` warning 103 为全语料基线项，非本域制品缺陷）。注：SKILL.md §3 示例 `--spec <dir>` 被当前脚本拒绝（`unrecognized option: --spec`），改用文档化位置参数（等价 `--spec-dir`）调用，读数有效。
- **Checklist H-pass**：两份 checklist 均无 `[Gap]` 标签；旧 `checklists/requirements.md` 19 项全 `[x]`；dated 质量清单 40 条 `CHK001…CHK040` 连续唯一（validator 40/40 traceable），40 条均为 `[ ]`（原始态，非 gap）；`unchecked + unraised + undispositioned = 0`。CHK 条目与 dated 清单的「Open findings posture」(:104) 为 checklist 阶段历史记录，repair-r1 按 append-only 约定未改（repair-r1.md:63,84）；其中 CHK013/020/021/026/029/030/032/033/035/038/040 仍为未勾问题，答案/残留见 repair-r1.md 与 requirements 当前文本，不重新计为 finding。
- **Feature 135 两载体绑定**：`.specify/features.md:7` `**Total Features**: 128`；数据行 128、ID 唯一 128（最大 135）；135 行唯一于 line 144，7 列与表头 line 11 一致，Status **Planned**、Detail `.specify/features/135-path-time-positioning.md`、Spec Path `.specify/specs/135-path-time-positioning/requirements.md`、Last Updated 含 `analyze repair-r1` 记录；详情文件 line 6 `**Status**: Planned`、line 8 Last Updated 含 repair-r1 记录、Status Tracking lines 81–85（requirements Draft → clarify Draft → plan/tasks/checklist Planned）；requirements `**Status**: Draft` 为作者标注（:6–9 注释声明非生命周期状态，权威在 features.md Status 列），不构成状态漂移；Feature ID/Name 在两载体与 requirements Related Feature 一致。
- **repair-r1 闭合核验**：a1-F001（format 非法锚点全处落 `invalid-locator`，`unsafe-path` 保持纯路径；全文无「format 非法锚点→unsafe-path」残留）、a1-F002（畸形结构化输入封闭为 schema 级集合；`resolve` 仅内容标识具名例外→`invalid-locator` exit 1；`format` 携带 content_identity→畸形 exit 2）、a1-F003（FR-006 无仓库词法三类别；`parse` 只分类不归一化；`resolve`/`check` 归一化；SC-002 措辞已改）、a1-F004（大写/混合大小写 hex：`parse` 披露 `mutable-ref` 候选、`resolve`/`check` 仅按 ref/tag/branch 解析、无同名 ref 判 `revision-unresolvable`、`format` 拒 `invalid-locator`）均在 requirements 当前文本闭合；残留传播/措辞问题另立新 finding（见下）。
- **执行 pass**：A 重复 / B 歧义 / C 欠指定 / E 覆盖（域内 FR↔SC、US↔Edge）/ F 内部不一致 / G 特性链接与注册 / H 清单均执行；D 宪法对齐仅基于域内「既有约束」指针文本（constitution 本体在域外，未读，未发现可判定冲突）；I Decision Tension 判定对象为 `plan.md`（域外，未评）。
- **抽样为「非 finding」留痕**：旧 `checklists/requirements.md:18` 仍以 repair-r1 前的四类允许差异集公式概述 SC-010（未含新增 glossary 术语登记类）——该文件为 requirements 阶段历史记录（dated 清单 :14 声明不刷新；repair-r1.md:63,84），不作为新 finding；dated 清单「Open findings posture」(:104) 对已修 CHK013/020/021/026 的旧表述同为历史记录；镜像路径、dated 现状锚点与阶段记录按 do-not-flag 不报。

## Carried dispositions（a1-F001…a1-F010）

| finding_id | prior_severity | disposition | 依据（当前文件位置/行号或修复记录） |
|---|---|---|---|
| a1-F001 | HIGH | fixed | `requirements.md:247`(FR-005)/`:248`(FR-006)/`:249`(FR-007)/`:250`(FR-008)/`:251`(FR-009)/`:391`(SC-002)/`:392`(SC-003)/`:235`(Edge)/`:338`(A-05)/`:342`(A-09)/`:454`,`:458`(Clarifications) 一致：format 非法锚点→`invalid-locator` 且不使用 `anchor-unresolvable`；`unsafe-path` 仅路径；`repair-r1.md:10-15` |
| a1-F002 | HIGH | fixed | 畸形结构化输入封闭定义（非 JSON/非 JSON 对象/未知键/类型错误/缺必填/`format` 携带 `content_identity`）见 `:250`(FR-008)/`:251`(FR-009)/`:392`(SC-003)；`resolve` 仅内容标识具名例外→`invalid-locator` exit 1 见 `:247`/`:248`/`:250`/`:229`/`:341`(A-08)/`:342`(A-09)/`:458`/`:460`；`repair-r1.md:17-22`（动作限定残留另立 a1-R2-F002） |
| a1-F003 | HIGH | fixed | 无仓库词法三类别见 `:248`(FR-006)；`parse` 分类不归一化 `:249`(FR-007)/`:252`(FR-010)；`resolve`/`check` 归一化 `:252`；SC-002 `:391` 改为 parse 识别类别 / resolve-check 归一化；`:214`(Edge)/`:339`(A-06)/`:456`,`:458`,`:460`(Clarifications)；`repair-r1.md:24-30`（US-2 措辞残留另立 a1-R2-F001） |
| a1-F004 | MEDIUM | fixed | `:248`(FR-006)/`:252`(FR-010)/`:214`(Edge)：大写/混合大小写 hex 不属提交 ID 类，`parse` 披露 `mutable-ref` 候选，`resolve`/`check` 仅按 ref/tag/branch 解析、无同名 ref→`revision-unresolvable`、不按完整/缩写提交解释；`:235` 与 SC-002 `:391` format 拒 `invalid-locator`；`:339`(A-06)/`:454`,`:456`,`:458`,`:460`；`repair-r1.md:26,28`（SC/夹具追溯残留另立 a1-R2-F003） |
| a1-F005 | MEDIUM | deferred | 仍开放：`:213`(Edge)/`:250`(FR-008「反斜杠形态、NUL/控制字符等」)/`:254`(FR-012)/`:347`(A-14) — 控制字符闭集与反斜杠形态未量化、枚举以「等」收尾、Edge `:213` 漏列中间 `.` 段；repair-r1.md:83 未修 |
| a1-F006 | MEDIUM | deferred | 仍开放：`:262`(FR-019) 仍唯一出现「自身条件表」且「无第二份封闭元组」与「与自身条件表比对」张力未解；`:249`(FR-007)/`:392`(SC-003)/`:396`(SC-007)/`:419`(STR-002) 未说明事实从框架安装还是目标 `--repo` 加载；repair-r1.md:83 |
| a1-F007 | MEDIUM | deferred | 仍开放：`:216`(Edge) 仍写「`rev:path` 组合…按 `invalid-locator` 拒绝」，而 `:248`(FR-006) 规范形态 `<commit-id>:<path>` 接受 `HEAD`/branch/tag 时间组件（字面即 `rev:path` 形状）且 `:252`(FR-010) 接受可变 ref 归一化；冲突未解；repair-r1.md:83 |
| a1-F008 | MEDIUM | deferred | 仍开放：`:249`(FR-007) 批量 `check` 逐项输出与 `:251`(FR-009)「环境/输入错误不得伪造逐项 `resolved`」仍未规定环境错误/用法错误时是否输出逐项行、退出 2 是否允许逐项失败标签、环境检查 vs 逐项求值顺序；`:392`(SC-003)；CHK027 `checklists/requirements-quality-2026-12-22.md:65`；repair-r1.md:83 |
| a1-F009 | LOW | deferred | 仍开放：`:246`(FR-004) 枚举概念 vs 边界表 `:272-284` 实测 13 行；`:257`(FR-014) 枚举面类 vs 采用表 `:292-305` 实测 14 行；两表无枚举→行映射说明/列；CHK007 `:30`、CHK035 `:79`；repair-r1.md:83 |
| a1-F010 | LOW | deferred | 仍开放：SC-010 `:399` 与 Source `:412`、详情 `:71`、旧 checklist `:18` 仍用未绑定占位 `test-evidence/eas-snapshot-<sha>.txt`；requirements/features 域内无具体 sha 名绑定；CHK040 `:90`；repair-r1.md:83（repair 仅在 `:412` 追加 glossary 证据指针，未绑定 `<sha>`） |

### Residue（open prior MEDIUM/LOW，`deferred`；非新 finding）

```
residue | a1-F005 | MEDIUM | deferred | requirements.md:213,250,254,347 — 控制字符/反斜杠形态未量化、开放「等」枚举与 Edge :213 的 . 段漏列
residue | a1-F006 | MEDIUM | deferred | requirements.md:249,262,392,396,419 — 「自身条件表」张力与事实加载仓库未定
residue | a1-F007 | MEDIUM | deferred | requirements.md:216 vs :248,:252 — Edge 拒绝 `rev:path` 组合与 `<accepted-time>:<path>` 合法输入冲突
residue | a1-F008 | MEDIUM | deferred | requirements.md:249,251,392 — 批量 check 在退出 2 环境/输入错误下的逐项输出与检查次序未定
residue | a1-F009 | LOW | deferred | requirements.md:246,257,272-284,292-305 — FR-004/FR-014 枚举与 13/14 行表映射未明示
residue | a1-F010 | LOW | deferred | requirements.md:399,412; features/135-path-time-positioning.md:71; checklists/requirements.md:18 — eas-snapshot-<sha> 占位未绑定
```

## Findings（new since round 1）

### a1-R2-F001 — US-2 叙事与验收场景仍把「识别并归一化」合在「解析」上
- **id**: a1-R2-F001
- **severity**: MEDIUM
- **category**: ambiguity（措辞混用/跨节漂移；`parse` vs `resolve` 归一化归属）
- **propagation_surface**: `plan.md → contracts → tasks.md → tests/fixtures`（US-2 验收场景派生夹具可能把归一化归给 `parse`）
- **artifact**: `requirements.md:124`(US-2 叙事)、`:133`(US-2 Acceptance Scenario 2)、`:249`(FR-007)、`:252`(FR-010)、`:391`(SC-002)；`repair-r1.md:25-30`
- **statement**: repair-r1 已将 SC-002（`:391`）的「解析时归一化」改为「`parse` 识别并披露输入类别（不归一化）、`resolve`/`check` 归一化」，并在 FR-007/FR-010 明确 `parse` 不访问仓库、不归一化；但 US-2 叙事（`:124`）仍写「可接受输入变体（缩写提交、tag、branch、`HEAD`）在解析时被识别并归一化」，US-2 验收场景 2（`:133`）仍写「**When** 执行解析与解析归一化，**Then** 解析器识别其类别，解析结果把时间组件归一化为完整小写提交对象 ID」（承载 FR-006、FR-010、SC-002、SC-004）。在动作名 `parse`/`resolve` 已被 FR-007 封闭为不同语义的语境下，这两处沿用了被修复的同一措辞，存在把 `parse` 读成归一化的歧义，与其承载的 FR-007/SC-002 不一致。
- **evidence**: `grep -n '解析时\|解析归一化\|解析结果把时间组件' requirements.md` → 124, 133；FR-007 `:249`「`parse`（…按 FR-006 无仓库词法规则披露输入类别（不做提交归一化）…不访问仓库…）」；FR-010 `:252`「`parse` 只做无仓库词法分类、不归一化」；SC-002 `:391` 已区分 parse 与 resolve/check；repair-r1.md:25-28 记录 SC-002 措辞修复但未列 US-2 :124/:133。
- **recommendation**: 将 `:124` 与 `:133` 的「解析时…归一化」「解析与解析归一化」改为与封闭动作名一致的表述（如「`parse` 识别并披露类别；`resolve`/`check` 归一化为完整小写提交对象 ID」），并同步由该场景派生的夹具表述；只读建议，不自动编辑。

### a1-R2-F002 — 内容标识-only 具名例外的动作作用域在摘要子句未限定（`format` 退出码 1 vs 2）
- **id**: a1-R2-F002
- **severity**: MEDIUM
- **category**: inconsistency（同一输入「`format` 携带 content_identity」在 FR-009/SC-003 的退出 2 与未限定例外句的退出 1 间字面冲突）
- **propagation_surface**: `plan.md → contracts → tasks.md → tests/fixtures`（`format` 结构化输入含/仅含 `content_identity` 的归类与退出码可被读成 1 或 2）
- **artifact**: `requirements.md:247`(FR-005)、`:250`(FR-008)、`:251`(FR-009)、`:392`(SC-003)、`:229`(Edge Cases)、`:341`(A-08)、`:342`(A-09)、`:248`(FR-006)
- **statement**: repair-r1 在 FR-006 `:248` 与 FR-008 `:250` 把「仅含内容标识而无空间+时间组件的结构化输入」明确限定为 **`resolve` 的具名例外**（`invalid-locator`、退出 1），并把「`format` 携带 `content_identity`」列入 schema 级畸形结构化输入（退出 2）。但该例外在 FR-005 `:247`、FR-009 `:251`、SC-003 `:392`、Edge `:229`、A-08 `:341`、A-09 `:342` 均以不带动作限定的「结构化输入只提供/仅含内容标识而无空间+时间组件」复述：FR-009 `:251` 的 exit-2 列表同时含「含 `format` 携带 `content_identity`」与「仅含内容标识而无空间+时间组件的结构化输入按 `invalid-locator` 退出 1，不属此类」；SC-003 `:392` 同句同列；A-09 `:342` 更将例外括在 `format` 子句内。对「`format` + 仅 `content_identity`」这一输入，字面上同时满足两类互斥归类/退出码（虽可由 FR-006/FR-008 的 `resolve` 限定推得应判 exit 2）。另 `check` 接收结构化输入时是否同享该例外未述。
- **evidence**: `grep -n 'content_identity' requirements.md` → 250, 251, 392；例外句 grep → 229, 247, 250, 251, 341, 342, 392；FR-008 `:250`「……以及 `format` 携带 `content_identity`）；`resolve` 结构化输入仅提供内容标识而无空间+时间组件是具名例外，归 `invalid-locator`（退出 1），不归畸形结构化输入」；FR-009 `:251` exit-2 括注；SC-003 `:392` 括注；A-09 `:342` 括注位置；CHK026 `checklists/requirements-quality-2026-12-22.md:64` 原问题即此分区。
- **recommendation**: 在 FR-005/FR-009/SC-003/Edge `:229`/A-08/A-09 的例外句统一加动作限定（「`resolve` 结构化输入仅含内容标识…」）或明文「仅 `resolve` 享此例外；任何 `format` 携带 `content_identity` 的输入均属畸形结构化输入（退出 2）」，并明确 `check` 的结构化内容标识输入归类；同步 plan 契约/夹具表述（cross-domain 建议）。

### a1-R2-F003 — 大写/混合大小写十六进制归类已定义但 SC-002/SC-004 与 FR-021 夹具清单未覆盖
- **id**: a1-R2-F003
- **severity**: LOW
- **category**: traceability（a1-F004 修复后的 SC/守卫夹具覆盖残留）
- **propagation_surface**: `SC-002/SC-004 acceptance → tests/fixtures`（大写/混合大小写 hex 的 `parse`/`resolve` 行为无显式 SC 证据行/夹具条目）
- **artifact**: `requirements.md:248`(FR-006)、`:252`(FR-010)、`:214`(Edge Cases)、`:391`(SC-002)、`:393`(SC-004)、`:264`(FR-021)、`:348`(A-15)；`repair-r1.md:26,28`
- **statement**: repair-r1 已把大写/混合大小写十六进制固定为不属提交 ID 类：`parse` 披露 `mutable-ref` 候选、`resolve`/`check` 仅按 ref/tag/branch 名解析（无同名 ref → `revision-unresolvable`，不按完整/缩写提交解释）、`format` 拒绝为 `invalid-locator`（FR-006 `:248`、FR-010 `:252`、Edge `:214`、A-06 `:339`）。但 SC-002 `:391` 与 SC-004 `:393` 的「可接受时间输入变体」枚举仅列完整/缩写提交、tag、branch、`HEAD`，未列大写/混合大小写 hex（SC-002 只在上限拒绝语中提到大写十六进制）；FR-021 `:264` 守卫夹具枚举只点名「`format` 拒绝缩写/可变 ref/大写十六进制/非法锚点」，未要求 `parse`/`resolve`/`check` 的 `mutable-ref` 候选披露与 `revision-unresolvable` 红夹具（a1-F004 建议曾要求补红 fixture 与 SC 证据行）；A-15 `:348` 覆盖类目亦未提。行为已由 FR 规范，故为追溯/覆盖残留而非语义未定。
- **evidence**: FR-006 `:248`「(c) `mutable-ref` = 其余可接受时间输入（……以及大写或混合大小写十六进制等不属提交 ID 类的可接受 token）」及「`parse` 按 `mutable-ref` 候选披露，`resolve`/`check` 仅按 ref/tag/branch 名解析」；FR-010 `:252` 同向；Edge `:214` 同向；SC-002 `:391` 变体枚举无大写 hex、仅「`format` 拒绝…大写十六进制」；SC-004 `:393` 变体枚举无大写 hex；FR-021 `:264`「`format` 拒绝缩写/可变 ref/大写十六进制/非法锚点」；repair-r1.md:26,28 修改清单未列 SC-004/FR-021。
- **recommendation**: 在 SC-002/SC-004 的变体/类别句补入大写或混合大小写十六进制按 `mutable-ref` 候选、仅按 ref 解析、无同名 ref 判 `revision-unresolvable`，并在 FR-021 夹具清单补对应红/绿夹具条目；若认为已由「全部封闭结果类别与红绿夹具」蕴含，应在 SC-004/FR-021 注明该覆盖边界。

### a1-R2-F004 — EP-002 Evidence 单元截断、括号未闭合
- **id**: a1-R2-F004
- **severity**: LOW
- **category**: ambiguity（事实/证据文本截断与格式不闭合）
- **propagation_surface**: `plan.md`（Execution Premises 复读 EP-002 证据）— 文本级，无行为继承
- **artifact**: `requirements.md:376`(EP-002 行)；对照 `:362`(RS-005 行)
- **statement**: Execution Premises 表 EP-002 行 `:376` 的 Evidence 单元为「§ 现状锚点（仓内既有脚本与声明层引擎在 CPython 运行；`pyproject.toml` requires-python」，在 `requires-python` 处截断：缺取值、反引号内代码片段不完整、左括号 `（` 未闭合；同行仍解析为 5 列（ID/Premise/Evidence/Status/Decision），不破坏表格行数或 Status 列（verified），但证据指针不可读、与 RS-005 `:362` 的完整证据「`pyproject.toml` 既有 `requires-python = ">=3.8"`（2026-12-22 实测）」不一致。
- **evidence**: `sed -n '376p' requirements.md` 原文；`:362` RS-005 同行；EP 表 6 行均 5 列（程序核对）。
- **recommendation**: 将 EP-002 Evidence 单元补全为「§ 现状锚点（仓内既有脚本与声明层引擎在 CPython 运行；`pyproject.toml` `requires-python = ">=3.8"`（2026-12-22 实测））」，补齐闭合括号与版本取值。

## 证据边界（Evidence boundary）

- 本包只读读域 7 个文件 + 3 个口径校准文件（另读 `.specify/shared/guidelines/fast-fail.md` 作为执行纪律过程文本，不作制品判定）；**未读取** `plan.md` / `tasks.md` / `contracts/` / `data-model.md` / `quickstart.md` / `research.md` / `feature-ref.md` / `test-evidence/*` 内容，也未读取其他 analyze 包 findings 内容（仅目录列表中见文件名，未打开）；凡涉及 plan 行数、EAS 74 成员、契约 62 条款、tasks 90 任务、证据文件内容/存在性的引用均为 **cross-domain** 指针，只作非判定引用。
- 确定性校验器与 `account-clause-coverage.py` 作为 skill 规定的只读 gate 工具运行；其全语料扫描读数不用于读取域外制品内容作判定。
- 未执行 CRITICAL/HIGH 独立验证器派发：本包为分析包，非验证器层；本轮新增 findings 无 CRITICAL/HIGH（最高 MEDIUM），验证读数由编排者按需另行派发。
- 未独立验证：constitution 本体（D pass 仅基于域内指针文本）、`test-evidence/` 各证据文件内容与存在性、`features.md` 其他 Feature 行、详情文件总数（clarify 记录 119）、`<sha>` 具体快照名（域内未绑定，保留为 a1-F010 residue）。
