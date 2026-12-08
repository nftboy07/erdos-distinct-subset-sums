"""
Lift construction: from a sum-distinct n-set S, build the (n+1)-set
    T = {c} U {c + s : s in S},   max(T) = c + max(S).
T is NOT automatically sum-distinct; every candidate is checked EXACTLY with
dss.is_sum_distinct. We choose the smallest valid c to minimise max(T).
"""
from dss import is_sum_distinct

def lift(S, c):
    return sorted([c] + [c + s for s in S])

def best_lift(S, scan_window=0):
    """Smallest c giving a sum-distinct lift. Tries c in S (ascending) first,
    then optionally scans integers below the best element-c for something smaller."""
    best = None
    for c in sorted(S):
        if is_sum_distinct(lift(S, c)):
            best = c; break
    if best is not None and scan_window:
        lo = max(1, best - scan_window)
        for c in range(lo, best):
            if is_sum_distinct(lift(S, c)):
                best = c; break
    return best
