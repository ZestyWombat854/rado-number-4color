# The 4-color Rado number of x+y+c=z: R(c) = 40c+41 for all c <= 87

Evidence repository for 28 exact values of the 4-color Rado number
R(c) := R_2(4,c) of the equation x+y+c=z — the least n such that every
4-coloring of {1,...,n} contains a monochromatic solution. Results:

- R(0) = 45 (Schur), R(1) = 83, and R(c) = 40c+41 for every 2 <= c <= 8
  and for c = p-1 at all nineteen primes p = 11..83 — zero deviations
  from the conjectured line of Adhikari-Boza-Eliahou-Marin-Revuelta-Sanz
  (Math. Comp. 85 (2016), open there for c >= 7) and Myers.
- A scaling lemma R(mc+m-1) <= m(R(c)-1)+1 that propagates each value to
  its full multiplicative class, so the conjecture now holds for every
  c >= 2 such that c+1 has at least one prime factor <= 83, and is open
  exactly when every prime factor of c+1 is >= 89 (smallest open: c=88).
- Full statement, proofs, and history: `results/synthesis-theorem.md`.

## Verify the mathematics in under a minute

Python 3, no dependencies. From the repository root:

```
# 1. Every claimed value's lower bound: verify all 28 coloring
#    certificates (independent checker, shares no code with the search).
#    ~2 seconds total; expect 28 lines of "VALID".
for f in results/rado-xyc-k4-*.json; do python3 code/verify_coloring.py $f; done

# 2. The scaling lemma, mechanically: restrict every certificate along
#    every admissible embedding. <1 second; expect "33/33 restriction
#    checks passed".
python3 code/check_scaling_lemma.py results
```

## Verify the upper-bound bookkeeping (hashes)

Every UNSAT verdict in `results/certification.tsv` pins the SHA-256
prefix of the exact CNF that was solved. All three encoders are
deterministic — anyone can regenerate any CNF and check its hash.
One example per encoder class (~5 seconds each):

```
python3 code/referee_encoder.py 0 45 /tmp/a.cnf  && shasum -a 256 /tmp/a.cnf   # 351dae8c7f0148c2
python3 code/export_dimacs.py 4 10 441 /tmp/b.cnf && shasum -a 256 /tmp/b.cnf  # 1bad69bd9d8b55bf
python3 code/referee_encoder2.py 1 83 /tmp/c.cnf && shasum -a 256 /tmp/c.cnf   # cfbca991d8f20dd7
```

Re-solving a CNF (`kissat <file>`; expect exit 20 = UNSAT) reproduces
any verdict; instances range from seconds (bases) to ~3 CPU-hours
(c=60) with high variance.

## What each value carries (audited 28/28)

1. A verified coloring of {1..n-1} — the lower-bound certificate,
   checked by `code/verify_coloring.py` (exhaustive, exact integers).
2. A machine-checked UNSAT proof at n — kissat DRAT proof verified by
   drat-trim; verdict + CNF/proof hashes in `certification.tsv`. The
   three largest proofs (16-19 GB, c = 52, 58, 72) were checked then
   discarded (rows marked `record-only`); their CNFs regenerate from
   the pinned hashes above.
3. An independent second-encoding confirmation at n — a second SAT
   encoder written independently of the first (different variable
   layout, different clause order, independently derived symmetry
   breaking: `referee_encoder.py` for the bases, `referee_encoder2.py`
   for c=1 and all nineteen primes). The two encoders agreed on every
   instance both ran. This is the guard against "solving the wrong
   formula correctly" — solver error is covered by DRAT, encoding
   error only by encoder diversity.

## Layout

```
results/
  synthesis-theorem.md        Statement, proofs, reduction to primes, history
  certification.tsv           One row per verdict: date, c, n, route,
                              verdict, solve seconds, cnf/proof SHA-256 prefixes
  ledger.tsv                  Frontier solve record (date, R(c), n, solver, verdict, seconds)
  rado-xyc-k4-c*-n*.json      28 coloring certificates {equation, k, c, n, coloring}
code/
  rado_sat.py                 Search encoder + clause generator (clauses_for)
  export_dimacs.py            DIMACS export of the search encoding
  referee_encoder.py          Independent encoder v1 (bases)
  referee_encoder2.py         Independent encoder v2, aux-ladder symmetry (primes)
  verify_coloring.py          Independent certificate checker (stdlib, no shared code)
  check_scaling_lemma.py      Mechanical validation of the scaling lemma
```

`synthesis-theorem.md` is the research document of record; its
occasional pointers to `runs/` and `sources/` refer to the (private)
research notebook archive — every machine-checkable artifact it relies
on is in this repository.

## Status, authorship, and identity

- Values computed and verified 2026-08-11..13; certification audit
  28/28 on 2026-08-13.
- AI assistance: encoders, checkers, and the synthesis writeup were
  produced by Claude (Anthropic) agents; the two encoding routes were
  written independently of each other. Disclosed here and in the posted
  entry.
- Pseudonymity: published under ZestyWombat854.
- No human peer review of this work has occurred.
