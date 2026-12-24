# Checkpoint 07 — implement

## 1. Artifact verification
- sentinel: IMPLEMENT-DONE（exit=0 sentinel=1；watcher w66 DONE rc0，log 末行 `IMPLEMENT-DONE`）
- U4: pass — 状态脊 § U4 — implement
- artifacts: `tasks.md` 68/68 `[x]`（0 open）；两载体 `Implemented`（`Total Features` 132）；候选树 C=`dc739dd326cf7ee40f9289260d521d7922cdaa79` / close-out B=`419b2db1b0b9d1cf2d8e18d86438dde7dfa046f7`（`B^==C`）；`closure-verdict.json` accept/Planned/final_path 7/7；`stage-evidence-index.md` `CLOSURE_READING_COMMIT=C`；`u4-rerun.json` accept/Implemented/final_path 7/7；`implement.jsonl` baseline seq1 + stage-status + u4 row；6 包 fresh-context verifier 全 pass（pkg1 11/11、pkg2 16/16、pkg3 14/14、pkg4 16/16、pkg5 复验 14/14 [首验 FAIL→repair-1 124f768d2→复验 PASS]、pkg6 15/15）；`implement-integrate` 8fa0823bd；Wrap-up `skill:implement-feature` session/exec-quant/feedback/closeout receipt 齐
- 115 六项读数：① payload accept/Planned + 身份行 CLOSURE_READING_COMMIT==B^ ② verdict accept ③ 独立 rerun accept/Implemented/7/7（`test-evidence/u4-rerun.json`，不覆盖执行侧）④ 身份匹配、两读数 verdict 一致 ⑤ U4 读数落 `test-evidence/driver-u4-implement-115.json` + `implement.jsonl` ⑥ `verification.md` 重写 `HARD_GATE_END_SHA=B`；`tests/contract/test_closure_hard_gate.py --workers 4` → **14 passed / 2 failed**（2 失败均 ∈ baseline-failed.txt 286 名，new 0；证据 `implement-u4-115-guard*.txt`）
- 门读数: closure rerun accept Implemented；GATE-1…GATE-6 记录于 `verification.md`（GATE-1 定向 new 0；GATE-2 mirrors rc0；GATE-3 零 open；GATE-4 final 7/7 + smoke；GATE-5 两块红跑；GATE-6 gitignore 两检查点）；`sync-mirrors.py --check` rc0、`regen-command-copies.py --check` rc0；scope closure outside=0；plan-owned audit：touched=[plan.md +5 行 EAS]，PLAN-EDIT declared minor（classification=declared；无 substantive/undeclared）
- anomaly 记录：pkg3 披露 guard 断言不可满足（pkg4 T049 修复）；pkg4 4 条处置已核实；pkg5 首验 2 new failures → repair-1 重钉 2 哈希转绿；implement U4 无阻断

## 2. Goal progress
| criterion | degree | evidence_ptr |
|---|---|---|
| n/a — 本线未绑定 goal（goal_slug=-） | not_evaluated | 状态脊 § U0 Entry Declaration |

## 3. Team configuration review
- evidence: n/a — 未绑定 team；proposal none；ratification not-ratified；applied no

## 4. Next stage concurrency / roster
- requested 24；effective 1；reason single-unit（review 四段 + ARC；内部 fresh-context 评审子代理只读不计写并发）；verifier reserve 1；roster stage-worker(review)

## 5. Direction audit
- reload tier T0+T1；Q1 rules in force；Q2 implement 按规则完成（6 包 pass + integrate + 115 六项 + Wrap-up 齐）；Q3 next=review；Q4 spine 已追加；Q5 territory 仅本特性产物，worktree tracked clean；verdict **on-track**

## 5b. Published-state check
- scope n/a — no history correction
