"""
Exhaustive search for M(n) = A276661(n): least k admitting an n-element
sum-distinct subset of {1..k} with k in the set.
DFS picks elements in decreasing order; bitset 'reach' tracks subset sums;
prune on collision. Necessary condition used for pruning: the j smallest
elements of a sum-distinct set have 2^j distinct subset sums in [0,total],
so they sum to >= 2^j - 1; with each < c they total <= j*(c-1) roughly.
Returns (k, witness_set).
"""
import sys, time
from dss import is_sum_distinct

def search_with_max(n, k):
    best = None
    chosen = [k]
    def dfs(reach, last, remaining):
        nonlocal best
        if best is not None:
            return
        if remaining == 0:
            best = list(chosen); return
        # need 'remaining' more distinct values < last
        for c in range(last - 1, 0, -1):
            # prune: remaining values all <= c; their max total
            j = remaining
            maxtot = c * j - j * (j - 1) // 2
            if maxtot < (1 << j) - 1:
                break  # smaller c only worse
            if reach & (reach << c):
                continue
            chosen.append(c)
            dfs(reach | (reach << c), c, remaining - 1)
            chosen.pop()
            if best is not None:
                return
    dfs(1 | (1 << k), k, n - 1)
    return best

def M(n, start=1):
    k = max(start, 1)
    while True:
        w = search_with_max(n, k)
        if w is not None:
            return k, w
        k += 1

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    prev = 0
    for n in range(1, nmax + 1):
        t = time.time()
        k, w = M(n, start=prev + 1)
        assert is_sum_distinct(w) and len(w) == n and max(w) == k
        print(f"M({n}) = {k}   witness={sorted(w,reverse=True)}   [{time.time()-t:.2f}s]", flush=True)
        prev = k
