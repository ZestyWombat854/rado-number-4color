#!/usr/bin/env python3
"""Independent verifier for coloring certificates (shares no code with the search).

Reads a certificate JSON {"equation": "x+y+c=z", "k", "c", "n", "coloring"} and
exhaustively checks that no monochromatic (x, y, z) with x + y + c = z exists
within {1..n}. Exit code 0 = certificate valid.
"""
import json
import sys


def main(path: str) -> int:
    with open(path) as f:
        cert = json.load(f)
    assert cert["equation"] == "x+y+c=z"
    n, c, k = cert["n"], cert["c"], cert["k"]
    col = cert["coloring"]
    if len(col) != n:
        print(f"BAD: coloring length {len(col)} != n {n}")
        return 1
    if not all(1 <= cc <= k for cc in col):
        print("BAD: color out of range")
        return 1
    bad = 0
    for x in range(1, n + 1):
        for y in range(x, n + 1):
            z = x + y + c
            if z > n:
                break
            if col[x - 1] == col[y - 1] == col[z - 1]:
                print(f"BAD: mono solution {x}+{y}+{c}={z} in color {col[x-1]}")
                bad += 1
                if bad > 5:
                    return 1
    if bad:
        return 1
    print(f"VALID: k={k} c={c} n={n} — no monochromatic solution of x+y+{c}=z")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
