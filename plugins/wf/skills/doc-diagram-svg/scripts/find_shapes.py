"""Look up Draw.io stencils and icons using the official indexes."""

import argparse
import json
import re
from urllib.parse import quote
from urllib.request import urlopen


INDEX_URL = (
    "https://cdn.jsdelivr.net/gh/jgraph/drawio-mcp@343eb86d3b5639ee9c37a9ce9dc63feec1797b28/"
    "shape-search/search-index.json"
)
ICON_SEARCH_URL = "https://icons.diagrams.net/api/icons/search?p=0&c=3&q="
ICON_STYLE_PREFIX = (
    "shape=image;html=1;verticalAlign=top;verticalLabelPosition=bottom;"
    "labelBackgroundColor=default;imageAspect=0;aspect=fixed;image="
)
LIMIT = 6


def words(value: str) -> set[str]:
    return set(re.findall(r"\w+", value.lower(), flags=re.ASCII))


def load_json(url: str, timeout: int):
    with urlopen(url, timeout=timeout) as response:
        return json.load(response)


def stencil_matches(query: str, index: list[dict]) -> list[str]:
    terms = words(query)
    matches = []
    for shape in index:
        if not terms or not terms <= words(shape.get("tags") or ""):
            continue
        style = re.sub(
            r"(^|;)image=(?!https?:|data:)/?",
            r"\1image=https://app.diagrams.net/",
            shape["style"],
        )
        matches.append(f"{shape['title']} {shape['w']}x{shape['h']} {style}")
        if len(matches) == LIMIT:
            break
    return matches


def icon_matches(query: str) -> list[str]:
    try:
        data = load_json(ICON_SEARCH_URL + quote(query, safe=""), timeout=10)
        return [
            f"{image['title']} 48x48 {ICON_STYLE_PREFIX}{image['url']}"
            for image in data["images"]
            if re.fullmatch(r"""https://[^;&"'<>\s]+""", image["url"])
        ]
    except (OSError, KeyError, TypeError, ValueError):
        return []


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queries", nargs="+")
    args = parser.parse_args()
    try:
        index = load_json(INDEX_URL, timeout=30)
        if not isinstance(index, list):
            raise ValueError("Expected a list of stencils")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not load the shape index from {INDEX_URL}: {error}\n")

    for query in args.queries:
        matches = stencil_matches(query, index)
        if len(matches) < LIMIT:
            matches.extend(icon_matches(query))
        print(f"# {query}")
        print("\n".join(matches) or "(no match)")


if __name__ == "__main__":
    main()
