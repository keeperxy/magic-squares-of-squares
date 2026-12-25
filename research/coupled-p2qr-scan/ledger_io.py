"""Publish complete JSON checkpoints for resumable runs."""

import json
import tempfile
from pathlib import Path


def save_ledger(path: Path, ledger: dict) -> None:
    # Keep the previous checkpoint readable until writing and closing
    # the new file have succeeded. The rename must stay on one filesystem.
    with tempfile.TemporaryDirectory(dir=path.parent) as directory:
        pending = Path(directory) / path.name
        pending.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
        if path.exists():
            pending.chmod(path.stat().st_mode & 0o777)
        pending.replace(path)
