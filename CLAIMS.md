# Claim-by-claim audit — README against this repository

Per the AlphaEvolve/kissing19 bundle convention: every factual claim in
the README mapped to the file that proves it. Process claims that no
artifact can prove are flagged as such rather than silently treated as
proven.

| # | Claim (README) | Backed by | Notes |
|---|---|---|---|
| 1 | R(0)=45, R(1)=83, R(c)=40c+41 for 2<=c<=8 and c=p-1, p=11..83 (28 values) | `results/rado-xyc-k4-c*-n*.json` (28 files, lower bounds) + `results/certification.tsv` (upper bounds) | Re-run: quickstart command 1; every c has a coloring at n-1 and an UNSAT verdict at n. |
| 2 | Zero deviations from 40c+41 (c>=2) | Same rows | n in every row equals 40c+41 for c>=2; 45 and 83 for the two off-line bases. |
| 3 | Scaling lemma R(mc+m-1) <= m(R(c)-1)+1 | `results/synthesis-theorem.md` §2 (proof) + `code/check_scaling_lemma.py` (mechanical check) | 33/33 restriction checks over this corpus. The research archive's count was 34/34; the extra pair came from a non-maximal duplicate certificate (c=52, n=2080) excluded from this repo as redundant. |
| 4 | Conjecture holds whenever c+1 has a prime factor <= 83; open exactly when all prime factors >= 89 | `results/synthesis-theorem.md` §3-§4 + Addendum 4 | Propagation of rows in claim 1 through the lemma. |
| 5 | Every value: verified coloring at n-1 | quickstart command 1 output (28x VALID) | Checker shares no code with the search (`code/verify_coloring.py`, 42 lines, stdlib). |
| 6 | Every value: drat-trim machine-checked UNSAT proof at n | `results/certification.tsv` rows `drat-trim-VERIFIED` | Proof SHA-256 prefixes pinned where proofs were retained; `record-only` rows (c=52,58,72) had 16-19 GB proofs checked then discarded. |
| 7 | Every value: independent second-encoding confirmation | `certification.tsv` rows `referee-UNSAT` (c=0,2..8) and `referee2-UNSAT` (c=1 + nineteen primes) | 8 + 20 rows; encoders agreed on all instances both ran. |
| 8 | 28/28 certification audit | Recomputable from `certification.tsv` + certificate files | The audit script is 25 lines: for each claimed c, check coloring at n-1, a drat-verified row at n, and a second-encoding row at n. |
| 9 | CNF hashes regenerate deterministically | The three quickstart hash demos | Expected prefixes printed inline; full-corpus regeneration is minutes (small n) to ~10 min (n=3321 writes ~250 MB). |
| 10 | Solve times seconds-to-hours, high variance | `certification.tsv` column 6 | Range across rows: 7s (c=1) to 23252s (c=82 with proof logging); 11455s worst without (c=60). |
| 11 | ABEMRS16 left c >= 7 open; Myers conjectured the line | `results/synthesis-theorem.md` §1 (quotes + citations) | Primary sources cited there; not rehosted. |
| 12 | "Two encoding routes written independently of each other" | Process claim — not provable from artifacts | Flagged per convention: supported by code inspection (different variable layout, clause order, symmetry breaking) but independence of authorship is a process fact. |
| 13 | Equivalent scaling machinery in Malo 2000 (mod-3/mod-4 classes) | `results/synthesis-theorem.md` §2 note | Malo's full text is access-restricted; attribution rests on his abstract and is hedged accordingly everywhere it appears. |
