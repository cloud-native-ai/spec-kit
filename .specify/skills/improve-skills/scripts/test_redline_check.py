"""redline-check.py 否定语境 / 豁免标记 / evidence 完整性回归测试（RED-GREEN）。

redline-check-fixture: 本文件是 redline-check.py 自身的回归夹具，内含故意违规字符串用于测试检测器；目录扫描按 scanner-fixture 豁免并报告。

缺陷背景（2026-12-23 实测，profiles-browsers 存量 TRIGGERED）：
  1. NEGATION 只认「禁止/严禁/不得…」，**不认「禁」单字与「不是/都不是」**，也不认
     「扫描器模式清单」语境 → 把遵守红线的文档（禁令、诊断、guard 的 pattern 列表）
     判成 hard focus-steal 违规，造成永久假 TRIGGERED。
  2. 完全不认 `focus-ok: <reason>` 豁免标记（focus_safe_tab.py guard 已有该语义）。
  3. evidence 被 `[:8]`（render）与 `[:20]`（evaluate）截断：verdict 报 10 条却只展示
     8 条，使「逐条核实并记录例外」无法完成。

安全不变量（反向用例，必须仍被判违规）：
  - 真实 `bring_to_front()` 调用（无否定语境）
  - `focus-ok:` 后**无理由**（豁免须带理由）
  - 「解禁后调用 bringToFront」（否定词不得被「解禁/解禁」这类反义前缀骗过）
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("redline-check.py")

# 中性垫行：确保被测行 ±2 行窗口内不含任何否定词/豁免标记，避免夹具自证
PAD = "本段描述采集流程与产物落盘口径。\n" * 3
HEAD = "# 测试技能\n\n使用 playwright 驱动浏览器，全程 focus-safe（open -g 后台）。\n\n"


class NegationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def scan(self, body, *extra):
        (self.root / "SKILL.md").write_text(HEAD +
                                            PAD + body + "\n" + PAD, encoding="utf-8")
        out = subprocess.run([sys.executable, str(SCRIPT), str(self.root / "SKILL.md"),
                              "--json", *extra], capture_output=True, text=True)
        self.assertIn(out.returncode, (0, 1), out.stderr)
        return json.loads(out.stdout), out

    def rl(self, report):
        return next(r for r in report["redLines"] if r["id"] == "RL-FOCUS-01")

    # ---- 安全反向用例：真违规必须仍被判 ----

    def test_genuine_violation_still_flagged(self):
        rep, _ = self.scan("执行 page.bring_to_front() 把窗口置前。")
        r = self.rl(rep)
        self.assertEqual(rep["verdict"], "triggered", "真实焦点抢夺必须仍触发红线")
        self.assertGreaterEqual(r["violationCount"], 1)

    def test_focus_ok_without_reason_still_flagged(self):
        rep, _ = self.scan("page.bring_to_front()  # focus-ok:")
        self.assertEqual(rep["verdict"], "triggered", "豁免标记无理由不得生效")

    def test_lifted_ban_not_treated_as_negation(self):
        rep, _ = self.scan("解禁后调用 page.bring_to_front() 置前窗口。")
        self.assertEqual(rep["verdict"], "triggered", "「解禁」不是禁令，不得骗过否定识别")

    # ---- 假阳性修正（RED→GREEN）----

    def test_cjk_bare_prohibition_not_flagged(self):
        rep, _ = self.scan(
            "复用既有后台标签或 focus_safe_tab.py open；禁 new_page/bringToFront")
        r = self.rl(rep)
        self.assertEqual(r["violationCount"], 0, f"「禁 X」是禁令不是违规: {r}")
        self.assertGreaterEqual(r["prohibitionStatements"], 1)

    def test_cjk_diagnostic_negation_not_flagged(self):
        rep, _ = self.scan('**根因（两条，都不是"用了 new_page/bringToFront"）**：')
        self.assertEqual(self.rl(rep)["violationCount"], 0, "「都不是用了 X」是诊断不是违规")

    def test_scanner_pattern_list_not_flagged(self):
        body = ("guard <path>...  Static scan of files/dirs for focus-unsafe calls\n"
                "                (new_page( / newPage(, bringToFront, bring_to_front,\n"
                "                activateTarget, /json/new, window.open())")
        rep, _ = self.scan(body)
        self.assertEqual(self.rl(rep)["violationCount"], 0,
                         "扫描器自身的被禁模式清单不是违规")

    def test_zero_use_discipline_not_flagged(self):
        rep, _ = self.scan(
            '"焦点纪律：全程复用既有后台标签（用户登录态所在），零 new_page / 零 bringToFront"')
        self.assertEqual(self.rl(rep)["violationCount"], 0, "「零 X」是零使用纪律，属禁令")

    def test_zero_trust_word_not_treated_as_negation(self):
        """安全反向：「零信任」等无关 CJK 词不得被当成否定而放过真违规。"""
        rep, _ = self.scan("零信任架构下调用 page.bring_to_front() 置前窗口。")
        self.assertEqual(rep["verdict"], "triggered", "零信任不是禁令，不得骗过否定识别")

    def test_focus_ok_with_reason_waives_and_is_reported(self):
        rep, _ = self.scan(
            "page.bring_to_front()  # focus-ok: human-capture 扫码登录需真人窗口")
        r = self.rl(rep)
        self.assertEqual(r["violationCount"], 0, "带理由的 focus-ok 应豁免")
        self.assertGreaterEqual(
            r.get("waivedSignalCount", 0), 1, "豁免必须被报告而非静默丢弃")
        self.assertTrue(any("focus-ok" in (v.get("exempt", "") or "")
                            for v in r.get("waivedSignals", [])))

    # ---- evidence 完整性 ----

    def test_evidence_not_truncated(self):
        body = "\n".join(
            f"步骤{i}：调用 page.bring_to_front() 置前。" for i in range(1, 13))
        rep, out = self.scan(body)
        r = self.rl(rep)
        self.assertEqual(r["violationCount"], 12)
        self.assertEqual(len(r["violations"]), 12, "JSON 不得截断 evidence")
        txt = subprocess.run([sys.executable, str(SCRIPT), str(self.root / "SKILL.md")],
                             capture_output=True, text=True).stdout
        self.assertEqual(txt.count("evidence  :"), 12, "人读渲染不得只展示 8 条")

    # ---- 扫描器自身夹具豁免（RED→GREEN）+ 安全反向 ----

    def _scan_tree(self, files):
        """多文件目录扫描：files = {相对路径: 内容}，SKILL.md 必须在内。"""
        for rel, content in files.items():
            p = self.root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")
        out = subprocess.run([sys.executable, str(SCRIPT), str(self.root / "SKILL.md"),
                              "--json"], capture_output=True, text=True)
        self.assertIn(out.returncode, (0, 1), out.stderr)
        return json.loads(out.stdout)

    def test_declared_fixture_exempt_and_reported(self):
        rep = self._scan_tree({
            "SKILL.md": HEAD + PAD,
            ".specify/scripts/test_fixture.py":
                '"""redline-check-fixture: 回归夹具，故意含违规 token。"""\n'
                'x = "page.bring_to_front()"\n',
        })
        self.assertEqual(rep["verdict"], "pass", "声明式夹具不得触发红线")
        self.assertEqual(len(rep["waivedFiles"]), 1, "豁免必须被报告而非静默跳过")
        self.assertEqual(rep["waivedFiles"][0]["exempt"], "scanner-fixture")
        self.assertTrue(rep["waivedFiles"][0]["reason"], "豁免必须带理由")

    def test_fixture_marker_without_reason_not_exempt(self):
        rep = self._scan_tree({
            "SKILL.md": HEAD + PAD,
            ".specify/scripts/sneaky.py":
                '# redline-check-fixture:\nx = "page.bring_to_front()"\n',
        })
        self.assertEqual(rep["waivedFiles"], [], "无理由的夹具标记不得豁免")
        r = self.rl(rep)
        self.assertTrue(any(v["file"].endswith("sneaky.py") for v in r["violations"]),
                        "无理由标记的文件必须仍被扫描并判违规")

    def test_real_violation_beside_fixture_still_flagged(self):
        """安全反向：夹具豁免不得掩盖同目录的真实违规。"""
        rep = self._scan_tree({
            "SKILL.md": HEAD + PAD,
            ".specify/scripts/test_fixture.py":
                '"""redline-check-fixture: 回归夹具。"""\nx = "page.bring_to_front()"\n',
            ".specify/scripts/real_code.py": 'def go():\n    page.bring_to_front()\n',
        })
        self.assertEqual(rep["verdict"], "triggered", "真实违规必须仍被判")
        r = self.rl(rep)
        self.assertTrue(any(v["file"].endswith("real_code.py") for v in r["violations"]))
        self.assertEqual(len(rep["waivedFiles"]), 1)

    def test_file_only_never_exempts(self):
        """显式点名的目标永不豁免，即使带夹具标记。"""
        (self.root / "SKILL.md").write_text(
            HEAD + PAD + "# redline-check-fixture: 试图豁免\npage.bring_to_front()\n" + PAD,
            encoding="utf-8")
        out = subprocess.run([sys.executable, str(SCRIPT), str(self.root / "SKILL.md"),
                              "--json", "--file-only"], capture_output=True, text=True)
        rep = json.loads(out.stdout)
        self.assertEqual(rep["verdict"], "triggered", "--file-only 不得被夹具标记骗过")


if __name__ == "__main__":
    unittest.main()
