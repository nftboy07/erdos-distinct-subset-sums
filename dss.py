"""
Core library for Erdős Problem #1 (distinct subset sums).

A set A of positive integers is "sum-distinct" (dissociated) if all 2^|A|
subset sums are pairwise distinct. M(n) = A276661(n) = least possible max(A)
over n-element sum-distinct sets.

Verification uses an exact Python-bigint bitset: bit s set <=> sum s reachable.
Adding element a: collision iff reach & (reach << a) != 0. This is EXACT
(no hashing, no floating point) and certifies distinctness with a final
popcount == 2^n check.
"""
import math

def is_sum_distinct(A):
    """Exact check. Returns True iff all subset sums of A are distinct."""
    A = list(A)
    if len(set(A)) != len(A) or any(a <= 0 for a in A):
        return False
    reach = 1  # only sum 0 reachable
    for a in A:
        if reach & (reach << a):
            return False
        reach |= reach << a
    # certificate: exactly 2^n distinct reachable sums
    assert bin(reach).count("1") == 2 ** len(A)
    return True

def conway_guy_u(nmax):
    """Conway-Guy sequence u(0..nmax): u(n+1)=2u(n)-u(n-r), r=round(sqrt(2n))."""
    u = [0, 1]
    for n in range(1, nmax):
        r = int(math.floor(0.5 + math.sqrt(2 * n)))  # A002024-style rounding
        u.append(2 * u[n] - u[n - r])
    return u[: nmax + 1]

def conway_guy_set(n):
    """Conway-Guy set {u(n)-u(i): 0<=i<n}; largest element is u(n)."""
    u = conway_guy_u(n)
    return sorted((u[n] - u[i] for i in range(n)), reverse=True)
