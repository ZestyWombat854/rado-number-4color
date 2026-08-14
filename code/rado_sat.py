#!/usr/bin/env python3
"""SAT computation of k-color Rado numbers for x + y + c = z (c >= 0).

Convention: R_k(c) = least n such that EVERY k-coloring of {1..n} contains a
monochromatic solution (x, y, z) with x + y + c = z. Variables need not be
distinct. Known anchors: R_2(c) = 4c+5 (Burr-Loo/Schaal), R_3(c) = 13c+14
(Schaal 1995), R_4(0) = 45 (Schur), R_5(0) = 161 (Heule 2017).

Encoding: v(i,j) <=> integer i has color j. "At least one color" per integer;
at-most-one is deliberately omitted (a multi-colored valid covering restricts
to a valid partition coloring, so satisfiability is unchanged). For every
solution x <= y, z = x+y+c <= n and every color j, forbid all-three-same.
Symmetry breaking: color j+1 may first appear only after color j has appeared.

Usage:
  rado_sat.py check   K C N        one instance; prints SAT/UNSAT (+saves cert if SAT)
  rado_sat.py exact   K C [START]  scan n upward until UNSAT; prints R_k(c); saves cert for R-1
  rado_sat.py confirm K C N        re-check with Glucose42 (independent solver)
Certificates go to ../results/rado-xyc-k{K}-c{C}-n{N}.json
"""
import json
import os
import sys
import time

# Repo note: pysat import is guarded here (the only difference from the
# archived research copy) so that clause generation and DIMACS export work
# without pysat installed. clauses_for() is byte-identical; pysat is needed
# only for the in-process solve modes (the pinned external solver is kissat).
try:
    from pysat.solvers import Cadical153, Glucose42
except ImportError:
    Cadical153 = Glucose42 = None

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")


def clauses_for(k: int, c: int, n: int):
    def v(i, j):
        return (i - 1) * k + j

    cls = []
    for i in range(1, n + 1):
        cls.append([v(i, j) for j in range(1, k + 1)])
    for x in range(1, n + 1):
        for y in range(x, n + 1):
            z = x + y + c
            if z > n:
                break
            for j in range(1, k + 1):
                lits = {-v(x, j), -v(y, j), -v(z, j)}
                cls.append(sorted(lits))
    for j in range(1, k):
        for i in range(1, n + 1):
            cls.append([-v(i, j + 1)] + [v(t, j) for t in range(1, i)])
    return cls


def solve(k: int, c: int, n: int, solver_cls=Cadical153):
    t0 = time.time()
    with solver_cls(bootstrap_with=clauses_for(k, c, n)) as s:
        sat = s.solve()
        model = s.get_model() if sat else None
    dt = time.time() - t0
    coloring = None
    if sat:
        pos = {l for l in model if l > 0}
        coloring = []
        for i in range(1, n + 1):
            for j in range(1, k + 1):
                if (i - 1) * k + j in pos:
                    coloring.append(j)
                    break
    return sat, coloring, dt


def save_cert(k, c, n, coloring):
    os.makedirs(RESULTS, exist_ok=True)
    path = os.path.join(RESULTS, f"rado-xyc-k{k}-c{c}-n{n}.json")
    with open(path, "w") as f:
        json.dump(
            {"equation": "x+y+c=z", "k": k, "c": c, "n": n, "coloring": coloring},
            f,
        )
    return path


def main():
    mode, k, c = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if mode == "check":
        n = int(sys.argv[4])
        sat, coloring, dt = solve(k, c, n)
        print(f"k={k} c={c} n={n}: {'SAT' if sat else 'UNSAT'} ({dt:.1f}s)")
        if sat:
            print("cert:", save_cert(k, c, n, coloring))
    elif mode == "exact":
        n = int(sys.argv[4]) if len(sys.argv) > 4 else max(1, k * c)
        last_cert = None
        while True:
            sat, coloring, dt = solve(k, c, n)
            print(f"  n={n}: {'SAT' if sat else 'UNSAT'} ({dt:.1f}s)", flush=True)
            if not sat:
                print(f"RESULT R_{k}(x+y+{c}=z) = {n}")
                if last_cert:
                    print("cert for n-1:", last_cert)
                break
            last_cert = save_cert(k, c, n, coloring)
            n += 1
    elif mode == "confirm":
        n = int(sys.argv[4])
        sat, _, dt = solve(k, c, n, solver_cls=Glucose42)
        print(f"[glucose42] k={k} c={c} n={n}: {'SAT' if sat else 'UNSAT'} ({dt:.1f}s)")
    else:
        sys.exit("unknown mode")


if __name__ == "__main__":
    main()
