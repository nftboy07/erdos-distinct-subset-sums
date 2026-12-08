# Erdős #1 / A276661 side results (NO prize — problem already disproved)

Status of Erdős problem #1: **disproved (Lean)** as of 2026-09-03 (problems.yaml).
The Combinatorics Foundation prize is therefore not claimable. These results are still
valid computational contributions to OEIS A276661 (upper bounds).

## Tooling certificate
- Conway–Guy sequence A005318 reproduced exactly through n=17.
- Exact bitset verifier (`dss.is_sum_distinct`) cross-checked vs brute force: 0/20000 mismatches.
- Exhaustive M(n) reproduced A276661 for n=1..8 exactly (witnesses match OEIS).
- Verified published witnesses: OEIS optima n≤10, Popov n=12,13, Sharp n=14..20 — all sum-distinct.

## NEW upper bounds via verified lift chain (seed = Sharp S_20)
Construction: T = {c} ∪ {c+s : s∈S} with smallest c∈S making T sum-distinct (exact check).

| n | our max(T) | Conway–Guy | beats CG by | ratio max/2^n |
|---|------------|------------|-------------|---------------|
| 21 | 508979 | 530356 | 4.03% | 0.24270 |
| 22 | 1009243 | 1051905 | 4.06% | 0.24062 |
| 23 | 2001390 | 2095003 | 4.47% | 0.23858 |
| 24 | 3969216 | 4172701 | 4.88% | 0.23658 |
| 25 | 7872514 | 8311101 | 5.28% | 0.23462 |
| 26 | 15679110 | 16554194 | 5.29% | 0.23364 |
| 27 | 31228703 | 32973536 | 5.29% | 0.23267 |
| 28 | 62200691 | 65679652 | 5.30% | 0.23172 |
| 29 | 123892403 | 130828948 | 5.30% | 0.23077 |
| 30 | 246775563 | 261127540 | 5.50% | 0.22983 |

Witnesses: `lift_chain_21_30.json`. Re-verify: `python -c "from dss import *; import json; d=json.load(open('lift_chain_21_30.json'));
print({k:is_sum_distinct(v) for k,v in d.items()})"`

**Proven (computed):** these are valid sum-distinct sets, hence A276661(n) ≤ our max.
**Not claimed:** optimality (M(n) could be smaller); novelty vs any unpublished work.
