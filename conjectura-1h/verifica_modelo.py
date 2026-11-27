"""Proponente: checa o modelo de largura/subpartes contra os dados da OEIS.
Leve: n ate 2000 (ou argv[1]). Um unico processo, sem numpy necessario."""
import sys, math, time
N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000

def divisors(n):
    small, large = [], []
    i = 1
    while i*i <= n:
        if n % i == 0:
            small.append(i)
            if i*i != n: large.append(n//i)
        i += 1
    return small + large[::-1]

def sublists(divs):
    runs, cur = [], [divs[0]]
    for x in divs[1:]:
        if x <= 2*cur[-1]: cur.append(x)
        else: runs.append(cur); cur = [x]
    runs.append(cur)
    return runs

def r_of(n): return (math.isqrt(8*n+1)-1)//2

def a237048_row(n):
    r = r_of(n)
    return [1 if (n - k*(k+1)//2) % k == 0 else 0 for k in range(1, r+1)]

def widths_half(n):
    w, s = [], 0
    for j, t in enumerate(a237048_row(n), start=1):
        s += t if j % 2 == 1 else -t
        w.append(s)
    return w

def full_profile(n):
    h = widths_half(n)
    return h + h[::-1]          # perfil simetrico (centro duplicado; nao altera contagens)

def parts_and_subparts(n):
    """partes = runs de largura>0; subpartes de uma parte = n. de subidas (w cresce) dentro dela
       = n. de componentes de {w>=j} somado sobre j (camadas de largura 1)."""
    w = full_profile(n)
    parts, cur, prev = [], None, 0
    for x in w:
        if x > 0:
            if cur is None: cur = {'ups': 0, 'len': 0}
            if x > prev: cur['ups'] += x - prev   # saltos sao de 1
            cur['len'] += 1
        else:
            if cur is not None: parts.append(cur); cur = None
        prev = x
    if cur is not None: parts.append(cur)
    return parts

def layer_components(n):
    """Definicao alternativa, literal: componentes conexas de {w>=j} para cada j, por parte."""
    w = full_profile(n)
    parts = parts_and_subparts(n)
    # recomputa por camadas para checar a igualdade "subpartes = subidas"
    out = []
    i = 0
    while i < len(w):
        if w[i] > 0:
            j0 = i
            while i < len(w) and w[i] > 0: i += 1
            seg = w[j0:i]
            total = 0
            for lvl in range(1, max(seg)+1):
                inside, comps = False, 0
                for x in seg:
                    if x >= lvl and not inside: comps += 1; inside = True
                    elif x < lvl: inside = False
                total += comps
            out.append(total)
        else: i += 1
    return out

A400974 = [1,2,0,3,0,4,0,4,1,0,0,6,0,0,2,5,0,6,0,6,0,0,0,8,1,0,0,6,0,8,0,6,0,0,2,9,0,0,0,8,0,8,0,0,4,0,0,10,1,2,0,0,0,8,0,8,0,0,0,12,0,0,2,7,0,8,0,0,0,4,0,12,0,0,0,0,2,0,0,10,1,0,0,12]
A384230 = [1,1,0,1,0,2,0,1,1,0,0,2,0,0,2,1,0,3,0,2,0,0,0,2,1,0,0,2,0,4,0,1,0,0,2,3,0,0,0,2,0,4,0,0,4,0,0,2,1,1,0,0,0,4,0,2,0,0,0,4,0,0,2,1,0,4,0,0,0,2,0,3,0,0,0,0,2,0,0,2,1,0,0,4,0,0,0]

t0 = time.time()
bad = []
for n in range(1, N+1):
    divs = divisors(n)
    runs = sublists(divs)
    e1 = (n & -n).bit_length()           # A001511
    # lado dos divisores
    if len(runs) % 2 == 1:
        c = runs[len(runs)//2]
        len_c, odd_c = len(c), sum(1 for x in c if x % 2)
    else:
        len_c, odd_c = 0, 0
    # lado geometrico (modelo)
    parts = parts_and_subparts(n)
    lc = layer_components(n)
    assert [p['ups'] for p in parts] == lc, (n, parts, lc)
    if len(parts) % 2 == 1:
        sub_c = parts[len(parts)//2]['ups']
    else:
        sub_c = 0
    # checagens
    # (1) nparts == nsublists
    if len(parts) != len(runs): bad.append(('parts!=runs', n, len(parts), len(runs)))
    # (2) subpartes por parte == impares por sublista (A280940 == A384225)
    odd_runs = [sum(1 for x in c if x % 2) for c in runs]
    if [p['ups'] for p in parts] != odd_runs: bad.append(('subparts!=odds', n, [p['ups'] for p in parts], odd_runs))
    # (3) total subpartes == n. divisores impares
    if sum(p['ups'] for p in parts) != sum(1 for d in divs if d % 2): bad.append(('total', n))
    # (4) largura w(k) == #divisores em (k/2, k]
    w = widths_half(n)
    for k in range(1, r_of(n)+1):
        cnt = sum(1 for d in divs if k/2 < d <= k)
        if cnt != w[k-1]: bad.append(('width-formula', n, k, w[k-1], cnt)); break
    # (5) conjectura A400974
    if len_c != e1 * sub_c: bad.append(('conj', n, len_c, e1, sub_c))
    # (6) dados OEIS
    if n <= len(A400974) and A400974[n-1] != len_c: bad.append(('A400974-data', n, A400974[n-1], len_c))
    if n <= len(A384230) and A384230[n-1] != sub_c: bad.append(('A384230-data', n, A384230[n-1], sub_c))

print(f"N={N} tempo={time.time()-t0:.1f}s falhas={len(bad)}")
for b in bad[:20]: print(b)
