"""Replay the remaining height proof inside the pinned stage-two lake env.

Run only on a fresh scratch checkout, or resume the same unmodified run.
See README.md for the prerequisites. No .olean files are downloaded here.
"""
import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import subprocess

from partition import main as partition


HERE = Path(__file__).resolve().parent
SUBDIR = Path("MSS/Tracks/Finiteness")
IMPORT = re.compile(r"^import ([\w.]+)$", re.MULTILINE)
PREFIX = "MSS.Tracks.Finiteness."
REVISION = "5096afc1b46c1eb26b5489617e1581ce94b22da0"


def log(*args):
    print(datetime.now(timezone.utc).isoformat(timespec="seconds"), *args, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", action="store_true", help="only list missing modules")
    parser.add_argument("--out", type=Path, required=True,
                        help="directory containing GridBound.olean")
    parser.add_argument("targets", nargs="*", default=["GlobalSlices"],
                        help="module names, e.g. CarlsonResRun08 or AllSlices")
    options = parser.parse_args()
    stage = Path.cwd()
    if stage.parts[-3:] != ("paper", "finiteness_unconditional", "stage2_pkg"):
        parser.error("run in the stage-two package under lake env")
    root = stage.parents[2]
    version = subprocess.check_output(["git", "-C", root, "rev-parse", "HEAD"], text=True)
    if version.strip() != REVISION:
        parser.error("unexpected mss-finiteness-lean revision")
    out = options.out.resolve()
    generated = root.parent / "proof-partition"
    upstream = root / ".lake/build/lib/lean" / SUBDIR
    if not options.plan:
        partition(root, generated)
        out.mkdir(parents=True, exist_ok=True)
    steps = []
    visited = set()

    def visit(name):
        if name in visited:
            return
        if not re.fullmatch(r"\w+", name):
            parser.error(f"unexpected module name {name!r}")
        visited.add(name)
        if (HERE / f"{name}.lean").is_file():
            tree, destination = HERE, out / f"{name}.olean"
            source = tree / f"{name}.lean"
        else:
            rel = SUBDIR / f"{name}.lean"
            tree = generated if (generated / rel).is_file() else root
            destination = upstream / f"{name}.olean"
            source = tree / rel
        if destination.is_file():
            return
        for dep in IMPORT.findall(source.read_text()):
            if dep.startswith(PREFIX) and "." not in dep.removeprefix(PREFIX):
                visit(dep.removeprefix(PREFIX))
            elif (HERE / f"{dep}.lean").is_file():
                visit(dep)
            elif dep == "GridBound" and not (out / "GridBound.olean").is_file():
                parser.error("compile the parent argument first")
        steps.append((name, tree, source, destination))

    for name in options.targets:
        visit(name)
    log(len(steps), "missing modules", ", ".join(step[0] for step in steps))
    if options.plan:
        return
    os.environ["LEAN_PATH"] += os.pathsep + str(out)
    os.environ["LEAN_NUM_THREADS"] = "1"
    for name, tree, source, destination in steps:
        log("start", name)
        subprocess.run(["lean", "-DElab.async=false", "-R", tree,
                        "-o", destination, source], check=True)
        log("built", name)


if __name__ == "__main__":
    main()
