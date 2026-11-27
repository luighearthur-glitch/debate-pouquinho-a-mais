# A262941: a(n) = #(x>=0, z>0) with n - x^4 - T_z in {2t^2} U {4t^2}.
# Sun guesses a(n)=1 only for n in KNOWN. Finds all n in [START,END) with a(n)<=1.
import sys, time, math
import numpy as np

START = int(float(sys.argv[1])); END = int(float(sys.argv[2]))
W = int(float(sys.argv[3])) if len(sys.argv) > 3 else 100_000_000
KNOWN = {1, 2, 13, 16, 50, 59, 239, 493, 1156, 1492, 1984, 3332}
XS = 25; D = XS ** 4

def C_window(lo, hi):
    """C[i] = #(z>=1, s in S) with lo+i = T_z + s; s=0 counted once."""
    c = np.zeros(hi - lo, dtype=np.uint16)
    for z in range(1, math.isqrt(8 * hi + 1) // 2 + 2):
        T = z * (z + 1) // 2
        if T >= hi: break
        for k, ymin in ((1, 0), (2, 1)):
            m = 1 << k; a = lo - T
            y0 = ymin if a <= 0 else max(ymin, math.isqrt((a - 1) // m) + 1)
            while m * y0 * y0 < a: y0 += 1
            y1 = math.isqrt((hi - T - 1) // m)
            if y1 < y0: continue
            y = np.arange(y0, y1 + 1, dtype=np.int64)
            c[T + m * y * y - lo] += 1   # indices distinct within one call
    return c

def tri(r):  # r>=1 triangular with z>=1
    d = 8 * r + 1; s = np.sqrt(d.astype(np.float64)).astype(np.int64)
    return (r >= 1) & (((s - 1) ** 2 == d) | (s * s == d) | ((s + 1) ** 2 == d))

def count_direct(n, cap=2):
    tot = 0; x = 0
    while x ** 4 <= n:
        m = n - x ** 4
        for k, ymin in ((1, 0), (2, 1)):
            y = np.arange(ymin, math.isqrt(m >> k) + 1, dtype=np.int64)
            tot += int(tri(m - (y * y << k)).sum())
        if tot >= cap: return tot
        x += 1
    return tot

t0 = time.time(); found = []
lo = START
while lo < END:
    hi = min(lo + W, END); blo = max(1, lo - D)
    c = C_window(blo, hi)
    P = np.zeros(hi - lo, dtype=np.uint16)
    for x in range(XS):
        ia, ie = lo - x ** 4 - blo, hi - x ** 4 - blo
        if ie <= 0: break
        j0 = max(0, -ia)
        P[j0:] += c[max(ia, 0):ie]
    cand = np.nonzero(P <= 1)[0] + lo
    for n in cand[cand >= 1].tolist():
        a = count_direct(n)
        if a <= 1:
            found.append((n, a))
            if a == 0 or n not in KNOWN:
                print("NEW", n, "a(n)=", a, flush=True)
    print(f"[{lo:.3e},{hi:.3e}) cand={len(cand)} found={len(found)} t={time.time()-t0:.0f}s", flush=True)
    lo = hi
print("DONE", START, END, "a(n)<=1 at:", found[:100])
