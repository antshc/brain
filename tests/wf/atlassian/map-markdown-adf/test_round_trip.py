"""Round-trip: Markdown -> ADF -> Markdown preserves wording word for word."""
import json
import re

_ORIGINAL_MD = """<!-- adf:toc -->

# Heading One

A paragraph with **bold**, *italic*, `inline code`, a [link](https://example.com/page), and ~~strikethrough~~ text.

- bullet one
- bullet two

1. ordered one
2. ordered two

> a blockquote line

> [!WARNING]
> a panel line

Assignee: 🔵[In Progress]

```python
x = 1
```

| Col A | Col B |
| --- | --- |
| one | two |
| three | four |

<!-- adf:wide-table -->

| Wide A | Wide B |
| --- | --- |
| five | six |

---

<details>
<summary>More details</summary>

hidden paragraph text
</details>"""


def _words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9]+", text)


def test_round_trip_preserves_wording(md_to_adf, adf_to_md):
    doc = md_to_adf(_ORIGINAL_MD)
    round_tripped = adf_to_md(doc)
    assert _words(round_tripped) == _words(_ORIGINAL_MD)


def test_numbered_heading_reaches_a_stable_fixed_point(md_to_adf, adf_to_md):
    from atl_cli.conversion_guard import check_round_trip

    source = "## 1. Run ZIC locally"
    doc = md_to_adf(source)

    assert adf_to_md(doc) == source
    assert check_round_trip(doc) == []


def test_linked_code_from_adf_comes_back_as_a_plain_link_with_a_warning(run_cli):
    marks = [{"type": "code"}, {"type": "link", "attrs": {"href": "https://example.com"}}]
    doc = {"type": "doc", "version": 1, "content": [{"type": "paragraph", "content": [{"type": "text", "text": "Foo.Bar", "marks": marks}]}]}
    result = run_cli("adf-to-md", json.dumps(doc))
    assert result.returncode == 0
    assert result.stdout.strip() == "[Foo.Bar](https://example.com)"
    assert "code inside link omitted" in result.stderr


_LAYOUT_MD = """<!-- adf:breakout mode="wide" width="760" -->
<details>
<summary>Wide expand</summary>

inner
</details>

<!-- adf:breakout mode="full-width" -->
```python
x = 1
```

<!-- adf:table layout="wide" width="960" -->

| A | B |
| --- | --- |
| 1 | 2 |

<!-- adf:table width="600" -->

| C | D |
| --- | --- |
| 3 | 4 |

<!-- adf:wide-table -->

| E | F |
| --- | --- |
| 5 | 6 |"""


def test_breakout_and_table_attrs_round_trip_exactly(md_to_adf, adf_to_md):
    assert adf_to_md(md_to_adf(_LAYOUT_MD)).strip() == _LAYOUT_MD


def test_breakout_marker_sets_the_mark_on_the_next_expand_or_code_block(md_to_adf):
    expand, code, wide_960, width_600, wide = md_to_adf(_LAYOUT_MD)["content"]
    assert expand["marks"] == [{"type": "breakout", "attrs": {"mode": "wide", "width": 760}}]
    assert code["marks"] == [{"type": "breakout", "attrs": {"mode": "full-width"}}]
    assert (wide_960["attrs"]["layout"], wide_960["attrs"]["width"]) == ("wide", 960)
    assert (width_600["attrs"]["layout"], width_600["attrs"]["width"]) == ("default", 600)
    assert "width" not in wide["attrs"]


def test_breakout_marker_before_a_paragraph_is_rejected(run_cli):
    result = run_cli("md-to-adf", '<!-- adf:breakout mode="wide" -->\nplain text')
    assert result.returncode == 1
    assert "breakout marker must precede" in result.stderr
    assert result.stdout == ""


def test_float_table_width_from_confluence_renders_as_an_integer(adf_to_md):
    table = {
        "type": "table",
        "attrs": {"layout": "wide", "width": 960.0},
        "content": [{"type": "tableRow", "content": [{"type": "tableHeader", "content": [{"type": "paragraph", "content": [{"type": "text", "text": "H"}]}]}]}],
    }
    assert adf_to_md({"type": "doc", "content": [table]}).startswith('<!-- adf:table layout="wide" width="960" -->')


def test_breakout_on_the_toc_expand_round_trips_and_does_not_leak(md_to_adf, adf_to_md):
    source = '<!-- adf:breakout mode="wide" width="760" -->\n<!-- adf:toc -->\n\n<details>\n<summary>Later</summary>\n\nbody\n</details>'
    toc, later = md_to_adf(source)["content"]
    assert toc["marks"] == [{"type": "breakout", "attrs": {"mode": "wide", "width": 760}}]
    assert "marks" not in later
    assert adf_to_md(md_to_adf(source)).strip() == source


def test_children_macro_round_trips_through_the_publish_guard(md_to_adf, adf_to_md):
    source = '# Upgrades\n\n<!-- adf:children depth="2" -->\n\nTail.'
    assert adf_to_md(md_to_adf(source)) == source


def test_code_block_inside_list_items_round_trips_through_the_guard(md_to_adf, adf_to_md):
    source = (
        "1. Run:\n"
        "  ```bash\n"
        "  echo a\n"
        "  \n"
        "    indented\n"
        "  ```\n"
        "2. ```text\n"
        "  first-child code\n"
        "  ```\n"
        "3. Nested\n"
        "  - inner\n"
        "    ```bash\n"
        "    echo b\n"
        "    ```"
    )
    from atl_cli.conversion_guard import check_round_trip

    doc = md_to_adf(source)
    first_item = doc["content"][0]["content"][0]["content"]
    assert [child["type"] for child in first_item] == ["paragraph", "codeBlock"]
    assert first_item[1]["content"][0]["text"] == "echo a\n\n  indented"
    assert adf_to_md(doc) == source
    assert check_round_trip(doc) == []
