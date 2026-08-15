# The 4-color Rado number of x+y+c=z: a synthesis theorem and a reduction to primes

Drafted 2026-08-11 ~04:30 by an autonomous research session. Status: proposed
result, internally verified, **awaiting human validation** (see §6).

## 0. Setting and notation

R(c) := least N such that every 4-coloring of {1,…,N} contains a monochromatic
solution of x + y + c = z (variables not necessarily distinct), for integer
c ≥ 0. In Adhikari–Boza–Eliahou–Marín–Revuelta–Sanz (Math. Comp. 85 (2016)
2047–2064; "ABEMRS16" below) this is R_2(4,c); in Myers' thesis it is
R_4(x+y+c=z).

## 1. What the literature knows (fragmented across three mutually-unaware sources)

| Source | Contribution | Cites the others? |
|---|---|---|
| Malo 2000 (M.S. thesis, South Dakota State University, full text access-restricted; abstract public) | R(1)=83, R(2)=121, R(3)=161 by exhaustive search; general upper/lower bound theorems; **exactness for all c ≡ 2 (mod 3) and c ≡ 3 (mod 4)** | — |
| Myers 2015 (Ph.D. thesis, Rutgers, under Zeilberger) | Table 4.8: exact R(c) for c ≤ 7 (45, 83, 121, 161, 201, 241, 281, **321**); Conjecture 4.9: R(c)=40c+41 for c ≥ 2; Theorem 4.12: R_r(x+y+c=z) ≥ ((3^r−1)/2)(c+1)+1 for all r, c (lower bound, explicit self-similar coloring); Conjecture 4.11: equality for c large | no Malo |
| ABEMRS16 (Math. Comp., submitted 2014, published 2015/16) | Thm 5.8: exact R(c) for c ≤ 6 (independent of Myers); Cor 5.6: 40c+41 ≤ R(c) ≤ 44c+45 for all c ∈ N; §5.5 poses **"R(c) = 40c+41 for c ≥ 7. Is it true or not?"** as open; c=6 took 6.9 CPU-days in 2015 | no Malo, no Myers |

Consequently ABEMRS16's stated open question (c ≥ 7) was already partially
answered in 2000: Malo's congruence classes contain c = 7 (≡ 3 mod 4) and
c = 8 (≡ 2 mod 3), and Myers' table confirms c = 7 = 321 computationally.
Nobody has published the closure of these fragments.

## 2. Scaling lemma (re-derived here; equivalent machinery evidently in Malo 2000)

**Lemma.** For every number of colors, every c ≥ 0 and every m ≥ 1:
R(mc + m − 1) ≤ m·(R(c) − 1) + 1.

*Proof.* Let c' = mc + m − 1 and N = m(R(c) − 1) + 1. Let Δ' be any
4-coloring of [1, N]. Define Δ(i) = Δ'(mi − (m−1)) for i ∈ [1, R(c)]; this is
well-defined since m·R(c) − (m−1) = N. By definition of R(c), Δ admits a
monochromatic solution x + y + c = z in [1, R(c)]. Put X = mx − (m−1),
Y = my − (m−1), Z = mz − (m−1), all in [1, N]. Then
X + Y + c' = m(x + y) − 2(m−1) + mc + (m−1) = m(x + y + c) − (m−1)
= mz − (m−1) = Z,
and Δ'(X) = Δ'(Y) = Δ'(Z). So every 4-coloring of [1, N] contains a
monochromatic solution of x + y + c' = z, i.e. R(c') ≤ N. ∎

**Sharpness.** If R(c) = 40c + 41, then m(R(c) − 1) + 1 = 40(mc + m − 1) + 41
= 40c' + 41, which meets the universal lower bound R(c') ≥ 40c' + 41
(ABEMRS16 Cor 5.6; equivalently Myers Thm 4.12 with r = 4). Hence equality.

## 3. Synthesis theorem

**Theorem.** R(c) = 40c + 41 for every c ≥ 2 such that c + 1 is divisible by
3, 4, 5, or 7.

*Proof.* Write c + 1 = m(c₀ + 1) with c₀ ∈ {2, 3, 4, 6} the base whose
c₀ + 1 ∈ {3, 4, 5, 7} divides c + 1, and m = (c+1)/(c₀+1) ≥ 1. For m = 1,
c = c₀ is a known exact value (Malo/Myers/ABEMRS16, re-verified here). For
m ≥ 2, c = mc₀ + m − 1, and since R(c₀) = 40c₀ + 41, the Lemma plus
sharpness give R(c) = 40c + 41. ∎

(Bases c₀ = 5, 7 add nothing: 6 | c+1 ⇒ 3 | c+1 and 8 | c+1 ⇒ 4 | c+1.)

**Covered density:** 1 − (2/3)(3/4)(4/5)(6/7) = 23/35 ≈ 65.7% of all c —
Malo's two classes give 50%; the mod-5 and mod-7 classes (enabled by the
c = 4 and c = 6 values first computed in 2015/16) are the new ≈15.7%.

**Smallest exact values that appear to be new to the literature** (not in any
table c ≤ 7, not in Malo's classes):
- R(9) = 401 (10 = 2·5, from base c=4)
- R(13) = 561 (14 = 2·7, from base c=6)
- R(24) = 1001 (25 = 5², from base c=4)
- R(34) = 1401 (35 = 5·7), R(48) = 1961 (49 = 7²), R(54) = 2201 (55 = 5·11)…

## 4. Reduction of the full conjecture to primes

**Corollary.** Conjecture (Myers 4.9 = ABEMRS16 §5.5) — R(c) = 40c + 41 for
all c ≥ 2 — is equivalent to: **R(p − 1) = 40(p − 1) + 41 for every prime
p ≥ 11.**

*Proof.* (⇐) Strong induction on c ≥ 2. If c + 1 is divisible by 3, 4, 5, or
7, the Theorem applies. Otherwise c + 1 = 2^a·q with a ≤ 1 (a ≥ 2 would give
4 | c+1) and q a product of primes ≥ 11, q ≥ 11. If q = p is prime: for
a = 0 this is the assumed prime case; for a = 1, base c₀ = p − 1 < c (exact
by assumption) with m = 2 covers c + 1 = 2p. If q is composite, q = p·s with
p ≥ 11 prime and s ≥ 11, then c₀ = 2^a·s − 1 < c is exact by induction and
m = p ≥ 2 covers c. (⇒) trivial. ∎

So each SAT-resolved prime case p unlocks the entire multiplicative class of
p. The frontier cases in order: c = 10 (p=11), 12 (p=13), 16 (p=17), 18
(p=19), 22 (p=23), 28, 30, … A SAT run for c = 10 (n = 440 SAT ✓ in 67 s;
n = 441 UNSAT attempt in progress) is the first new frontier value.

## 5. Independent verification performed in this session

- Encoding validated against 5 known anchors (R_2(c) = 4c+5 for c ≤ 5,
  R_3(c) = 13c+14 for c ≤ 2, R_4-Schur 45); all SAT certificates checked by a
  standalone verifier sharing no code with the search (`code/verify_coloring.py`;
  156/156 VALID including k=4 certs at n = 82, 120, 160, 200, 440).
- Lower-bound reproductions: 4-colorings of [1, 40c+40] found for c = 1..4
  and c = 10 (certificates in `results/`).
- UNSAT reproductions (CaDiCaL 1.5.3 + color-symmetry breaking): 45 (1.2 s),
  83, 121, 161 (20 s) reproduced; c = 4, 5, 6 running (their 2015 cost:
  2810 s / 9270 s / 6.9 days on SAT-solver March).
- Embedding arithmetic of the Lemma verified computationally: the c = 10
  certificate on [1,440] restricted along i ↦ 11i − 10 is a valid Schur
  (c=0) coloring of [1,40] — as the Lemma's map predicts (PASS).

```diff
- ===== NOT DONE =====
- I DID NOT read Malo's full thesis (access-restricted; abstract only).
- WHAT IT WOULD CHANGE: if Malo's general theorems already cover divisors 5
- and 7 (his abstract claims only the mod-3 and mod-4 classes), the Theorem's
- new classes would already be his and only the prime-reduction Corollary and
- new frontier values would remain novel.
```

```diff
- ===== NOT DONE =====
- I DID NOT complete an exhaustive citation sweep of papers citing Malo,
- Myers, or ABEMRS16 (targeted searches only: no 2016–2026 publication on
- 4-color x+y+c=z surfaced; the active 2025–2026 papers are 2-color or
- 3-color).
- WHAT IT WOULD CHANGE: any such paper could already contain §3–§4, voiding
- the novelty claim; the mathematics would stand but the write-up would
- become a survey remark.
```

```diff
- ===== NOT DONE =====
- I DID NOT produce DRAT proofs for the UNSAT sides; base values c = 4,5,6
- currently rest on ABEMRS16/Myers plus my in-progress reproduction, and
- solver trust.
- WHAT IT WOULD CHANGE: a bug in both 2015-era and 2026 solvers is the only
- failure mode for the base values; DRAT + drat-trim would close it.
```

## 6. Recommendation

1. Human check of the Lemma/Theorem/Corollary proofs (≈1 page of elementary
   arguments; the load-bearing step is the sharpness bookkeeping).
2. Obtain Malo 2000 full text via South Dakota State University interlibrary loan to settle
   attribution precisely.
3. MathSciNet/Scholar citation sweep of the three sources.
4. If clear: a short note ("The 4-colour Rado number of x+y+c=z: known
   fragments, a synthesis, and a reduction to primes") for INTEGERS or
   similar, including the c = 10 frontier value if the UNSAT run completes,
   with DRAT certificates.

## Addendum (04:36) — first prime case resolved: R(10) = 441

CaDiCaL proves UNSAT at n = 441 in 3747 s (`runs/trackA-c10-0405.log`);
the SAT certificate at n = 440 is independently verified. Hence
**R(10) = 441 = 40·10 + 41**: the p = 11 case of the Corollary's prime
reduction, and the first exact value of this family beyond all known
literature (Myers' table stops at c = 7). With base c = 10 the Theorem's
divisor set extends to {3, 4, 5, 7, 11}; in particular **R(21) = 881** is
now also exact (22 = 2·11), and the remaining open cases are c + 1 ∈
{p, products of primes ≥ 13} up to the recursive closure — frontier primes
13, 17, 19, 23, …

Verification level: single solver (CaDiCaL + symmetry breaking) at this
writing; glucose42 independent confirm launched; DRAT logging still owed.
This session's solver stack reproduced every published value c ≤ 6 (and
Myers' c = 7) exactly before being trusted at c = 8, 10.

## Addendum 3 (2026-08-12 harvest) — thirteen primes, machine-checked base

Since Addendum 2, eleven further prime cases fell, all exactly on 40c+41:
R(16)=681, R(18)=761, R(22)=921, R(28)=1161, R(30)=1241, R(36)=1481,
R(40)=1641, R(42)=1721, R(46)=1881, R(58)=2361, R(60)=2441 (p = 17…61;
p=53 in computation at harvest). The Theorem's divisor set is now
{3,4,5,7,11,13,17,19,23,29,31,37,41,43,47,59,61}; the conjecture stands
verified for every 2 ≤ c ≤ 61 except the in-flight c=52, and every larger c
whose successor has a prime factor in that set.

Verification matrix at harvest: every extremal coloring passes the
independent verifier; two-solver UNSAT for 441, 521, 681, 761, 921, 1161,
1241, 1641, 1721; single-solver (kissat) + queued certification for 1481,
1881, 2361, 2441. **Base values c ≤ 7 now carry independent-encoder DRAT
certificates** (second CNF generator, kissat proofs, drat-trim verified —
`results/certification.tsv`); c=8 and search-encoder frontier proofs in
progress. Negative-result and reduction statements unchanged.

## Addendum 2 (morning) — R(10) double-confirmed; R(12) = 521 proven

- R(10) = 441: Glucose42 independently reproduces UNSAT at 441 (2265 s),
  joining CaDiCaL (3747 s). Two-solver status achieved.
- **R(12) = 521 = 40·12 + 41**: SAT at 520 (certificate verified) and UNSAT
  at 521 by both CaDiCaL (1328 s) and Glucose42 (1401 s). Second prime case
  (p = 13) resolved.
- Theorem's divisor set becomes {3, 4, 5, 7, 11, 13}; smallest still-open
  cases: c = 16 (17), 18 (19), 22 (23), 28 (29), 30 (31). Every computed
  value to date (c = 2..8, 10, 12) lies exactly on the 40c + 41 line.

## Addendum 4 (2026-08-13 23:30) — final state: nineteen primes, 28 values, certification complete

The computational program finished. All nineteen primes p = 11..83
resolved (c = p−1 = 10, 12, 16, 18, 22, 28, 30, 36, 40, 42, 46, 52, 58,
60, 66, 70, 72, 78, 82), every one on the line R(c) = 40c+41, zero
deviations. With the bases (R(0)=45, R(1)=83, and c = 2..8 on the line)
this gives 28 exact values and settles every c ≤ 87; by §4 the
conjecture is now open exactly for c where every prime factor of c+1 is
≥ 89 (smallest open case c = 88).

Certification (2026-08-13, audit-verified 28/28): every value carries a
verified coloring at n−1 (independent checker), a drat-trim
machine-checked UNSAT proof at n, and an independent second-encoding
confirmation at n (referee encoder v1 on the bases, aux-ladder encoder
v2 on c=1 and all nineteen primes). The two independently written
encoders agreed on all twenty instances v2 ran. Grinder proofs (16–19 GB
each) were machine-checked then discarded per the verify-once-record-only
policy; CNF SHA-256 prefixes are pinned in `certification.tsv` and every
CNF regenerates deterministically from the encoders.
