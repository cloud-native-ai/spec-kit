# Analyze Report — 120-pinning-methodology · Round 1 · 2026-12-03T03:20Z
> Driver-side transcription from the analyze stage's live log (lines 838–962), provenance: log-120-pinning-methodology-analyze.log; the stage wrote no artifact (strict read-only), so this file is the driver's evidence record.

**判定：不可放行到 implement —— 1 CRITICAL + 4 HIGH open（全部经独立校验波确认）；建议驱动方启动修复回环。** MEDIUM 24 / LOW 6。严格只读：制品零修改；40/40 CHK 已处置（24 raised / 16 covered-by / 0 未处置）。
运行 `r20261202T111000Z-120a` · same-author 门 **FIRES**（同一谱系无中断链）→ 检测委派 3 个 fresh-context 只读检测者（互斥域 a/b/c，fast-fail 注入，显式异常行）＋ 7 进程外部只读校验波。**并发三元组：requested=7 / effective=7 / effective_reason=no shortfall**（最宽波 7 区间全重叠 `[03:15:48, 03:16:49)Z`，区间证据 `validators/logs/*.attempt|.end`；检测波 3/3 并发）。

## CRITICAL / HIGH（validated；severity 由 propagation_surface 派生）

| ID | propagation_surface | Sev | 位置 | 事实 | 处置建议 |
|---|---|---|---|---|---|
| C-01 | contracts/owner-page.contract.md C-07 → 待建 owner 页 § observability ＋ `test_observability_composition` | **CRITICAL**（宪法 XIV） | requirements.md:158,43 · contracts/owner-page.contract.md:17 · data-model.md:106,134 · shared/definitions/prompt-adherence-definitions.md:107–112,123 · tasks.md:206 | 五处把「缺席」平铺为 `Unobserved`；109 owner 的四分法只在默认/窗口零匹配给 `Unobserved`，源不可读/全不可解释/显式运行零匹配均给 `not_evaluated`；T010 会把错误规则写进 owner 页。属对 109 拥有事实的复述且自足、与 owner 矛盾，不满足摘要指针例外（校验者 confirm CRITICAL）。 | owner 页只留路径指针；FR-008/A-05/C-07/E-8/I-10 改为「缺席按 109 读取状态推导，绝不读成成功」。 |
| I-02 | SC-006 / DoD-4 / GATE-6 · `test_container_audit_empty_delta` | **HIGH** | requirements.md:169,43,202,115,168 · data-model.md:138 · contracts/distribution.contract.md:17 · contracts/guards.contract.md:15 · feature-ref.md:77 | 「零新增机制」成员集逐处 5/6/7/10 个不等且无权威全集；五份冻结清单观察域不含采集点/评分面/调度器/运行时——SC-006 自列的「无新增采集点」不可判定（closed-set void，承载 SC/DoD/门 → HIGH）。 | 收敛单一成员集并让五清单一一对应，或收窄断言域到可机械判定成员并在 SC 显式声明。 |
| I-03 | 待建 owner 页 § emphasis · E-1/E-2/E-5 守卫 | **HIGH** | requirements.md:175,176,155 · data-model.md:17,28,65,117 | 同一实体两读法：E-1 `emphasis_role` 含 `owner-statement`，E-5/Relationships 以 `PinPlacement(owner-statement)` 构成 EmphasisInstance；E-2 却写 “not a pin”；Key Entities 给 Pin「owner 语句」角色而 FR-005 让 owner 语句高于一切钉。 | 区分「Placement（含 owner-statement）」与「Pin（其余 placements）」，同步 Key Entities 与 E-1/E-5。 |
| I-05 | SC-004（final）· GATE-4 / DoD-6 · `test_mirror_pairs_identical` | **HIGH** | requirements.md:200,108 · plan.md:166–175 · contracts/distribution.contract.md:15 · quickstart.md S-2 | SC-004「本特性改动的每个文件」在框架源与 `.specify` 镜像间逐字节一致——对生成的 live instructions、每工具副本、tests/、test-evidence/ 按设计为假；排除类只在 plan § Mirror Obligations，SC 未收窄（承载 final SC → HIGH；校验者纠正耦合点为 GATE-4/DoD-6）。 | 需求层按产物类声明：镜像对逐字节、生成物结构不变量、无镜像面登记。 |
| I-06 | SC-005（supporting）· verification-input · boundaries C-25 追溯行 | **HIGH** | requirements.md:201,212 · contracts/guards.contract.md:17 · contracts/boundaries.contract.md:24,32 · feature-ref.md:76 · tasks.md:274,282 | SC-005 绝对口径「109 既有契约测试保持绿」vs C-43/C-25 守卫义务「zero NEW failures…never an absolute all-green pre-write」；C-25 追溯行与自身守卫义务同文件自相冲突；本仓教训记载预存失败不可比（判据层互斥成立；测量层未证）。 | SC-005 与 C-25 追溯行统一为「相对实现入口失败名基线零新增（`--names-out` + `comm -13`）」。 |

**校验波**：sent 7 · confirm 5 · downgrade 2 · reject 0（降级率 2/7：I-01、I-04 → MEDIUM）。边界字段（verbatim 摘录；全文 `validators/logs/validate-<id>.jsonl`）——C-01 supported「五处逐字断言平铺规则…不满足摘要指针例外」/not「守卫尚不存在；:81 不支撑核心」；I-02 supported「SC-006 自列采集点一项已足以判 void」/not「SC-006 未列评分面/调度器；5/6/7/10 无权威来源即缺陷本体」；I-03 supported「E-1/E-5/Relationships 建模为 PinPlacement 而 E-2 写 not a pin」/not「无字面句断言 owner 语句是钉；owner 页未落地」；I-05 supported「live 非镜像对、tests 无镜像义务」/not「耦合点是 GATE-4/DoD-6；排除类未列 test-evidence」；I-06 supported「C-43 明写 never an absolute all-green」/not「未证 109 选定集含预存失败」。

## MEDIUM（24）

| ID | 位置 | 事实 → 建议 |
|---|---|---|
| I-01 *(validated: downgraded)* | requirements.md:154–155 · layer-model.contract.md:14 · data-model.md:52–59 · research.md:29 | FR-005 引用 FR-004 未声明的「形态次序」（悬空引用；规范形态枚举序与 C-15 一致、无操作性反转）→ 需求层补次序声明或指向声明处。 |
| I-04 *(validated: downgraded)* | requirements.md:167 · plan.md:35,83,17,162 · guards.contract.md:15 · tasks.md:173,175 | FR-017 无限定「不得新增目录」vs PA5/T001/T003 新建 `notes/`、`test-evidence/container-baseline/`；plan XVII 行「No new directory」字面为伪（plan 已收敛顶层/运行时口径，先例存在）→ 加限定词＋更正 XVII 证据。 |
| G-01 | .specify/features.md:125 · features/120-pinning-methodology.md:7–8,20–22 · feature-integration.md:13–25 | tasks/checklist（2026-12-03）未入索引 Last Updated 与详情阶段行；状态 `Planned` 合法不豁免记录义务 → 下一写阶段补两条记录并更新日期。 |
| I-07 | plan.md:11 · research.md:99 · data-model.md:140,156 · owner-page.contract.md:19 · boundaries.contract.md:16 | 消歧近邻 4↔5 漂移（C-09/C-28/T010 五项；plan Summary/R-11/I-16/V-11 四项）→ 同批改五或改指针。 |
| I-08 | requirements.md:164,223 · distribution.contract.md:11 · tasks.md:255 | FR-014 两指针 vs C-29/T020 三指针；STR-003 Consumed-by 未列 FR-014 → 需求补 STR-003 或契约收敛。 |
| I-09 | feature-ref.md:48,57,64 · layer-model.contract.md:16 · owner-page.contract.md:4,36 | 映射是断言非证据：FR-003→C-17 而 C-17 引用组 (C-12, FR-020)；C-10 引用 (FR-012, FR-019) 但两处映射未列 → 回写或移除。 |
| I-10 | data-model.md:92–98 · guidance-patterns.contract.md:14,32 | 「verified」范例用截断标题（`## Re-Anchoring`、`## The ladder`、`## Fix ladder` 精确匹配不解析）；Pattern A 两元素相对简写逃逸 resolver → 补全标题/仓库相对路径＋resolver 逆腿。 |
| I-11 | quickstart.md:78–83 · boundaries.contract.md:12 · tasks.md:278 | S-7 `sed '/Pinning/d'` 删除零行（109 文件无拉丁 `Pinning`）→ 改 `sed '/pinning-definitions\.md/d'` 或按唯一新增行表述，行内容形态写进 C-24。 |
| I-12 | tasks.md:53,135–136,264 · guards.contract.md:12 | C-37/C-38「全量运行」vs T029 `-k "not containment and not second_evaluation"`；C-38 containment 腿晚于其绿点 → 改「除 US5 两腿外」或对齐绿点。 |
| I-13 | owner-page.contract.md:16,32 · requirements.md:157 · data-model.md:78,83 | AP-04 的 repair 未指向模式集（违 C-06/FR-007）；C-06「exactly five」收窄「至少含」无裁定 → 补 Pattern 引用＋记录收窄理由。 |
| I-14 | tasks.md:30–31 · test-evidence/tasks-validator.txt | GATE-2 指 `pre-analyze-tasks.txt`（不存在，实为 `tasks-pre-analyze.txt`）；GATE-1 的 WARN 裁定不在其声明文件 → 更正路径或改门禁文字。 |
| I-15 | .specify/glossary.md:212 · requirements.md:161,171 | 词条指向未存在的 owner 页——glossary 唯一不可解析路径；FR-011（现在登记）vs FR-021（落盘即解析）未标例外 → 声明 proposed forward-pointer 例外或延后。 |
| A-01 | requirements.md:154,164,204 · layer-model.contract.md:13 · data-model.md:52–61 · distribution.contract.md:11 | 四形态丢弃「摘要指针」名；常驻节（摘要段+指针）无形态可归，SC-008「常驻摘要指针」无着落 → 恢复 summary-pointer 或声明 pointer+contract-line 组合。 |
| A-02 | requirements.md:141,156 | 「不静默遵从」可读成「可带披露地遵从」vs FR-006 绝对反模式 → 明写「用户坚持也不得复制：呈报→合规替代或停下」。 |
| U-01 | owner-page.contract.md:18–19 · requirements.md:224 · guards.contract.md:13 · guidance-patterns.contract.md:13 | 计数键匹配口径未声明（精确/归一化）；ASCII `## Pinning (钉住)` 在扫描域、AP 编号须在 Pattern E——归一化误红/精确漏计 → 写明匹配方式与豁免。 |
| U-02 | requirements.md:139,162 · guidance-patterns.contract.md:11 · data-model.md:84 | 「位置免疫」无逐条判定程序；data-model 转述「~100%」→ 以规则类别作可判定判据并只留指针。 |
| U-03 | requirements.md:152 · owner-page.contract.md:14 | 「规范性」判据与无 owner 时的指定动作/落点/记录义务未定义 → owner 页给出可判定判据。 |
| U-04 | requirements.md:154 · data-model.md:17–24,36–50 | 可执行钉载体在 tests/，而 E-1 要求 layer_token ∈ E-3（无 tests 层）→ 补层归属或改有效性腿。 |
| U-05 | requirements.md:204,198 | SC-008「即模式 B 的一个实例」构成要件与审计字段未断言；「被 SC-002 扫描覆盖」只对源面成立 → 改写为可判定命题。 |
| U-06 | requirements.md:187 · tasks.md:41 | ≥3.8 联合验收无验证方式（环境仅 3.11）→ 声明不可证 premise 或给出验证法。 |
| U-07 | boundaries.contract.md:13,25–32 · requirements.md:159,201 | pinning→109 方向无计量单位与守卫腿；`test_no_second_evaluation_surface` 断言形态未声明 → 补断言单位。 |
| E-01 | tasks.md:82–91,119,291 · feature-ref.md:74 | T034 未入任何 FR/SC 行且未登记 process-support（正文自称 SC-004/005/007）；SC-003 行缺 T029 → 补登。 |
| E-02 | requirements.md:201,161 · owner-page.contract.md:19 | SC-005 五项是边界集非消歧名册；FR-011 消歧义务无 SC/守卫承接 → 引用 owner 名册或拆两条。 |
| E-03 | requirements.md:166–167,200 | 每工具副本逐字节与 framework-map 三行无 SC 承接；A-08 开放授权 vs SC-004 固定面表 → 补 SC 或收窄 A-08。 |

## LOW（6）

| ID | 位置 | 事实 |
|---|---|---|
| D-01 | research.md:6（M-01…M-08 vs M-09）· plan.md:25,94（five contracts vs 6）· plan.md:39（PA9 vs FR-019 点名 docs） | 陈旧计数/措辞副本（stale-copy 判定为漂移，非合法重复）。 |
| I-16 | owner-page.contract.md:14（C-04 指 C-13，实际 C-15）· guidance-patterns.contract.md:32（S-4 vs S-5）· requirements.md:159（FR-009 括注歧义） | 交叉引用/语序错误。 |
| I-17 | data-model.md:5,42–48 | 自述「restates none of their rules」而 E-3 逐层复述 L0–L3 披露时刻。 |
| A-03 | glossary.md:212 · requirements.md:152,175–176 | Pinning 三义（方法论/放置行为/放置实例）未分名。 |
| E-04 | plan.md:184,192 | EP-002 引 F-01（不覆盖四接线面）、EP-010 引 F-06（不涉 ≥3.8）。 |
| U-08 | tasks.md:189 | T006 枚举 29 个计划函数中的 27 个（缺 `test_owner_mirror_identity`、`test_precedence_no_voting_rule`）。 |

**Overflow（LOW 聚合）**：B-20 前提「逐名一致」过度声称；B-21 GATE-3 `comm` 细节未写；B-22 T028/T032 FR 映射；B-24 T033/T035 SC 覆盖——均为低信号措辞/证据面。

## 覆盖 / 联动 / 宪法
- **Coverage**：FR 21/21（100% 被条款引用）；44/44 条款各恰一次 `[green:]`；UNCOVERED delta 0 vs 冻结基线；单行 FR/SC = **0/0**（零发现采样已记录）；反向图缺 T034（E-01），process-support T004 已登记。
- **Feature linkage**：Feature 120 `Planned`（合法保持）；index L125 / 详情 / requirements 名称一致；阶段记录陈旧（G-01）；glossary `Pinning (钉住)` 恰一行（I-15 forward pointer）。
- **Constitution**：1 冲突 = XIV（C-01）；其余抽验：IV `Partial (justified)` 与 § VII template-only 原文一致；XVII 实质合规（先例存在）；XX/XXIV 证据成立；decision tensions 2 记录、六标签全 pass、0/0。
- **Stale-copy 判定**：dated 记录/镜像/测试字面量不计；4↔5 等副本判为漂移（findings 已按此收窄）。

## 确定性门读数
- `account-clause-coverage.py`：`status: ok`，exit 0；FR 21/21 · claimed 44 · uncovered-beyond-baseline 0；`clause-unparsable 111` 为 corpus 级既有 warning（本 spec 的 1 个 parse-doubt 文件不属本 spec）。
- `validate-tasks.py`：exit 0，**0 error / 3 pre-adjudicated green-cross-phase WARN**（与 tasks 阶段记录一致）。
- `validate-decision-tensions.py`：`status: ok`，0 error / 0 warning（channel HIGH-or-0 = 0）。
- `pre-analyze-check.py --stage tasks`：`decision=pass`，errors=0，advisories=101（planned-path + AP-NN 外部命名空间，预期）。

## 只读证明 / 异常 / 度量
- **只读**：阶段前后 `git status --porcelain` 之差仅 4 个 sanctioned 记账文件（E3 行 + determination/exec-quant/feedback 记录）；制品路径 diff **0 行**；既有脏 `.specify/trigger/index.json` 未提交未还原；无提交、无 push。`PLAN-EDIT: none`。
- **异常行：未发现异常。** 披露 1 条 in-passing correction：检测者 C 纠正简报前提「Feature 120 行 = 物理 L125 而非 L120」（correction 类，未改任何文件）；检测者 B 的 3 条异常行均落为 finding/overflow。
- **度量**：35 findings = C 1 · I 17 · U 8 · E 4 · A 3 · G 1 · D 1；validation 7 sent / 5 confirm / 2 downgrade / 0 reject；CHK 40/40 处置（raised 24 / covered 16 / deferred 0 / undispositioned 0）。

## Checklist Accountability（40/40；unchecked 40 = raised 24 + covered 16 + deferred 0 + undispositioned 0）

**raised-as-finding（24）**
CHK002 disposition: raised-as-finding I-03
CHK003 disposition: raised-as-finding U-03
CHK005 disposition: raised-as-finding A-01
CHK006 disposition: raised-as-finding I-01
CHK007 disposition: raised-as-finding U-04
CHK010 disposition: raised-as-finding A-02
CHK011 disposition: raised-as-finding I-13
CHK012 disposition: raised-as-finding U-02
CHK013 disposition: raised-as-finding I-10
CHK017 disposition: raised-as-finding C-01
CHK018 disposition: raised-as-finding C-01
CHK019 disposition: raised-as-finding I-06
CHK021 disposition: raised-as-finding U-07
CHK022 disposition: raised-as-finding I-07
CHK024 disposition: raised-as-finding I-15
CHK025 disposition: raised-as-finding U-01
CHK026 disposition: raised-as-finding E-03
CHK027 disposition: raised-as-finding I-08
CHK028 disposition: raised-as-finding I-05
CHK029 disposition: raised-as-finding I-04
CHK034 disposition: raised-as-finding I-02
CHK035 disposition: raised-as-finding I-02（例外形态半句 covered-by improve-skills SKILL.md § Hard Constraints 3）
CHK038 disposition: raised-as-finding U-05
CHK039 disposition: raised-as-finding U-06

**covered-by（16）**
CHK001 disposition: covered-by requirements.md § A-10 + contracts/owner-page.contract.md § C-01/C-08
CHK004 disposition: covered-by contracts/layer-model.contract.md § C-12/C-16 + requirements.md § SC-002
CHK008 disposition: covered-by requirements.md § FR-006 + A-02 + contracts/owner-page.contract.md § C-05
CHK009 disposition: covered-by contracts/owner-page.contract.md § C-08/C-10（证据数值表属 dated 记录）
CHK014 disposition: covered-by contracts/guidance-patterns.contract.md § C-21 + contracts/guards.contract.md § C-40
CHK015 disposition: covered-by contracts/guards.contract.md § C-40 + contracts/boundaries.contract.md § C-24
CHK016 disposition: covered-by contracts/guidance-patterns.contract.md § C-20（四要素）+ requirements.md § A-09
CHK020 disposition: covered-by requirements.md § FR-009 + contracts/boundaries.contract.md § C-24 + tasks.md § T005
CHK023 disposition: covered-by requirements.md § FR-004（executable-pin 显式命名该义）
CHK030 disposition: covered-by contracts/distribution.contract.md § C-34 + tasks.md § T008 + research.md § F-08
CHK031 disposition: covered-by requirements.md § FR-012（六关切散文列举）+ contracts/guidance-patterns.contract.md § C-18 + requirements.md § SC-003
CHK032 disposition: covered-by contracts/guards.contract.md § C-38/C-41 + tasks.md § T009/T013/T029/T032
CHK033 disposition: covered-by requirements.md § FR-018（复合比较单元）+ contracts/guards.contract.md § C-41（五清单为设计细节）
CHK036 disposition: covered-by requirements.md § A-10 → C-08；A-08 由 plan 固定面表收窄
CHK037 disposition: covered-by requirements.md § SC-002 + contracts/layer-model.contract.md § C-16/C-08；§ SC-007 + C-40
CHK040 disposition: covered-by requirements.md § Edge Cases + A-07（advisory 范围声明，无机械声称）

## 下一步（不自动应用任何修复）
- CRITICAL → implement 前必须修复（C-01，requirements/contracts 文本级回修后重跑本门）。
- HIGH → 同上（I-02/I-05/I-06 属 requirements 层；I-03 属 data-model/Key Entities 层）。
- 修复归属：`/speckit.requirements`（C-01、I-02、I-05、I-06、A-02、U-03…）、`/speckit.plan`（I-03、I-07、I-09、I-10、I-13…）、`/speckit.tasks`（I-14、E-01…）；回环范围由驱动方决定，本阶段只读。
- E3 行（not-run-docs-only）已记录于 `test-evidence/analyze-stage-status.jsonl`；wrap-up 记账（determination / exec-quant / feedback）与状态脊条目已落盘；反馈阈值提示 700/10（非阻断，不自动外发）。
