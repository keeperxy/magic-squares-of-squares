"""Verify the single-diagonal form on the full interval [59, 82]. Python 3.9+."""

from pathlib import Path

from series import bounds, branches, check_order
from verify import extend, height


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    data = Path(__file__).with_suffix(".txt").read_text(encoding="ascii")
    header, *rows = data.splitlines()
    lo, hi, order = map(int, header.split())
    assert (lo, hi, order) == (59, 82, 31)
    half = [tuple(map(int, row.split())) for row in rows]
    form = extend(half)
    assert sum(d for i, j, t, d in form if t == 0) % 2 == 1
    bound = height(form)
    assert bound < 10**(8*order)
    series = branches(*bounds([form], lo, hi, order))
    check_order(form, lo, hi, order, series)
    print("Interval, order, representatives, height digits", lo, hi, order,
          len(half), len(str(bound)))


if __name__ == "__main__":
    main()
