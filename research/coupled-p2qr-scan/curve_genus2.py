#!/usr/bin/env python3
"""Run the same projection-specific calculation eliminating t2 instead of t3."""

from curve_genus import main
from torus_curve import T2


if __name__ == "__main__":
    raise SystemExit(main(T2))
