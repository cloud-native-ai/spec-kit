# analyze R2 增量复检 findings — 131-pre-action-structure-review（package `analyze-r2-a1`）

- Package: `analyze-r2-a1` · line `131-pre-action-structure-review` · run `r20261218T024027Z-131a` · round 2（增量复检 / incremental re-check）
- Concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- Caliber owners: `.specify/skills/internal/analyze-artifacts/SKILL.md` § Rounds（Incremental re-check protocol / residue rules）+ `references/detection-and-severity.md` + `references/validation-and-report.md`
- 判死读数：不适用（本包为分析包，非验证器）
- Round shape: 增量复检（touched loci + one-hop 同域邻居）＋未触碰域具名复用；新发现 0 条；R1 开放 M/L 按 residue 规则逐条枚举。

## 第 2 轮增量复检范围（round record fields）

### touched-loci（R1 修复点，commit `d35ab18fd`；父 `1ff1964cb`）
- `.specify/specs/131-pre-action-structure-review/requirements.md` **L317**（RS-010）、**L331**（EP-005）、**L351**（SC-010）、**L364**（SC-010 Source）——修复 `a1-F002`（失败名基线的参照物 / 采集 / 冻结 / 比较定义）。
- 可复算：`git show --numstat --format='' d35ab18fd -- .specify/specs/131-pre-action-structure-review/requirements.md` → `4\t4`（4 行替换、0 行增删）；`wc -l` = **424**（行数不变）；`git diff --name-only 1ff1964cb..HEAD` 仅 `requirements.md` + `test-evidence/repair-r1.md` + `test-evidence/repair-r1-gates.txt`。

### one-hop neighbors（同域，在 a1 读域内 grep 定位后复检）
- 引用 SC-010 的段落：L184–L185（US6 AS6/AS7）、L255–L256（FR-024 / FR-025 可复算判据）、L309–L310（RS-002 / RS-003 Joint acceptance）、L319（不占 RS 行脚注）、L380（A-11）、L351 / L364。
- 引用「基线 / failed test names / 失败名」的段落：L206（集成 owner 字节基线，字节核验语境）、L256 / L422（FR-021 字节一致基线 = implement 入口提交）、L385（A-16 feature base `3ee961a17`）、L58（缺口实测基线提交）。均为不同参照物（字节基线 / feature base），与 SC-010 的「冻结失败名基线」限定词互不替代，无冲突。
- 清单条目：`checklists/requirements.md` L17–L18、L32；`checklists/requirements-quality-2026-12-18.md` CHK001 / CHK002 / CHK011 / CHK027 / CHK029 / CHK036–CHK040 中引用 SC-010 的条目逐条复读（CHK039 为问句，其问的参照物/采集/比较单元/允许差异集现由 L351 回答；CHK040 为门集问句，未被本次修复改答；无 `[Gap]` 标记：`grep '\[Gap\]' checklists/*.md` rc=1 / 0 命中）。
- 邻接条目：SC-009（L350）、SC-009 Source（L363）、Measurement Sources 全表 L355–L364（除 L364 外无其它失败名引用）、Success Criteria L342–L351 邻接条目。
- 复读结论：无冲突、无新发现（见下）。

### reused domains（未触碰域，复用并具名 + 内容哈希；本轮**不复检**）
- **a2 域**（5 文件）：`plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`research.md`
  - digest_sha256（orchestrator 记录 `.specify/.tmp/sdd-loop/tmp/131-pre-action-structure-review/analyze-r2-reused-domains.json`，原样引用）：`b0291a6c8893efcd1ca07f8658c30e0589148ac0bc1f214fe5b67d4ba30429ce`
  - 逐文件 sha256（本轮只读实测）：plan.md `16571296d4f9a722d16b1bccb05a2617aac5b189c9575afe5bc86ee6f7971ba7`；data-model.md `77bfc84a3aa62b2e17b17c97bb22cb94b45e384b0b612b614d727a5040d6e2a9`；quickstart.md `f756abcc99a9f18ee4ecc3c329426558cf7b3534eb4d8a8b6d5e5d50da759c98`；feature-ref.md `53737f08eb03fd979dad9771a185a24f197836b254c88645f2590a0fbc9f1f26`；research.md `ae1cf9191e1d0ec4f1b2267c55c42f53235cfce41deb641b033aadf68f42075b`
- **a3 域**（6 文件）：`contracts/engine-and-cli.contract.md`、`contracts/owner-and-declarations.contract.md`、`contracts/reading-and-degree.contract.md`、`contracts/scenarios-and-guards.contract.md`、`tasks.md`、`.specify/constitution.md`
  - digest_sha256（同上记录，原样引用）：`4de6101d1bc54623139c9840a8193ff2814220b3452a79c9f0a3aec5005dcc53`
  - 逐文件 sha256（本轮只读实测）：engine-and-cli `056c324db7434bb3b29314ca13f56414c08dcd99f52f5c0711d489c4719ceaae`；owner-and-declarations `a55f1ae8959e76fec02b03428f03710b8cf659140e9564f4555287f00d5fa4fc`；reading-and-degree `51a52133fa0fa8b88ca3f6903ff2633a2a5b8d6dd162ada38a3fcfa104792c54`；scenarios-and-guards `3ed388b23b3d46be39d1dd6b29357e22e31b581f1d6694a20c8241d5b36ce01c`；tasks.md `f4a53cc91b0a7d5f1fe682b4a606c0e9b904e5afcb699b99eb7f8e3e276cdd51`；constitution.md `9e54f7753441e69dc2b8f239b1f1c5809f9ed88174aaa20edaa1765978b821d0`
- 未触碰证据：`git diff --name-only 1ff1964cb..HEAD` 不含上述任一文件（只有 requirements.md + 两件 repair 证据）；`git log --oneline -1 -- <域>` 止于 `e50bc3ff8`（tasks）/ `e72ff3f9b`（plan 设计 bundle）/ `46434d912`（constitution），均早于 repair `d35ab18fd`。
- 两域 R1 findings（a2 4M/6L = 10 条；a3 8M/3L = 11 条）原样结转，仅列 residue 行（见下）。
- 注：orchestrator 记录的 digest_sha256 原样引用；本轮以常见拼接公式未能复算命中该 digest，故同时给出逐文件实测 sha256 作为可复算内容哈希。

## 新发现（new findings in re-check scope）

**0 条 —— CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 0。**

可复算证据（逐项复检读数）：
1. touched-loci 证据补全完备性：L351 现含 — (a) 基线参照物：`baseline` 槽位全量捕获，于未编辑 implement 入口树、首个任务前，命令 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`；(b) 冻结形态：`<spec-dir>/baseline-failed.txt`（sorted failed-test-id name list）；(c) 比较单元：failed-test-id name set；(d) 允许差异集：empty；(e) 判定：name-level `comm -13 <spec-dir>/baseline-failed.txt <closure-slot --names-out capture>` 为空。closed-set-claims 要件（参照物 / 比较单元 / 允许差异集 / 补集断言 / 未定义聚合词）齐备。
2. owner 指针可解析（只读锚点核对，非跨域检测）：`skills/external/sdd-loop-driver/references/efficiency-model.md` L83 `## 2. 两槽位测试预算（Test Budget）`、L91 baseline 槽位行、L92 closure 槽位行（`comm -13` 名称级比较）、L96 证据路径拼写唯一 owner；`.specify/skills/internal/implement-feature/SKILL.md` L201 `**Test runs — the runner is the only entry**`、L207–L209 baseline `--names-out <spec-dir>/baseline-failed.txt` + `comm -13 baseline current`；`.specify/shared/guidelines/test-execution-efficiency.md` L76 `## 测量的四个锚点`、L83 名称级对照、L102 `## 测量的取舍：一次执行，一份证据`、L108 「基线…取得后 MUST NOT 被重新取一次」（no-recapture）；`scripts/bash/run-tests.sh` L91 支持 `--names-out`（L29 描述 sorted, de-duplicated FAILED test-id list）、L93 支持 `--full`、L65 认 `SPECKIT_PYTHON`；`/usr/bin/python3` 符号链接在位。
3. 邻域一致性：L364 SC-010 Source 与 L351 同一读法（closure 槽位捕获 + `--names-out` 名单相对 `<spec-dir>/baseline-failed.txt` 的名称级 `comm -13` 差集为空）；L331 EP-005 Premise/Evidence 指向 SC-010 定义与 owner 指针（Status `unverified`，待 implement 起点实测冻结）；L317 RS-010 「相对冻结失败名基线（`<spec-dir>/baseline-failed.txt`，定义见 SC-010）零新增失败名」；L184–L185、L255–L256、L309–L310、L319、L380 引用 SC-010 处均无冲突读法；字节一致基线（L422 `implement 入口提交` / `git rev-parse HEAD`）与冻结失败名基线由限定词区分，未互相覆盖。
4. 确定性门 backstop（只读复跑，2026-12-18）：`python3 .specify/scripts/python/validate-requirements.py <requirements.md>` → `status: ok`，七项 check 全 pass，0 error / 0 warning，rc=0；`validate-checklist.py <requirements-quality-2026-12-18.md> --requirements <requirements.md> --json` → `status: ok`，0 error / 0 warning，40 items / 40 traceable；`pre-analyze-check.py --spec-dir <spec> --stage requirements --repo .` → `decision=pass errors=0 advisories=317 waived=0`，rc=0。
5. 编辑面核验：repair 仅触碰 requirements.md 4 行（L317/L331/L351/L364），L10 `**Input**` 未触碰；25 FR / 10 SC（7 final / 3 supporting）/ 4 shared strings / 35 definition rows 计数不变；R1 验证器结论未被推翻。

## Carried finding dispositions（前轮 findings 逐条处置）

| id | R1 severity | disposition | 核验证据 / 理由 |
|---|---|---|---|
| a1-F001 | HIGH | **rejected**（severity_after=none） | R1 验证器 verdict=`reject`（`.../wp/131-pre-action-structure-review-analyze-a1-a1-f001.verdict.json`：`result: reject`、`severity_after: none`）。降级类字面量经指针定义：`requirements.md` L276 声明 `not_evaluated` 按指针读自 `shared/declarations/facts/effective-concurrency.yaml` 的 `not_evaluated_literal`，该文件 L22 实测 `not_evaluated_literal: not_evaluated`；FR-008/FR-017/FR-018/FR-020 已闭合该读法，非「两读互斥」。不重报。 |
| a1-F002 | HIGH | **fixed** | 重读证据：L351 现定义冻结失败名基线（参照物 / 命令 / 落盘文件 / 比较单元 / 空允许差异集 / `comm -13` 判定 / owner 指针），L364 Source、L331 EP-005、L317 RS-010 对齐；closed-set-claims 要件齐备；owner 锚点全部可解析（见上「新发现」§证据 1–2）；`validate-requirements.py` 0 error / 0 warning。R1 缺口（基线参照物与采集/冻结未定义）不再复现 → 闭合，无新 finding 重报。 |

## Residue rows（R1 开放 MEDIUM / LOW，逐条枚举；39 条 = a1 18 + a2 10 + a3 11）

- 说明：本轮为增量复检（非全量重读 M/L 检测域）；按技能 § Rounds，C/H-only 轮次 MUST 逐条枚举每个开放 MEDIUM/LOW R1 finding。status=`open`；disposition 均为 `deferred`（analyze 门仅 CRITICAL/HIGH 阻挡，非阻塞；转 implement 关注）。a1 邻域触及（SC-010）的两条已复读并注明仍成立。

| id | severity | status | disposition | reason |
|---|---|---|---|---|
| a1-F003 | MEDIUM | open | deferred | 非阻塞 M/L；本轮增量域未及其邻域（FR-018 降级 factual 码），未复检；转 implement 关注 |
| a1-F004 | MEDIUM | open | deferred | 非阻塞 M/L；未及其邻域（FR-007 回基线），未复检；转 implement 关注 |
| a1-F005 | MEDIUM | open | deferred | 非阻塞 M/L；未及其邻域（FR-012…FR-015 拒绝理由 token），未复检；转 implement 关注 |
| a1-F006 | MEDIUM | open | deferred | 非阻塞 M/L；未及其邻域（FR-003 事实顶层 schema），未复检；转 implement 关注 |
| a1-F007 | MEDIUM | open | deferred | 非阻塞 M/L；未及其邻域（L205 vs FR-017 条件字段），未复检；转 implement 关注 |
| a1-F008 | MEDIUM | open | deferred | 非阻塞 M/L；未及其邻域（FR-004 MIEB），未复检；转 implement 关注 |
| a1-F009 | MEDIUM | open | deferred | 非阻塞 M/L；未及其邻域（FR-013 理由行形态），未复检；转 implement 关注 |
| a1-F010 | MEDIUM | open | deferred | 非阻塞 M/L；未及其邻域（FR-019 输入错误面），未复检；转 implement 关注 |
| a1-F011 | MEDIUM | open | deferred | 邻域触及（SC-010）复读：L351 仅失败名基线段改写，FR-025 两谓词判据未变，finding 仍成立；非阻塞 M/L；转 implement 关注 |
| a1-F012 | MEDIUM | open | deferred | 邻域触及（SC-010）复读：SC-010 的 `**Input**` verbatim 句未变，canonical 简报持久性缺口仍在，finding 仍成立；非阻塞 M/L；转 implement 关注 |
| a1-F013 | LOW | open | deferred | 非阻塞 L；未及其邻域（清单三条陈旧前提），未复检；转 implement 关注 |
| a1-F014 | LOW | open | deferred | 非阻塞 L；未及其邻域（CL-NN 锚），未复检；转 implement 关注 |
| a1-F015 | LOW | open | deferred | 非阻塞 L；未及其邻域（RS 表脚注 FR-022），未复检；转 implement 关注 |
| a1-F016 | LOW | open | deferred | 非阻塞 L；未及其邻域（feature detail 六码计数），未复检；转 implement 关注 |
| a1-F017 | LOW | open | deferred | 非阻塞 L；未及其邻域（legacy checklist Readers），未复检；转 implement 关注 |
| a1-F018 | LOW | open | deferred | 非阻塞 L；未及其邻域（注册状态 vs requirements 头字段），未复检；转 implement 关注 |
| a1-F019 | LOW | open | deferred | 非阻塞 L；未及其邻域（clarify 值域三处重复），未复检；转 implement 关注 |
| a1-F020 | LOW | open | deferred | 非阻塞 L；未及其邻域（STR 引用约定），未复检；转 implement 关注 |
| a2-F001 | MEDIUM | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a2-F002 | MEDIUM | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a2-F003 | MEDIUM | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a2-F004 | MEDIUM | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a2-F005 | LOW | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |
| a2-F006 | LOW | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |
| a2-F007 | LOW | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |
| a2-F008 | LOW | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |
| a2-F009 | LOW | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |
| a2-F010 | LOW | open | deferred | a2 域复用未复检（digest b0291a6c…，5 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |
| a3-F001 | MEDIUM | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a3-F002 | MEDIUM | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a3-F003 | MEDIUM | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a3-F004 | MEDIUM | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a3-F005 | MEDIUM | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a3-F006 | MEDIUM | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a3-F007 | MEDIUM | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 M/L；R1 原样结转；转 implement 关注 |
| a3-F008 | MEDIUM | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；C-24 全量套件义务的 tasks 承载缺口不在 requirements 修复面，未因 repair 改变；非阻塞 M/L；转 implement 关注 |
| a3-F009 | LOW | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |
| a3-F010 | LOW | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |
| a3-F011 | LOW | open | deferred | a3 域复用未复检（digest 4de6101d…，6 文件）；非阻塞 L；R1 原样结转；转 implement 关注 |

## 计数与差异

- 新发现：CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 0（合计 0）。
- carried：a1-F001 → rejected；a1-F002 → fixed；residue 39 行（a1 18 = 10M+8L；a2 10 = 4M+6L；a3 11 = 8M+3L）。
- 计数说明（纠正）：派发文本明细「a1 10M/8L、a2 4M/6L、a3 8M/3L」逐项相加为 10+8+4+6+8+3 = **39**，非文本所写「共 36 条」；已按唯一与已记录意图一致的读法（技能 § Rounds：MUST enumerate every open MEDIUM/LOW round-1 finding）逐条枚举全部 39 条。

## Anomalies

ANOMALY: 派发文本写「a1 10M/8L、a2 4M/6L、a3 8M/3L，共 36 条」，但逐域明细相加为 39 条（a1-findings.md 头部计数表与逐条标题复算：a1 10M+8L、a2 4M+6L、a3 8M+3L）；按技能 residue 规则逐条枚举全部 39 条，未采用错值 36。
ANOMALY: 派发文本称「逐文件 sha256 列表见 analyze-r2-reused-domains.json」，实际该 JSON 仅含各域 digest_sha256 与文件路径集（无逐文件 sha256）；本轮只读实测补齐 11 个文件的 sha256 并记入本文件头部，未改该 JSON。
