#!/usr/bin/env python3
"""Independent referee encoder for the 4-color x+y+c=z avoidance instance.

Written independently of rado_sat.py / export_dimacs.py for the two-encoder
referee protocol: if both encoders' instances yield the same verdict under a
DRAT-checked solver, an encoding bug would have to be present in two
independently written generators simultaneously.

Deliberate differences from the search encoder:
- Variable layout is COLOR-MAJOR: var(i, j) = (j-1)*n + i for integer
  i in 1..n, color j in 1..4 (search encoder is integer-major).
- Clause construction iterates over z first (z = x+y+c decomposed), not
  over (x, y) pairs.
- No color-order symmetry breaking chain; only the single sound unit clause
  fixing integer 1 to color 1 (justified by color permutability alone).

Usage: referee_encoder.py C N out.cnf   -> instance for {1..N}, 4 colors
"""
import sys

K = 4


def main():
    c, n, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]

    def var(i, j):
        return (j - 1) * n + i

    clauses = []
    clauses.append([var(1, 1)])
    for i in range(1, n + 1):
        clauses.append([var(i, j) for j in range(1, K + 1)])
    for z in range(c + 2, n + 1):
        s = z - c
        for x in range(1, s // 2 + 1):
            y = s - x
            for j in range(1, K + 1):
                cl = sorted({-var(x, j), -var(y, j), -var(z, j)})
                clauses.append(cl)
    with open(out, "w") as f:
        f.write(f"p cnf {n * K} {len(clauses)}\n")
        for cl in clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")
    print(f"referee cnf: {out} ({n * K} vars, {len(clauses)} clauses)")


if __name__ == "__main__":
    main()
