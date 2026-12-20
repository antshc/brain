"""Export native Draw.io XML to SVG with its editable model embedded."""

import argparse
import base64
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import unquote
import xml.etree.ElementTree as ET
import zlib


def page_models(document: ET.Element) -> list[ET.Element]:
    if document.tag == "mxGraphModel":
        return [document]
    if document.tag != "mxfile":
        raise ValueError("Expected an mxfile or mxGraphModel")

    models = []
    for page in document.findall("diagram"):
        model = page.find("mxGraphModel")
        if model is None:
            payload = (page.text or "").strip()
            if payload.startswith("<"):
                model = ET.fromstring(payload)
            else:
                xml = zlib.decompress(base64.b64decode(payload, validate=True), -15)
                model = ET.fromstring(unquote(xml.decode("utf-8")))
        models.append(model)
    if not models:
        raise ValueError("Draw.io file has no pages")
    return models


def editable_cells(document: ET.Element) -> list[dict]:
    pages = []
    for model in page_models(document):
        root = model.find("root")
        if model.tag != "mxGraphModel" or root is None:
            raise ValueError("Missing mxGraphModel root")

        cells = {}
        for element in root:
            cell = element if element.tag == "mxCell" else element.find("mxCell")
            if cell is None:
                continue
            cell_id = element.get("id") or cell.get("id")
            if not cell_id or cell_id in cells:
                raise ValueError("Draw.io cells need unique IDs")
            cells[cell_id] = (
                cell.get("vertex") == "1", cell.get("edge") == "1",
                cell.get("parent"), cell.get("source"), cell.get("target"),
            )

        if not any(vertex for vertex, *_ in cells.values()):
            raise ValueError("Diagram page has no editable shapes")
        for _, _, parent, source, target in cells.values():
            if any(ref and ref not in cells for ref in (parent, source, target)):
                raise ValueError("Diagram cell references an unknown cell")
        pages.append(cells)
    return pages


def export(source: Path, destination: Path, drawio: str) -> None:
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.drawio\.svg", destination.name):
        raise ValueError("Output must be named <kebab-case-id>.drawio.svg")

    expected = editable_cells(ET.parse(source).getroot())
    with TemporaryDirectory(prefix=".drawio-", dir=destination.parent) as temp:
        staged = Path(temp) / destination.name
        subprocess.run(
            [drawio, "--export", "--format", "svg", "--embed-diagram",
             "--theme", "dark", "--embed-svg-images", "--output", str(staged),
             str(source.resolve())],
            check=True,
            timeout=120,
        )
        svg = ET.parse(staged).getroot()
        if svg.tag != "{http://www.w3.org/2000/svg}svg" or not svg.get("content"):
            raise ValueError("Export is not an SVG with embedded Draw.io data")
        exported = editable_cells(ET.fromstring(svg.attrib["content"]))
        if exported != expected:
            raise ValueError("Embedded Draw.io cells differ from the source")
        os.replace(staged, destination)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--drawio", help="Draw.io Desktop executable")
    args = parser.parse_args()
    drawio = args.drawio or shutil.which("drawio") or shutil.which("draw.io")
    if drawio is None:
        parser.exit(1, "Draw.io Desktop CLI not found. Install it or pass --drawio.\n")
    try:
        export(args.source, args.destination, drawio)
    except (OSError, ValueError, ET.ParseError, zlib.error,
            subprocess.SubprocessError) as error:
        parser.exit(1, f"Draw.io SVG export failed: {error}\n")


if __name__ == "__main__":
    main()
