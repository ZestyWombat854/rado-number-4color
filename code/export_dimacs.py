#!/usr/bin/env python3
"""Export the k-color x+y+c=z avoidance instance to DIMACS CNF, for use with
standalone solvers (kissat etc.). Same clause generator as rado_sat.py.

Usage: export_dimacs.py K C N OUT.cnf
"""
import sys

from rado_sat import clauses_for


def main():
    k, c, n, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    cls = clauses_for(k, c, n)
    nvars = n * k
    with open(out, "w") as f:
        f.write(f"p cnf {nvars} {len(cls)}\n")
        for cl in cls:
            f.write(" ".join(map(str, cl)) + " 0\n")
    print(f"wrote {out}: {nvars} vars, {len(cls)} clauses")


if __name__ == "__main__":
    main()
