# analyze-r2-a2 findings — 132-pinning-audit

- line: `132-pinning-audit`
- run: `r20261218T024023Z-132a`
- package: `analyze-r2-a2`（executor_id `132-pinning-audit-analyze-r2-a2`）
- round: 2（repair-r1 `010780aed` 后全量重跑；独立检测，未参考 round 1 findings 文件）
- read domain: `.specify/specs/132-pinning-audit/plan.md` · `.specify/specs/132-pinning-audit/data-model.md` · `.specify/specs/132-pinning-audit/quickstart.md` · `.specify/specs/132-pinning-audit/feature-ref.md` · `.specify/specs/132-pinning-audit/research.md`
- write surface: `.specify/specs/132-pinning-audit/test-evidence/analyze/r2-a2-findings.md`
- severity counts: CRITICAL 0 · HIGH 0 · MEDIUM 2 · LOW 3
- anomaly: 未发现异常

## Findings

### r2-a2-F001 · MEDIUM · inconsistency
- id: r2-a2-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `feature-ref.md:84`, `plan.md:444`, `data-model.md:84`
- statement: 同一 SC-004 证据条目在两份映射表中把预算夹具描述为不同的面组（“三族预算” vs “skills / instruction / shared 预算”），与 E-4/E-7 把“三族”定义为 `skills` / `templates` / `shared` 的用词不一致。
- evidence: `feature-ref.md:84` — `| SC-004 | C-09 | \`tests/contract/test_pin_audit_engine.py\`（三族预算与 exception 类 fixture）输出 |`；`plan.md:444` — `| SC-004 | US2 场景 3 | \`tests/contract/test_pin_audit_engine.py\`（skills / instruction / shared 预算与 exception 类 fixture）输出 |`；`data-model.md:84`（E-7 `budget[].kind`）— `载体所属扫描族（\`skills\` / \`templates\` / \`shared\`）或 \`instruction\``，而 `data-model.md:52-54` 的“3 族”即 skills / templates / shared。
- propagation_surface: none

### r2-a2-F002 · MEDIUM · inconsistency
- id: r2-a2-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `research.md:6`, `plan.md:70`, `plan.md:76`, `data-model.md:97`, `quickstart.md:12`, `data-model.md:46`
- statement: research.md 把“规则语义的最终 owner”写成 Phase 1 契约（`contracts/`）与 120 owner 页二者，而 plan/data-model/quickstart 一致声明 120 owner 页是语义的唯一 owner / 唯一定义点。
- evidence: `research.md:6` — `规则语义的最终 owner 是 Phase 1 契约（\`contracts/\`）与 120 owner 页；本文件只记录研究结论与依据。`；对照 `plan.md:70` — `引擎行为事实 owner 是代码，语义含义 owner 是 120 owner 页，机器值域 owner 是四份事实`；`plan.md:76` — `120 owner 页拥有语义`；`data-model.md:97` — `\`shared/definitions/pinning-definitions.md\` 是 pin audit 语义的唯一定义点`；`quickstart.md:12` — `（owner 页唯一定义点）`；`data-model.md:46` — `语义含义归 120 owner 页（E-9）`。
- propagation_surface: none

### r2-a2-F003 · LOW · inconsistency
- id: r2-a2-F003
- severity: LOW
- category: inconsistency
- artifact: `data-model.md:25`, `data-model.md:77`, `data-model.md:145`
- statement: `priority` 字段的适用域在 E-1 表被限定为“同站点两条” inline pin 的裁决，而 E-6 与 V-10 的双内联冲突规则覆盖“同一站点 ≥2 条”且要求“全部 priority 非空且互不相同”。
- evidence: `data-model.md:25` — `| \`priority\` | no | 整数；仅用于同站点两条 \`kind=pin\` \`form=inline\` 的裁决 |`；`data-model.md:77` — `\`double-inline-conflict\`（同一站点 ≥2 条 \`kind=pin\` \`form=inline\` 且非全部 priority 非空且两两不同；每站点一条，锚在首个 inline）`；`data-model.md:145`（V-10）— `双内联冲突仅计 \`kind=pin\` 的 \`form=inline\`；全部 priority 非空且互不相同则不冲突；每站点一条 finding，锚首个 inline。`
- propagation_surface: none

### r2-a2-F004 · LOW · inconsistency
- id: r2-a2-F004
- severity: LOW
- category: inconsistency
- artifact: `plan.md:138`, `research.md:8`, `research.md:33`
- statement: plan.md 的规格目录结构注释把 research.md 描述为“Q/R 决策 + M-01…M-18 测量”，但 research.md 只含设计裁决 R1…R10 与现状测量 M-01…M-18，无任何 Q 编号项。
- evidence: `plan.md:138` — `├── research.md          # Phase 0 output (Q/R 决策 + M-01…M-18 测量)`；`research.md:8` — `## 1. 现状测量（M-01…M-18）`；`research.md:33` — `## 2. 设计裁决（R1…R10）`；对 research.md 的 `^Q[0-9]` 检索 0 命中。
- propagation_surface: none

### r2-a2-F005 · LOW · inconsistency
- id: r2-a2-F005
- severity: LOW
- category: inconsistency
- artifact: `plan.md:87`, `plan.md:25`
- statement: plan.md 的 Constitution Check 第 XXV 行把 fidelity ledger 的“封闭字段”列为 `source_span` / `kind` / `target_span` 三个，但 Summary 的 `dropped` 条目还另外使用了 `disposition` 与 `reason` 两个字段。
- evidence: `plan.md:87` — `| XXV | Commission Fidelity (委托保真) | ✅ Pass | ... 本 Summary 携带 owner 形态 fidelity ledger（封闭字段 \`source_span\` / \`kind\` / \`target_span\`，按原文序） |`；`plan.md:25` — ``- `source_span`: 派发 brief §1.1 获确认的建线选择句（...） · `kind`: `dropped` · `target_span`: `named-gap: G1/G2/G11 不在本线 132-pinning-audit 切片内` · `disposition`: `excluded-with-reason` · `reason`: 本线只承接 G3 pin-audit（brief §1.2 切片），其余候选缺口留待独立建线``。
- propagation_surface: none

## Severity Summary

- CRITICAL: 0
- HIGH: 0
- MEDIUM: 2（r2-a2-F001, r2-a2-F002）
- LOW: 3（r2-a2-F003, r2-a2-F004, r2-a2-F005）
- 未发现 CRITICAL/HIGH。
- 全部 5 条 finding 的 `propagation_surface` 均为 `none`（severity 受 MEDIUM 封顶约束）；本包仅做检测，未做验证波。

## 检测 passes 运行记录

判定依据仅限上述 5 个读域文件；`constitution.md`、`requirements.md`、`tasks.md`、`checklist`、`contracts/` 不在读域，未作为裁决依据（相关项标 `cross-domain`，不产出 finding）。本包按轮次说明执行全量重跑。

- **A duplication — 已运行**：比对 plan.md ↔ feature-ref.md 的镜像映射表（6 条触达对 + no-mirror 行）、FR/SC 映射计数（20 FR、10 SC、33 条款）、共享计数（8 STR、11 E、13 I、16 V、17 delivery roots、7 mirror rows、5 cross-feature rows）；事实一致，未达可行动重复门槛（stale-copy 决策测试：均为指针/摘要并用且当前无漂移，不报告）。
- **B ambiguity — 已运行**：全读域无 `TODO` / `TKTK` / `???` / `[FEATURE ...]` / 模板占位（检索 0 命中）；术语两轴（Declaration Form vs Pin Forms）显式区分；仅 F003 的适用域措辞记为 finding。
- **C underspecification — 已运行**：声明键集（11 键 / 必填 7）、JSON 顶层键（10）、`exit_scope` 三值与退出码四态（0/1/2/3）、预算三值、排序键、不可观测面（5）与排除项（≥3）在 data-model/plan/quickstart 均具名且一致；未发现缺口。
- **D constitution alignment — cross-domain（不裁决）**：constitution.md 在读域外；plan.md:59-92 的 Constitution Check 26 行（26/26 Pass）未与宪法原文独立比对，不作为本包判定依据。
- **E coverage gaps — 已运行**：feature-ref.md:56-75 的 FR→条款映射覆盖 C-01…C-33 全部 33 条（逐条落入对应契约区间，无越界/遗漏）且 FR-001…FR-020 齐全；SC-001…SC-010 全部 10 行有证据映射；plan.md § Expected Artifact Set 覆盖 feature-ref 的 17/17 delivery roots（及其镜像与 8 个 per-tool 副本）；未发现覆盖缺口。
- **F inconsistency — 已运行**：产出 F001–F005；另复核 plan.md:37 的 containment claim（基线参照物 = feature base `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元；允许差异集 = Expected Artifact Set 具名成员 ∪ 规格子树路径前缀 ∪ `.specify/features/120-pinning-methodology.md`，含镜像/per-tool 副本 fan-out）→ 要件齐备，不报告；读数引用核验见下节。
- **G feature relevance & linkage — 已运行（域内）**：132 → Feature 120（evolution spec）绑定及“120 状态保持 `Ready for Review`、不回退”在 plan.md:64、feature-ref.md:7/96、research.md 头部一致；registry 行（`.specify/features.md`）与详情文件本体在域外 → `cross-domain` 未裁决，不作 finding。
- **H checklist — 不适用**：读域不含 checklist 文件（`checklists/` 非本包读域）。
- **I decision tension — 已运行**：`validate-decision-tensions.py --spec .specify/specs/132-pinning-audit --json` → `status: ok`，6 个 label（dtr-anchor / dtr-section-missing / dtr-record-incomplete / dtr-tension-id / dtr-rejected-form / expected-sacrifice-unmapped）全部 pass（count 0）、errors 0、warnings 0、scanned 450 lines / 3 records（T-001…T-003）、`value_domain: HIGH-or-0` / `high: 0` → 不报告。

## 确定性读数与抽样复算

| 读数 | 结果 |
|------|------|
| `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit --json` | rc 0；`status: ok`；全部 6 label pass；errors 0 / warnings 0；450 lines / 3 records |
| `pre-analyze-check.py --stage plan --spec-dir .specify/specs/132-pinning-audit --repo .` | rc 0；`decision: pass`；errors 0；advisories 129（`missing-path` 与 `external-clause` 两类）；summary `fr=20 / sc=10 / tasks=48 / clauses=33 / files=13` |
| `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` | rc 0；`status: ok`；7 项检查 pass；`369 lines, 30 definition rows, 8 shared strings`；0 error / 0 warning（与 research M-01、quickstart S-2 一致） |
| `clause_extract.py`（4 份契约） | 9 + 11 + 6 + 7 = 33 条款，C-01…C-33 连续，form=`md-bold-closed`（与 plan.md:429、feature-ref.md:56-75 一致） |
| 抽样计数复算（读域声明 vs 仓内实测） | data-model：E 11 / I 13 / V 16；feature-ref：17 delivery / 7 mirror / 20 FR / 10 SC / 5 cross-feature；research：M 18 / R 10；plan：T 3 / EP 7 — 全部一致 |
| research M-04/M-10/M-12 抽样复算 | pinning 文档 154 / 44 / 38 / 73 行；守卫 1019 / 669 / 143 行与 30 / 11 / 2 个 `def test_`；`test_pinning_owner_page.py:40` `FACES = (`、`:233` `assert len(FACES) == 11`、`:330` `assert len(keys) == 16`；`test_declaration_facts.py:463-466` 精确集合断言 — 全部一致 |
| research M-06/M-07/M-16/M-18 抽样复算 | 45 份 facts `.yaml`；5 份 `prompt-adherence-*.yaml`；`contract.yaml` 110 行 / 13 个 hyphenated 顶层键 / `^([a-z_]+):` 10 命中且 `registered_facts` 为末命中；helper 行数 496 / 642 / 422 / 187 / 1586 — 全部一致 |
| research M-02/M-09/M-12 抽样复算 | 模板 plan.md 94 行 / implement.md 86 行，`## Skill Delegation` 在 54 / 44、`- **Outputs**:` 在 60 / 52，模板内 `pinning` 0 命中；`*.md` 载体 skills 442 / templates 49 / shared 92；`<!-- pin` 0 命中 — 全部一致 |
| 零 C/H 抽样（覆盖映射重读） | 单任务/单条款覆盖抽样：FR→条款映射 20/20 FR 命中，33/33 条款均有归属；SC→证据 10/10 命中；未发现孤立条款、未映射 FR/SC 或计数漂移 |
