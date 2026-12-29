"""Write smaller Lean checks into a scratch tree, leaving the inputs untouched.

The declarations are adapted from CarlsonUnitData, CarlsonMirrorData
and CarlsonResRun* by Antoine Lavault, copyright 2026, MIT license.
See ../LICENSE-Lavault. Every exported statement is copied from upstream.
"""
from pathlib import Path
import re
import sys


def split_forms(text):
    """Prove the two universal checks separately on each of the nine forms."""
    def split(match):
        name, check = match[1], match[2]
        witnesses = [
            f"private theorem {name}_{i} : {check} {i} = true := by decide +kernel"
            for i in range(9)
        ]
        statement = match[0].removesuffix(" decide +kernel")
        cases = [f"  · exact {name}_{i}" for i in range(9)]
        return "\n".join([*witnesses, "", statement, "  intro i", "  fin_cases i", *cases])

    pattern = (r"^theorem ((?:mirror|unit)Check_(?:one|neg)) : ∀ i, "
               r"(\S+ (?:1|\(-1\))) i = true := by decide \+kernel$")
    new, count = re.subn(pattern, split, text, flags=re.MULTILINE)
    if count != 2:
        raise ValueError("Unexpected form declarations")
    return new


def split_run(text):
    """Use at most eight samples per reduction, then apply good_run."""
    match = re.search(
        r"^theorem run\d\d \(x : ℕ\) \(ha : (\d+) ≤ x\) \(hb : x < (\d+)\) : Good x := by$",
        text, re.MULTILINE,
    )
    if not match:
        raise ValueError("Unexpected sample declaration")
    lo, hi = map(int, match.groups())
    steps = list(range(lo, hi, 8))
    header = text.split("private theorem c0 :")[0]
    lines = [header.rstrip(), ""]
    for x in steps:
        n = min(hi - x, 8)
        lines.append(f"private theorem c{x} : chunkOK kcZ0 kcZ1 kcZ2 {x} {n} = true "
                     ":= by decide +kernel")
    lines.extend(["", "set_option maxHeartbeats 0 in", match[0]])

    def cases(xs, margin):
        if len(xs) == 1:
            x = xs[0]
            n = min(hi - x, 8)
            lines.append(f"{margin}exact good_run {x} {n} (by norm_num) (by norm_num) "
                         f"c{x} x (by omega) (by omega)")
            return
        i = len(xs) // 2
        lines.append(f"{margin}by_cases h{xs[i]} : x < {xs[i]}")
        lines.append(margin + "·")
        cases(xs[:i], margin + "  ")
        cases(xs[i:], margin)

    cases(steps, "  ")
    lines.extend(["", "end MSSFiniteness.Carlson.Pencil.Res", ""])
    return "\n".join(lines)


def main(source, destination):
    folder = Path("MSS/Tracks/Finiteness")
    src, dest = source / folder, destination / folder
    if src.resolve() == dest.resolve():
        raise ValueError("Use a separate scratch directory")
    dest.mkdir(parents=True, exist_ok=True)
    for name in ("CarlsonUnitData", "CarlsonMirrorData"):
        filename = name + ".lean"
        (dest / filename).write_text(split_forms((src / filename).read_text()))
    for index in range(12):
        filename = f"CarlsonResRun{index:02}.lean"
        (dest / filename).write_text(split_run((src / filename).read_text()))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 partition.py mss_source scratch_directory")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
