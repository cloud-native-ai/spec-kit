import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "read-diagram.py"


class ReadDiagramTests(unittest.TestCase):
    def setUp(self):
        root = Path(os.environ["DRAW_DIAGRAM_TEST_OUTPUT"])
        self.dir = Path(tempfile.mkdtemp(prefix="read-diagram-", dir=str(root)))

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def write(self, name, text):
        path = self.dir / name
        path.write_text(text, encoding="utf-8")
        return path

    def read_ok(self, source, *extra):
        output = self.dir / (source.name + ".reading.json")
        result = self.run_cli("read", "--source", source, "--output", output, *extra)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        check = self.run_cli("validate", "--reading", output)
        self.assertEqual(check.returncode, 0, check.stdout)
        return json.loads(output.read_text(encoding="utf-8"))

    def test_drawio_nonstandard_roots_and_nested_geometry(self):
        source = self.write("nested.drawio", '''<mxfile><diagram><mxGraphModel><root>
<mxCell id="root"/><mxCell id="layer" parent="root"/>
<mxCell id="g" style="group" vertex="1" parent="layer"><mxGeometry x="20" y="20" width="200" height="120" as="geometry"/></mxCell>
<mxCell id="a" value="A" style="rounded=1;strokeColor=#000000;" vertex="1" parent="g"><mxGeometry x="10" y="35" width="60" height="30" as="geometry"/></mxCell>
<mxCell id="b" value="B" vertex="1" parent="layer"><mxGeometry x="300" y="50" width="60" height="30" as="geometry"/></mxCell>
<mxCell id="r" edge="1" parent="layer" source="a" target="b" style="strokeColor=#CC0000;"><mxGeometry relative="1" as="geometry"/></mxCell>
</root></mxGraphModel></diagram></mxfile>''')
        reading = self.read_ok(source)
        self.assertEqual(len(reading["groups"]), 1)
        self.assertEqual(len(reading["elements"]), 2)
        self.assertEqual(reading["elements"][0]["bounds"], {"x": 30.0, "y": 55.0, "w": 60.0, "h": 30.0})
        self.assertEqual(reading["relations"][0]["style"]["strokeColor"], "#CC0000")
        self.assertEqual(reading["coverage"]["native_cells"], 4)

    def test_native_format_matrix(self):
        samples = {
            "mermaid": ("simple.mmd", "flowchart LR\nsubgraph prod[生产]\na[A] -->|调用| b[B]\nend\n", 2, 1),
            "plantuml": ("simple.puml", "@startuml\npackage \"生产\" {\ncomponent [A] as a\ncomponent [B] as b\n}\na --> b : 调用\n@enduml\n", 2, 1),
            "echarts": ("simple.json", json.dumps({"series": [{"type": "graph", "data": [{"name": "A"}, {"name": "B"}], "links": [{"source": "A", "target": "B"}]}]}), 2, 1),
            "d3js": ("simple-d3.json", json.dumps({"nodes": [{"id": "a"}, {"id": "b"}], "links": [{"source": "a", "target": "b"}]}), 2, 1),
            "excalidraw": ("simple.excalidraw", json.dumps({"appState": {}, "elements": [{"id": "a", "type": "rectangle", "x": 0, "y": 0, "width": 80, "height": 40}, {"id": "b", "type": "rectangle", "x": 160, "y": 0, "width": 80, "height": 40}, {"id": "r", "type": "arrow", "x": 80, "y": 20, "width": 80, "height": 0, "startBinding": {"elementId": "a"}, "endBinding": {"elementId": "b"}}]}), 2, 1),
        }
        for engine, (name, text, elements, relations) in samples.items():
            with self.subTest(engine=engine):
                reading = self.read_ok(self.write(name, text))
                self.assertEqual(len(reading["elements"]), elements)
                self.assertEqual(len(reading["relations"]), relations)
                self.assertEqual(reading["source"]["reading_mode"], "native")

    def test_visual_fallback_and_certainty_rejection(self):
        source = self.dir / "simple.png"
        source.write_bytes(b"\x89PNG\r\n\x1a\n")
        output = self.dir / "visual.json"
        result = self.run_cli("read", "--source", source, "--output", output)
        self.assertEqual(result.returncode, 4, result.stdout)
        self.assertFalse(output.exists())
        candidate = self.write("candidate.json", json.dumps({"title": "", "canvas": None, "groups": [], "elements": [{"id": "a", "label": "A", "bounds": None, "evidence": {"source": "visual", "locator": "left box"}, "confidence": 1.0}], "relations": [], "visual_encodings": [], "ambiguities": [], "coverage": {"visual_full_scene": True}}))
        rejected = self.run_cli("read", "--source", source, "--visual-candidate", candidate, "--output", output)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("cannot claim certainty", rejected.stdout)
        value = json.loads(candidate.read_text())
        value["elements"][0]["confidence"] = 0.95
        candidate.write_text(json.dumps(value), encoding="utf-8")
        reading = self.read_ok(source, "--visual-candidate", candidate, "--require-complete")
        self.assertEqual(reading["source"]["reading_mode"], "visual")

    def test_source_tamper_rejected(self):
        source = self.write("simple.mmd", "flowchart LR\na[A] --> b[B]\n")
        output = self.dir / "tamper.json"
        result = self.run_cli("read", "--source", source, "--output", output)
        self.assertEqual(result.returncode, 0, result.stdout)
        source.write_text("flowchart LR\na[Changed] --> b[B]\n", encoding="utf-8")
        check = self.run_cli("validate", "--reading", output)
        self.assertEqual(check.returncode, 1)
        self.assertIn("sha256 mismatch", check.stdout)

    def test_partial_native_requires_visual_or_explicit_opt_in(self):
        source = self.write("partial.mmd", "flowchart LR\na[A] --> b[B]\nthis is unsupported syntax !!!\n")
        output = self.dir / "partial.json"
        result = self.run_cli("read", "--source", source, "--output", output)
        self.assertEqual(result.returncode, 4, result.stdout)
        reading = self.read_ok(source, "--allow-partial-native")
        self.assertEqual(reading["coverage"]["status"], "partial")


if __name__ == "__main__":
    unittest.main()
