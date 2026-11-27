# A262941 (Zhi-Wei Sun): every n>0 is x^4 + 2^k*y^2 + z(z+1)/2, k in {1,2}, x,y>=0, z>0.
# Segmented sieve. Usage: python sun_a262941.py START END [W] [KS]   (KS = "12" or "1" to test)
import sys, time, math
import numpy as np

START = int(float(sys.argv[1])); END = int(float(sys.argv[2]))
W = int(float(sys.argv[3])) if len(sys.argv) > 3 else 200_000_000
KS = [int(c) for c in (sys.argv[4] if len(sys.argv) > 4 else "12")]
XS = 25  # x handled by sieve shifts; larger x checked directly
D = XS ** 4

def B_window(lo, hi):
    """bool array b[i] = (lo+i) is T_z + 2^k y^2, z>=1, y>=0."""
    b = np.zeros(hi - lo, dtype=np.bool_)
    zmax = int((math.isqrt(8 * hi + 1) - 1) // 2) + 1
    for z in range(1, zmax + 1):
        T = z * (z + 1) // 2
        if T >= hi: break
        for k in KS:
            c = 1 << k
            # c*y^2 in [lo-T, hi-T)
            a = lo - T
            y0 = 0 if a <= 0 else math.isqrt((a - 1) // c) + 1
            while c * y0 * y0 < a: y0 += 1
            y1 = math.isqrt((hi - T - 1) // c) if hi - T - 1 >= 0 else -1
            if y1 < y0: continue
            y = np.arange(y0, y1 + 1, dtype=np.int64)
            b[T + c * y * y - lo] = True
    return b

def direct(m):
    if m < 1: return False
    for k in KS:
        c = 1 << k
        y = np.arange(0, math.isqrt(m // c) + 1, dtype=np.int64)
        r = m - c * y * y
        r = r[r >= 1]
        d = 8 * r + 1
        s = np.sqrt(d.astype(np.float64)).astype(np.int64)
        for t in (s - 1, s, s + 1):
            if np.any(t * t == d): return True
    return False

def ok_direct(n):
    x = XS
    while x ** 4 <= n:
        if direct(n - x ** 4): return True
        x += 1
    return False

t0 = time.time(); bad = []
lo = START
while lo < END:
    hi = min(lo + W, END)
    blo = max(1, lo - D)
    b = B_window(blo, hi)
    unc = np.ones(hi - lo, dtype=np.bool_)
    for x in range(XS):
        s = x ** 4
        a, e = lo - s, hi - s           # need b on [a, e)
        ia, ie = a - blo, e - blo
        seg = np.zeros(hi - lo, dtype=np.bool_)
        j0 = max(0, -ia)
        if ie > 0:
            seg[j0:] = b[max(ia, 0):ie]
        unc &= ~seg
        if not unc.any(): break
    left = np.nonzero(unc)[0] + lo
    left = left[left >= 1]
    for n in left.tolist():
        if not ok_direct(n):
            bad.append(n); print("COUNTEREXAMPLE", n, flush=True)
    print(f"[{lo:.3e},{hi:.3e}) left_after_sieve={len(left)} bad={len(bad)} t={time.time()-t0:.0f}s", flush=True)
    lo = hi
print("DONE", START, END, "counterexamples:", bad[:50], "total", len(bad))
