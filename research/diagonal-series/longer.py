"""Check the two extra Laurent forms for a single partial diagonal."""

from pathlib import Path

from series import bounds, branches, check_order
from verify import extend, height


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    data = Path(__file__).with_suffix(".txt").read_text(encoding="ascii")
    last = 29
    for block in data.strip().split("\n\n"):
        header, *rows = block.splitlines()
        lo, hi, order = map(int, header.split())
        assert lo == last < hi and order > 0
        half = [tuple(map(int, row.split())) for row in rows]
        form = extend(half)
        assert sum(d for i, j, t, d in form if t == 0) % 2 == 1
        assert height(form) < 10**(8*order)
        series = branches(*bounds([form], lo, hi, order))
        check_order(form, lo, hi, order, series)
        print("Interval, order, representatives, height digits", lo, hi, order,
              len(half), len(str(height(form))))
        last = hi
    assert last >= 59


if __name__ == "__main__":
    main()
