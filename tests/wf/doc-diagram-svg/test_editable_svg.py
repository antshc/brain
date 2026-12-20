"""Regression coverage for editable SVG export and stencil lookup."""

import base64
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import quote
import xml.etree.ElementTree as ET
import zlib


SKILL_SCRIPTS = (
    Path(__file__).resolve().parents[3] / "plugins" / "wf" / "skills"
    / "doc-diagram-svg" / "scripts"
)
MODEL = """<mxGraphModel><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="a" parent="1" vertex="1"><mxGeometry as="geometry"/></mxCell>
<mxCell id="b" parent="1" vertex="1"><mxGeometry as="geometry"/></mxCell>
<mxCell id="e" parent="1" edge="1" source="a" target="b">
<mxGeometry relative="1" as="geometry"/></mxCell>
</root></mxGraphModel>"""


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, SKILL_SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


exporter = load_script("export_svg")
lookup = load_script("find_shapes")


class ExportTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.source = Path(temp.name) / "diagram.drawio"
        self.source.write_text(MODEL, encoding="utf-8")
        self.output = Path(temp.name) / "example.drawio.svg"

    def export_with(self, content):
        def drawio(command, **_):
            self.assertIn("--embed-diagram", command)
            staged = Path(command[command.index("--output") + 1])
            svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg")
            if content is not None:
                svg.set("content", content)
            ET.ElementTree(svg).write(staged, encoding="utf-8")

        with patch.object(exporter.subprocess, "run", side_effect=drawio):
            exporter.export(self.source, self.output, "drawio")

    def test_keeps_only_final_svg_and_original_source(self):
        self.export_with(f'<mxfile><diagram>{MODEL}</diagram></mxfile>')
        self.assertEqual(set(self.output.parent.iterdir()), {self.source, self.output})

    def test_accepts_compressed_embedded_model(self):
        compressor = zlib.compressobj(wbits=-15)
        payload = compressor.compress(quote(MODEL, safe="").encode())
        payload += compressor.flush()
        self.export_with(f'<mxfile><diagram>{base64.b64encode(payload).decode()}</diagram></mxfile>')
        self.assertTrue(self.output.is_file())

    def test_rejects_missing_or_changed_model_without_replacing_output(self):
        self.output.write_bytes(b"previous")
        for content in (None, MODEL.replace('target="b"', 'target="a"')):
            with self.subTest(content=content), self.assertRaises(ValueError):
                self.export_with(content)
            self.assertEqual(self.output.read_bytes(), b"previous")
        self.assertEqual(set(self.output.parent.iterdir()), {self.source, self.output})

    def test_rejects_dangling_connections_before_running_drawio(self):
        self.source.write_text(MODEL.replace('target="b"', 'target="missing"'), encoding="utf-8")
        with patch.object(exporter.subprocess, "run") as drawio, self.assertRaises(ValueError):
            exporter.export(self.source, self.output, "drawio")
        drawio.assert_not_called()


class LookupTests(unittest.TestCase):
    def test_library_filter_and_absolute_image(self):
        index = [
            {"title": "Azure app", "w": 64, "h": 64,
             "tags": "azure2 app", "style": "shape=image;image=img/azure.svg;"},
            {"title": "AWS app", "w": 48, "h": 48,
             "tags": "aws4 app", "style": "shape=mxgraph.aws4.app;"},
        ]
        self.assertEqual(
            lookup.stencil_matches("AZURE2 app", index),
            ["Azure app 64x64 shape=image;image=https://app.diagrams.net/img/azure.svg;"],
        )

    def test_icon_fallback_filters_unsafe_style_characters(self):
        result = {"images": [
            {"title": "safe", "url": "https://icons.example/icon.svg"},
            {"title": "bad", "url": "https://icons.example/a;strokeColor=none"},
        ]}
        with patch.object(lookup, "load_json", return_value=result):
            self.assertEqual(
                lookup.icon_matches("app"),
                ["safe 48x48 " + lookup.ICON_STYLE_PREFIX + "https://icons.example/icon.svg"],
            )


if __name__ == "__main__":
    unittest.main()
