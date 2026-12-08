# Erdős distinct subset sums: upper bounds for OEIS A276661 (n = 21..30)

A set A of positive integers is **sum-distinct** if all 2^|A| of its subset sums are pairwise
distinct. M(n) = [A276661](https://oeis.org/A276661)(n) is the least possible max(A) over
n-element sum-distinct sets.

**No prize:** this concerns [Erdős problem #1](https://www.erdosproblems.com/1), which was already
**disproved (Lean)**, so the prize for it is not claimable. These are computational upper-bound
contributions to OEIS A276661 only.

## Result: lift chain, n = 21..30

Construction: from a sum-distinct set S build T = {c} ∪ {c + s : s ∈ S}, choosing the smallest c ∈ S
that keeps T sum-distinct (checked exactly). Seed: Sharp's S_20.

| n | our max(T) | Conway–Guy (A005318) | beats Conway–Guy by | max / 2^n |
|---|---:|---:|---:|---:|
| 21 | 508,979 | 530,356 | 4.03% | 0.24270 |
| 22 | 1,009,243 | 1,051,905 | 4.06% | 0.24062 |
| 23 | 2,001,390 | 2,095,003 | 4.47% | 0.23858 |
| 24 | 3,969,216 | 4,172,701 | 4.88% | 0.23658 |
| 25 | 7,872,514 | 8,311,101 | 5.28% | 0.23462 |
| 26 | 15,679,110 | 16,554,194 | 5.29% | 0.23364 |
| 27 | 31,228,703 | 32,973,536 | 5.29% | 0.23267 |
| 28 | 62,200,691 | 65,679,652 | 5.30% | 0.23172 |
| 29 | 123,892,403 | 130,828,948 | 5.30% | 0.23077 |
| 30 | 246,775,563 | 261,127,540 | 5.50% | 0.22983 |

Witnesses are in [`lift_chain_21_30.json`](lift_chain_21_30.json). Details and tooling certificates
(Conway–Guy reproduced through n = 17, exhaustive M(n) reproduced A276661 for n = 1..8, published
witnesses verified) are in [`RESULTS.md`](RESULTS.md).

## Re-verify the witnesses

```bash
python3 -c "from dss import *; import json; d=json.load(open('lift_chain_21_30.json')); print({k:is_sum_distinct(v) for k,v in d.items()})"
```

Verification uses an exact Python-bigint bitset (`dss.is_sum_distinct`). Checking the larger n
(around 28–30) can take a while and a few GB of memory.

## Files

| File | Purpose |
|---|---|
| `dss.py` | Core library: exact sum-distinct check |
| `exhaustive.py` | Exhaustive search reproducing A276661 for small n |
| `lift.py` | Lift construction used to build the chain |
| `records.py` | Comparison against Conway–Guy and published records |
| `lift_chain_21_30.json` | Witness sets for n = 21..30 |
| `RESULTS.md` | Results write-up |

## NOT claimed

- Optimality: M(n) could be smaller than our max(T).
- Novelty against any unpublished work.
- Any Erdős prize.
