from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

import bundle_artifacts
from bundle_artifacts import BundleError, bundle

SCRIPT = Path(bundle_artifacts.__file__)


def tree(root: Path, files: dict[str, str | bytes]) -> Path:
    for relative, content in files.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")
    return root


class TestMerge:
    def test_every_file_is_a_fenced_section_in_path_order(self, tmp_path):
        sketch = tree(tmp_path / "s", {"b/z.py": "x = 1\n", "a.go": "package a\n", "b/a.md": "## Part\n"})
        body, skipped = bundle(sketch)
        assert body == (
            "# Design sketch\n\n"
            "## `a.go`\n\n```go\npackage a\n```\n\n"
            "## `b/a.md`\n\n```markdown\n## Part\n```\n\n"
            "## `b/z.py`\n\n```python\nx = 1\n```\n")
        assert skipped == []

    def test_single_file_sketch(self, tmp_path):
        path = tree(tmp_path, {"only.ts": "export type T = 1;\n"}) / "only.ts"
        assert "## `only.ts`" in bundle(path)[0]

    def test_fence_longer_than_any_backtick_run(self, tmp_path):
        body, _ = bundle(tree(tmp_path / "s", {"x.txt": "a ```` b\n"}))
        assert "`````\na ```` b\n`````" in body

    def test_unknown_extension_has_bare_fence(self, tmp_path):
        assert "```\ndata\n```" in bundle(tree(tmp_path / "s", {"notes.weird": "data\n"}))[0]

    def test_metadata_and_empty_files_skipped(self, tmp_path):
        sketch = tree(tmp_path / "s", {
            "a.cs": "class A {}\n", "a.cs:Zone.Identifier": "[ZoneTransfer]\n", ".DS_Store": "x", "blank.txt": "  \n",
            ".git/config": "[core]\n",
        })
        body, skipped = bundle(sketch)
        assert body.count("\n## ") == 1 and "## `a.cs`" in body
        assert {s["path"]: s["reason"] for s in skipped} == {
            ".DS_Store": "metadata", "a.cs:Zone.Identifier": "metadata", "blank.txt": "empty"}

    def test_binary_file_is_an_error_not_dropped(self, tmp_path):
        sketch = tree(tmp_path / "s", {"a.txt": "ok\n", "img.png": b"\x89PNG\x00\x01"})
        with pytest.raises(BundleError, match="img.png"):
            bundle(sketch)

    def test_missing_or_textless_sketch_fails(self, tmp_path):
        with pytest.raises(BundleError, match="not found"):
            bundle(tmp_path / "absent")
        with pytest.raises(BundleError, match="no text files"):
            bundle(tree(tmp_path / "s", {"e.txt": ""}))

    def test_oversized_merge_fails_instead_of_splitting(self, tmp_path):
        with pytest.raises(BundleError, match="over the 1000 limit"):
            bundle(tree(tmp_path / "s", {"big.txt": "x" * 2000}), max_chars=1000)


class TestModuleMap:
    def test_module_map_merged_before_sketch_files(self, tmp_path):
        sketch = tree(tmp_path / "s", {"01-Core.cs": "class A {}\n"})
        module_map = tree(tmp_path / "m", {"module-map.md": "# Map\n"}) / "module-map.md"
        body, _ = bundle(sketch, module_map=module_map)
        assert body.index("## `module-map.md`") < body.index("## `01-Core.cs`")

    def test_missing_module_map_fails(self, tmp_path):
        sketch = tree(tmp_path / "s", {"a.cs": "class A {}\n"})
        with pytest.raises(BundleError, match="module map not found"):
            bundle(sketch, module_map=tmp_path / "absent.md")


class TestCli:
    def run(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)

    def test_writes_one_body_and_manifest(self, tmp_path):
        sketch = tree(tmp_path / "s", {"a.py": "a = 1\n", "v.html": "<b>x</b>"})
        module_map = tree(tmp_path / "m", {"module-map.md": "# Map\n"}) / "module-map.md"
        done = self.run("--sketch", str(sketch), "--module-map", str(module_map), "--out-dir", str(tmp_path / "out"))
        assert done.returncode == 0, done.stderr
        manifest = json.loads(done.stdout)
        assert manifest == json.loads((tmp_path / "out" / "manifest.json").read_text())
        [entry] = manifest["artifacts"]
        assert (entry["name"], entry["type"], Path(entry["file"]).name) == ("Design sketch", "generic", "001.md")
        text = Path(entry["file"]).read_text()
        assert all(f"## `{name}`" in text for name in ("module-map.md", "a.py", "v.html"))

    def test_errors_exit_2_and_write_nothing(self, tmp_path):
        sketch = tree(tmp_path / "s", {"bin.dat": b"\x00\x01"})
        done = self.run("--sketch", str(sketch), "--out-dir", str(tmp_path / "out"))
        assert done.returncode == 2 and "binary" in done.stderr and not (tmp_path / "out").exists()

    def test_non_empty_out_dir_rejected(self, tmp_path):
        sketch = tree(tmp_path / "s", {"a.txt": "x\n"})
        (tmp_path / "out").mkdir()
        (tmp_path / "out" / "keep").write_text("k")
        done = self.run("--sketch", str(sketch), "--out-dir", str(tmp_path / "out"))
        assert done.returncode == 2 and "not empty" in done.stderr
