# Draw.io tooling

Install Draw.io Desktop with a CLI that supports `--embed-diagram`. Check
`drawio --help`. The exporter looks for `drawio` or `draw.io` on PATH.
Use `--drawio` for an explicit executable, such as
`/Applications/draw.io.app/Contents/MacOS/draw.io` on macOS or the installed
`draw.io.exe` on Windows. Use a display or run under `xvfb-run -a` on
headless Linux. When the CLI is unavailable, report the missing dependency.

In a temporary working directory, author `<diagram-id>.drawio` and run the
exporter with a staged destination:

```bash
python3 scripts/export_svg.py /tmp/work/example.drawio /tmp/work/example.drawio.svg
```

The exporter runs Draw.io Desktop with embedded diagram data and fixed dark
appearance. It validates the SVG and its editable model before replacing the
specified output. Inspect and reopen the staged SVG in Draw.io before moving it
into the repository. Discard temporary files when done.

## Shape lookup

```bash
python3 scripts/find_shapes.py "aws4 lambda" "github"
```

The lookup needs network access. Include a library tag such as `aws4` or
`azure2` to narrow stencil results. Use the returned style unchanged for the
icon cell. Apply the diagram palette to the surrounding boxes and labels.

## Upstream

The two XML references are copied verbatim from
[jgraph/drawio-mcp](https://github.com/jgraph/drawio-mcp/tree/343eb86d3b5639ee9c37a9ce9dc63feec1797b28/shared).
The Python shape lookup modifies the
[upstream lookup shared by Claude Code and Codex](https://github.com/jgraph/drawio-mcp/blob/343eb86d3b5639ee9c37a9ce9dc63feec1797b28/plugins/codex/drawio/skills/drawio/scripts/find-shapes.js).
See [Apache 2.0 license](../LICENSE).
