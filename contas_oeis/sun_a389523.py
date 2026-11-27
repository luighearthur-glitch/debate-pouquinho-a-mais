# A389523 (Sun, Nov 2025). S = {m>=0 : m=0 or 2m practical}.
# Conj1: every n = 2x^2+2y^2+z^2+w^2 ; Conj2: every n = w^2+b x^2+c y^2+d z^2, 19 triples.
# Usage: python sun_a389523.py N [test]
import sys, time, math
import numpy as np

N = int(float(sys.argv[1]))
TRIPLES = [(1,2,3),(1,2,5),(1,2,6),(1,2,7),(1,2,8),(1,2,10),(1,2,11),(1,2,14),(2,2,3),(2,2,5),
           (2,2,7),(2,3,3),(2,3,5),(2,3,6),(2,3,7),(2,3,10),(2,4,5),(2,5,6),(2,5,8)]

def practical(n):
    if n == 1: return True
    if n % 2: return False
    s = 1; m = n; p = 2
    while p * p <= m:
        if m % p == 0:
            if p > s + 1: return False
            e = 1
            while m % p == 0: m //= p; e *= p
            s *= (e * p - 1) // (p - 1)
        p += 1
    return m == 1 or m <= s + 1

M = math.isqrt(N) + 1
S = np.array([0] + [m for m in range(1, M + 1) if practical(2 * m)], dtype=np.int64)
SQ = S * S

def pairset(c, d):
    b = np.zeros(N + 1, dtype=np.bool_)
    for y in S:
        v = c * y * y
        if v > N: break
        t = v + d * SQ
        b[t[t <= N]] = True
    return b

def pairvals(c, d):
    out = []
    for y in S:
        v = c * y * y
        if v > N: break
        t = v + d * SQ
        out.append(t[t <= N])
    return np.unique(np.concatenate(out))

def check(form):
    (c1, c2, c3, c4) = form
    B = pairset(c3, c4)
    A = pairvals(c1, c2)       # sorted ascending
    bad = []
    CH = 50_000_000
    for lo in range(0, N + 1, CH):
        n = np.arange(lo, min(lo + CH, N + 1), dtype=np.int64)
        for a in A:
            if a > n[-1]: break
            m = n - a
            ok = (m >= 0)
            ok[ok] = B[m[ok]]
            n = n[~ok]
            if n.size == 0: break
        bad.extend(n.tolist())
    return bad

if len(sys.argv) > 2:  # test: brute count conj1 with x<=y, z<=w vs OEIS DATA
    data = [1,1,2,1,3,2,2,1,3,3,4,2,4,3,2,2,3,4,6,3,7,4,4,2,4,4,5,4,5,3,3,2,3,4,6,4,9,4,5,3]
    Sl = [int(s) for s in S if s * s <= 100]
    cnt = [sum(1 for x in Sl for y in Sl for z in Sl for w in Sl
               if x <= y and z <= w and 2*x*x+2*y*y+z*z+w*w == n) for n in range(40)]
    print("conj1 counts match OEIS:", cnt == data)
    print("practical 2m sample:", [2*int(s) for s in S[:15]])
t0 = time.time()
forms = [(2, 2, 1, 1)] + [(1, b, c, d) for (b, c, d) in TRIPLES]
for f in forms:
    bad = check(f)
    print(f, "fails:", len(bad), bad[:20], f"t={time.time()-t0:.0f}s", flush=True)
