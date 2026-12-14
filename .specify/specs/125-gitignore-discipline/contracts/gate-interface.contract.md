# Contract: 门控脚本接口（gate-interface）

**Feature**: 125-gitignore-discipline → Feature 125 Gitignore Discipline（忽略纪律）
**FR 覆盖**: FR-007, FR-008, FR-013, FR-014, FR-015, FR-016, FR-017, FR-021
**载体**: `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`）；设计来源契约，不是第二 owner（行为事实 owner 是脚本代码，规则语义 owner 是 owner 页）

本契约固定 `gitignore-gate.py` 的只读调用面、动作语义、封闭判决值、退出码与授权记录校验规则。
所有输出与退出码 MUST 由程序给出，MUST NOT 由模型判断。

## 条款

- **C-08** (carrier, read-only shape and interface): 判定载体 MUST 是只读确定性脚本 `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py` 经 `sync-mirrors.py --write` 生成并 byte-identical）：单次进程、零写盘、无网络、无常驻服务、仅 Python 标准库（`>=3.8`）；仅调用只读 git 子命令。脚本 MUST 支持 `-h` / `--help`（等价、含 `usage` / `options` / `side-effects` / `exit-codes` 四标签）与 `--version`（单行 `<script-name> <framework-version>`，版本从 `pyproject.toml` 有界读取）；未知选项/未知动作 MUST 以 exit 2 拒绝；标志在场时 MUST 先于任何动作回答。动作封闭为 `check-ignore` 与 `classify`；选项封闭为 `--repo PATH`、`--stdin`、`--intended PATH`、`--intended-file FILE`、`--authorization-file FILE`（另加 `-h/--help/--version`）。`--repo` 默认当前目录。使用 `scripts/python/` 既有只读脚本形态并满足脚本接口契约的 `optional-read-only` 豁免面。(FR-014, FR-021)
- **C-09** (check-ignore action): `check-ignore` MUST 接收一个或多个仓库根相对 POSIX 路径（位置参数）或经 `--stdin` 读取 NUL 分隔路径列表（二者互斥，恰一且非空）；空集、绝对路径、`..` 越界路径或二者同给 MUST exit 2。动作 MUST 以单次 [[STR-001]]（`git -C <repo> check-ignore --no-index --stdin -z`，NUL 分隔；`--no-index` 使已跟踪/已暂存路径同样按 `.gitignore` 规则报告命中）查询全部路径并解析 NUL 输出集合，逐路径输出封闭三值 `ignored` / `not-ignored` / `non-git`（stdout 单行 JSON：`{"results":[{"path":"…","verdict":"ignored|not-ignored|non-git"},…]}`，`results` 保持输入顺序，`ensure_ascii=False`、紧凑分隔、键序固定）。退出码封闭：0 全部 `ignored`；1 任一 `not-ignored`；2 非 git 上下文（全部路径 verdict 为 `non-git`，stderr 以 `gitignore-gate: non-git context:` 明示）或输入/环境错误。非 git 上下文 MUST 显式降级、MUST NOT 伪造「已忽略/已通过」读数；MUST NOT 依赖 git 退出码做逐路径判决（实测混合输入 git rc=0）。(FR-007, FR-013, FR-017)
- **C-10** (classify action inputs and output envelope): `classify` MUST 接收非空候选路径集（位置参数或 `--stdin` NUL 分隔，二者互斥）、可选意图交付物集合（`--intended PATH` 可重复与 `--intended-file FILE` 的并集；后者为 UTF-8 JSON 字符串数组，读取失败或形态不符 → exit 2）与可选 `--authorization-file FILE`。候选与 `--intended` 路径 MUST 为仓库根相对 POSIX 路径（无前导 `/`、无 `..` 分量、非空、非以 `/` 结尾）；违反或空候选集 MUST exit 2。动作 stdout MUST 输出单行 JSON：`{"results":[{"path":"…","verdict":"…"},…],"findings":[{"path":"…","kind":"…"},…]}`（`results` 按候选输入顺序；`findings` 按 `(path, kind)` 字典序；键序固定；`ensure_ascii=False`、紧凑分隔）。退出码封闭：0 全部候选放行（`intended` 或 `ignored-authorized`）；1 任一候选拒绝（`ignored` 或 `unignored-undeclared`）；2 输入/环境错误或非 git 上下文（非 git 时 stdout 不输出放行判决，stderr 明示 `non-git`）。同一输入两次运行 stdout 逐字节一致且不得写盘。(FR-008, FR-014)
- **C-11** (classify verdicts and findings): 每个候选路径 MUST 得封闭四值之一：`intended`（放行）、`ignored-authorized`（放行）、`ignored`（拒绝）、`unignored-undeclared`（拒绝）。判定序 MUST 为：先判是否被 [[STR-001]]（与 C-09 同一查询语义：`git check-ignore --no-index --stdin -z`，使已暂存/已跟踪候选同样按 `.gitignore` 规则匹配）匹配——是则仅当存在 C-12 有效授权记录时判 `ignored-authorized`，否则判 `ignored`（包括已在意图集合但被忽略且无授权的路径，以及已暂存/已跟踪且被 `.gitignore` 覆盖且无有效授权记录的路径）；未被忽略时，在意图集合中判 `intended`，否则判 `unignored-undeclared`。findings MUST 覆盖且仅覆盖：候选集之外、未跟踪且未忽略的文件（经 `git ls-files --others --exclude-standard -z` 派生，kind `untracked-unignored-outside-candidates`）与命中忽略 pattern 的已跟踪文件（经 `git ls-files -z` 与 `git check-ignore --no-index --stdin -z` 派生，kind `tracked-ignored`）。findings MUST NOT 改变退出码（不阻断无关合法提交）；`tracked-ignored` 文件 MUST 仅报告，MUST NOT 调用 `git rm --cached` 或删除文件；未被暂存的已忽略 scratch 不构成候选且不产生违规。(FR-008, FR-013, FR-014, FR-016)
- **C-12** (authorization record — closed four fields and validation): `--authorization-file FILE` MUST 读取 JSON Lines（空行忽略）；每行 MUST 为 JSON 对象，恰含封闭四键 `path`、`reason`、`authority`、`recorded_at`（均非空字符串）；文件不可读或 JSON 不可解析 MUST exit 2。一条记录 MUST 在以下条件全部成立时有效：(a) `path` 为仓库根相对 POSIX 路径且与候选路径逐字匹配；(b) `reason` 非空；(c) `authority` 以 `user:` 开头且其后引文/指针非空，或以 `record:` 开头后接 `<仓库根相对 .md 路径>#<非空具名裁定>` 且该路径在仓库内存在、裁定字面出现在该文件；(d) `recorded_at` 匹配 `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?Z$`。字段缺失/多余、空值、`agent`/`self`/`model` 等自我授权、不可解析的 `record:` 路径或非法时间戳 MUST 使该记录无效并按「无授权」拒绝（不 abort 运行）；同一 `path` 出现多条记录 MUST 全部判无效。授权记录 MUST 落在当前运行既有的带日期记录面（阶段 `test-evidence/` 文件或运行 session / closeout 记录），不新建存储；无记录/无效记录时被忽略路径 MUST 判 `ignored` 拒绝。(FR-008, FR-015)
- **C-13** (exceptions, boundary and degradation): 五项例外封闭集由 owner 页拥有；门控 MUST 以机械方式体现其边界：仓外路径（含 `~/tmp/<project>/<purpose>/`）与绝对/越界路径 MUST 不进入候选（输入错误 exit 2，`.gitignore` 不适用）；库/OS 临时目录不进入候选；原子写临时文件在同一操作内清理则不成候选、作为残留候选时按普通候选判定（未忽略且未声明 → `unignored-undeclared` 拒绝）；带日期记录作为意图交付物可判 `intended`，被宽 pattern 命中且无授权 MUST 判 `ignored` 拒绝（不得静默隐藏）；显式 [[STR-002]]（`git add -f`）仅经 C-12 有效授权记录放行。非 git 上下文对两动作 MUST 显式降级（`check-ignore` 的 `non-git` 判决与 exit 2；`classify` 的 exit 2 与 `non-git` 声明），MUST NOT 产生假绿；动作不修改索引、不改写工作树、不联网、不产生时间戳或随机输出。(FR-015, FR-017, FR-021)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-08 | FR-014, FR-021 | 脚本在位、镜像 byte-identical、`-h/--help/--version` 与未知选项 exit 2 实测 |
| C-09 | FR-007, FR-013, FR-017 | check-ignore 三值与 0/1/2 退出码 fixture；非 git 显式降级 |
| C-10 / C-11 | FR-008, FR-013, FR-014, FR-016 | classify 四判决 fixture（红/绿）+ findings 不改退出码 + tracked-ignored 只报告 |
| C-12 | FR-008, FR-015 | 授权记录四字段有效/无效/自我授权/重复 path fixture |
| C-13 | FR-015, FR-017, FR-021 | 五项例外边界 fixture；零写盘；非 git 不假绿 |
