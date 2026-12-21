from __future__ import annotations

import argparse
from pathlib import Path


class CliOptions(argparse.Namespace):
    max_executions: int | None
    agent: str
    prompt: str
    log_dir: Path
