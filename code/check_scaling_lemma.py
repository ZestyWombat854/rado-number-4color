#!/usr/bin/env python3
"""Mechanical check of the scaling lemma's embedding against stored certificates.

The lemma's map: a valid coloring Δ' of [1, N] for constant c' = mc + (m-1)
restricts along i ↦ m·i − (m−1) to a valid coloring of [1, floor((N+m-1)/m)]
for constant c. For every stored certificate (c', n') and every admissible
factorization c'+1 = m(c+1) with m ≥ 2, this script performs the restriction
and re-verifies the smaller coloring directly against x+y+c=z. Any FAIL would
falsify the lemma's arithmetic (or a certificate).

Usage: check_scaling_lemma.py [results_dir]   (default: ../results)
"""
import json
import os
import re
import sys


def valid(coloring, c):
    n = len(coloring)
    for x in range(1, n + 1):
        for y in range(x, n + 1):
            z = x + y + c
            if z > n:
                break
            if coloring[x - 1] == coloring[y - 1] == coloring[z - 1]:
                return False
    return True


def main():
    rdir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "results")
    certs = {}
    for f in os.listdir(rdir):
        m = re.match(r"rado-xyc-k4-c(\d+)-n(\d+)\.json$", f)
        if m:
            cc, nn = int(m.group(1)), int(m.group(2))
            certs[(cc, nn)] = f
    checks = ok = 0
    for (cp, npr), fname in sorted(certs.items()):
        col = json.load(open(os.path.join(rdir, fname)))["coloring"]
        target = cp + 1
        for m in range(2, target + 1):
            if target % m:
                continue
            c = target // m - 1
            if c < 0:
                continue
            k = (npr + m - 1) // m
            sub = [col[m * i - (m - 1) - 1] for i in range(1, k + 1)]
            checks += 1
            if valid(sub, c):
                ok += 1
                print(f"PASS c'={cp} n'={npr} --(m={m})--> c={c} n={k}")
            else:
                print(f"FAIL c'={cp} n'={npr} --(m={m})--> c={c} n={k}  <-- LEMMA/CERT CONTRADICTION")
    print(f"\n{ok}/{checks} restriction checks passed")
    return 0 if ok == checks else 1


if __name__ == "__main__":
    sys.exit(main())
