# Quickstart: 129-docs-evidence-gate

**Feature**: 129-docs-evidence-gate → Feature 129 Docs Evidence Gate（文档证据门禁）
**Date**: 2026-12-16 · 命令以仓库根（worktree）为相对基准。

四个场景：S-1 流程推演（无命令）；S-2 本阶段已执行的只读基线命令（实测输出）；
S-3 gate-then-commit 端到端 fixture 序列（implement 后可用；逐例声明前提，由守卫 C-25(e) 钉住）；
S-4 validate 基线生命周期 fixture 序列（implement 后可用；逐例声明前提，由守卫 C-25(d) 钉住）。

## S-1 — gate-then-commit 流程推演（无命令）

按 `shared/workflow/expression-gates.md` 的规则句推演一次文档断言写入：

1. **写入/编辑**：在工作树写入或编辑文档，含完整证据标注（`证据：实测，as-of <YYYY-MM-DD>，source: <可复算命令>`）。
   若为尚无提交历史的新文件，基线取 `HEAD` 提交日期（`git log -1 --format=%cs HEAD`），不使用 mtime。
2. **门禁（提交前）**：对工作树内容运行 `doc-consistency-check.py --action verify --path <文档> --faces evidence`；
   行内代码中的 `证据：` 字面量不算注记行；无 finding 且 face 为 `pass` → 退出 0。不要求先有提交。
3. **提交**：将文档提交（内容提交）。
4. **提交后复跑**：同日（「同日」= 新内容提交 `%cs` 与提交前基线同日，基线未推进）复跑同一命令，四项读数一致——退出码、evidence face 状态、
   finding `(rule, path, line)` 集与 degradation `(status, path, line, reason)` 集相同；跨日提交按既有 as-of 语义（`as-of` 早于新基线 → `as-of-stale`）。
5. **pointer-only 提交**：随后仅改动指针/链接记号的提交不重置 as-of 基线；复跑仍退出 0。
   内容变更提交推进基线，早于新基线的 `as-of` 报 `as-of-stale`（非零退出）。

## S-2 — 本阶段已执行的只读基线命令（2026-12-16 实测，可复跑）

这些命令在 plan 阶段真实执行，用于确认现状基线与缺省行为未被本设计改变：

```bash
python3 .specify/scripts/python/sync-mirrors.py --check
# 实测：rc=0；六对镜像 byte-identical（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 140 / shared 140）+ 六条 projection ok

python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root .
# 实测：rc=0；stdout {"violations": []}（缺省调用；未自动加载任何基线文件）
```

**前提（本阶段实测成立）**：`sync-mirrors.py --check` 编辑前基线为全对 ok（`test-evidence/research-measurements.txt` M-02）；
`docs/.speckit/validate-baseline.json` 当前不存在且默认 validate 不探测它（M-06）。

## S-3 — gate-then-commit 端到端 fixture 序列（implement 后可用）

**按例声明（逐例）**：下列命令中的后置行为由 implement 阶段落地（本阶段尚未改变引擎行为），
本阶段不执行；其可执行性前提与钉住契约如下（`/speckit.tasks` 与 `/speckit.implement` 应复测而非继承）：

- 前提 1：fixture 是 `git init` 的临时仓库（pytest `tmp_path`），在受制裁临时根之外由测试夹具管理；
- 前提 2：每步提交用显式 `-c user.email=... -c user.name=...` 与 `GIT_CONFIG_GLOBAL/SYSTEM` 隔离（既有 conftest 夹具）；
- 前提 3：`doc-consistency-check.py --faces evidence` 的散文视图判定、untracked `HEAD` 基线、pointer-only 分类由
  `contracts/evidence-face.contract.md` C-01…C-05 规定；fixture 提交日期由 commit 当天推导，不硬编码未来日期；
- 前提 4：钉住用例：`tests/contract/test_docs_evidence_gate.py`（`contracts/dual-identity-and-guards.contract.md` C-25(e)）。

```bash
# 1) fixture 仓库初始化 + 首个内容提交（建立 HEAD 日期）
git init -q && git add -A && git commit -qm init
# 2) 写入带完整新鲜标注的新文档（未跟踪）
#    断言：提交前 evidence 门禁退出 0，face=pass，无 not-evaluated 降级
python3 scripts/python/doc-consistency-check.py --action verify --path doc.md --faces evidence --format json
# 3) 提交该文档（内容提交）
git add doc.md && git commit -qm content
# 4) 提交后复跑同一命令：退出码 / face 状态 / finding 集 / degradation 集 与提交前一致（仍退出 0）
python3 scripts/python/doc-consistency-check.py --action verify --path doc.md --faces evidence --format json
# 5) 仅改指针/链接目标的 pointer-only 提交后复跑：仍退出 0、无 as-of-stale
git add doc.md && git commit -qm pointer && python3 scripts/python/doc-consistency-check.py --action verify --path doc.md --faces evidence --format json
# 6) 内容变更提交（如改断言文本）后复跑：旧 as-of 报 as-of-stale、退出 1
```

## S-4 — validate 基线生命周期 fixture 序列（implement 后可用）

**按例声明（逐例）**：以下 `--baseline` / `--action update-baseline` / `--note` 旗标与动作由 implement 阶段新增
（本阶段尚未存在），本阶段不执行；前提：

- 前提 1：fixture 文档空间 `<root>` 由测试构造（root 保留名违规、broken-link、note-frontmatter 等按需）；
- 前提 2：基线文件缺省是 `<root>/docs/.speckit/validate-baseline.json`（`contracts/validate-baseline.contract.md` C-09）；
- 前提 3：钉住用例：`tests/contract/test_docs_evidence_gate.py`（C-25(d)）；旗标词表以 `docs-utils.py --help` 为准。

```bash
# 1) 无基线缺省 validate：输出 {"violations": [...]}，非空退出 1（既有行为不变）
python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root <root>
# 2) 显式冻结当前违规为基线（输出 path/added/removed/retained；首跑 added=全部）
python3 skills/external/create-docs/scripts/docs-utils.py --action update-baseline --root <root> --note "upstream snapshot"
# 3) 带基线重复 validate：new 为空 → 退出 0；known 中可见既有违规，violations 保留全量
python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root <root> --baseline <root>/docs/.speckit/validate-baseline.json
# 4) 新增基线外违规 → 退出 1 且列入 baseline.new；修复某条既有违规 → 其基线条目进入 baseline.stale
# 5) 畸形/缺失基线 → stderr 错误 + 退出 2（不输出成功 JSON）
```
