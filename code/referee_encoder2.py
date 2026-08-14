#!/usr/bin/env python3
"""Referee encoder v2 — independent encoding WITH independently-derived
symmetry breaking, sized for the large instances (the maintainer's
second-route standard: same conclusion from a different encoding).

Independent choices vs the search encoder (rado_sat.py):
- COLOR-MAJOR variables: var(i,j) = (j-1)*n + i  (search is integer-major).
- z-first clause iteration (search iterates (x,y) pairs).
- Symmetry breaking via auxiliary "used" variables rather than the search
  encoder's direct big-disjunction chain: u(i,j) <=> color j appears in
  [1..i], with ladder clauses; constraint: u(i,j+1) -> u(i-1,j) for i >= 2,
  plus var(1,1) and (for j >= 2) not var(1,j).
  Soundness: colors are interchangeable, so any valid coloring can be
  permuted so that first occurrences are in color order; these constraints
  admit exactly such representatives. u-variables are definitional
  (equivalence both directions), adding no constraint beyond the ordering.

Usage: referee_encoder2.py C N out.cnf
"""
import sys

K = 4


def main():
    c, n, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]

    def var(i, j):
        return (j - 1) * n + i

    def u(i, j):
        return K * n + (j - 1) * n + i

    cls = []
    cls.append([var(1, 1)])
    for j in range(2, K + 1):
        cls.append([-var(1, j)])
    for i in range(1, n + 1):
        cls.append([var(i, j) for j in range(1, K + 1)])
    for z in range(c + 2, n + 1):
        s = z - c
        for x in range(1, s // 2 + 1):
            y = s - x
            for j in range(1, K + 1):
                cls.append(sorted({-var(x, j), -var(y, j), -var(z, j)}))
    # u(i,j) definition: u(i,j) <-> var(i,j) or u(i-1,j)
    for j in range(1, K + 1):
        cls.append([-u(1, j), var(1, j)])
        cls.append([u(1, j), -var(1, j)])
        for i in range(2, n + 1):
            cls.append([-u(i, j), var(i, j), u(i - 1, j)])
            cls.append([u(i, j), -var(i, j)])
            cls.append([u(i, j), -u(i - 1, j)])
    # ordering: color j+1 used by position i implies color j used by i-1
    for j in range(1, K):
        for i in range(2, n + 1):
            cls.append([-u(i, j + 1), u(i - 1, j)])
    nv = 2 * K * n
    with open(out, "w") as f:
        f.write(f"p cnf {nv} {len(cls)}\n")
        for cl in cls:
            f.write(" ".join(map(str, cl)) + " 0\n")
    print(f"referee2 cnf: {out} ({nv} vars, {len(cls)} clauses)")


if __name__ == "__main__":
    sys.exit(0 if main() is None else 0)
