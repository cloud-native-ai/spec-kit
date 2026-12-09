# 不新增 instructions 常驻节读数（T044）

**Date (UTC)**: 2026-12-09
**Task**: T044（US5；FR-026、FR-028；C-063）
**判据**: `templates/instructions-template.md` 与 `.specify/instructions.md` 在 `BASELINE..HEAD` 区间的 `git diff` 为空（`BASELINE = 1b1174e5f`，按 requirements § Success Criteria 度量口径；MUST NOT 用裸 `git diff`）；`tests/contract/test_instructions_budget_superagent_section.py` 的既有断言全部继续通过。

## 1. 文件级 diff 读数

```
$ BASE=1b1174e5fc33ef437a4692daba9cdf46609b8b76
$ git diff --name-only "$BASE"..HEAD -- templates/instructions-template.md .specify/instructions.md
（无输出）
$ git diff --name-only "$BASE"..HEAD -- templates/instructions-template.md .specify/instructions.md | wc -l
0
```

- 两个文件的 `BASELINE..HEAD` diff 为空（diff-lines = 0）。
- 与 plan.md § Mirror Obligations 的声明一致：instructions 模板与其运行时副本**不在本变更集内**；通道维度经 owner 页、派发前置检查与派发面可达，未新增 instructions 常驻节。

## 2. 既有预算契约测试继续通过（唯一入口）

```
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_instructions_budget_superagent_section.py --names-out .specify/.tmp/pkg5/t044.names.txt
...
5 passed in 6.25s
# failed-name list written: .specify/.tmp/pkg5/t044.names.txt (0 entries) passes=1
```

- rc = 0；5 个既有测试函数全部通过（含 § Super Agent 指针节的位置、指针形态、运行时文件携带、生成尺寸预算与反向检查非盲五条断言）；failed-name 列表 0 entries。
- 同一断言集也在 `tests/contract/test_channel_engineering.py::test_instructions_pointer_section_untouched` 内被直接导入并逐条调用（C-063 的机械复证），经唯一入口全绿（见 T046 读数）。

**结论**：instructions 指针节与模板零改动，既有断言继续通过（C-063 判据满足）。
