"""CRITICO - teste independente, construcao GEOMETRICA literal de SRS(n).
Nao usa A237048 nem larguras: constroi os dois caminhos de Dyck (linha n e n-1 de A237593,
via A235791/A237591), pega as celulas entre eles, mede larguras ao longo das diagonais x-y=c
(A249351), e conta subpartes como componentes conexas (8-conexas) da j-esima celula de cada
diagonal, camada por camada. Compara com (1) sigma(n), (2) linhas 1..12 de A249351 (OEIS),
(3) a contagem do Proponente, (4) a conjectura A400974 lado dos divisores.  Leve: n <= 400."""
import sys, math, time
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400

def r_of(n): return (math.isqrt(8*n+1)-1)//2
def a235791(n,k): return math.ceil((n+1)/k - (k+1)/2)
def a237591(n):
    r=r_of(n); v=[a235791(n,k) for k in range(1,r+1)]+[0]
    return [v[k]-v[k+1] for k in range(r)]
def a237593(n):
    h=a237591(n); return h+h[::-1]

def heights(n):
    """h[i] = altura do caminho n sobre a coluna i (0<=i<n); caminho de (n,0) a (0,n), comeca vertical."""
    if n==0: return []
    segs=a237593(n); x,y=n,0; h=[0]*n
    for idx,L in enumerate(segs):
        if idx%2==0: y+=L                 # vertical
        else:
            for i in range(x-L,x): h[i]=y # horizontal para a esquerda cobre colunas x-L..x-1
            x-=L
    assert (x,y)==(0,n),(n,x,y)
    return h

def srs_cells(n):
    hn=heights(n); hm=heights(n-1)+[0]
    cells=set()
    for i in range(n):
        for j in range(hm[i],hn[i]): cells.add((i,j))
    return cells

def widths_diag(cells,n):
    w=[0]*(2*n-1)
    for (i,j) in cells: w[i-j+n-1]+=1
    return w

def subparts_geometric(cells,n):
    """por diagonal c, ordena celulas por distancia ao canto (i+j crescente = de dentro para fora);
       camada j = j-esima celula de cada diagonal. Componentes 8-conexas por camada; agrupa por parte."""
    bydiag={}
    for (i,j) in cells: bydiag.setdefault(i-j,[]).append((i,j))
    layer_of={}
    for c,lst in bydiag.items():
        lst.sort(key=lambda p:p[0]+p[1])
        # checa contiguidade ao longo da diagonal
        for a,b in zip(lst,lst[1:]):
            assert b[0]==a[0]+1 and b[1]==a[1]+1, ("diagonal nao contigua",n,c)
        for lvl,p in enumerate(lst,1): layer_of[p]=lvl
    # partes: componentes 4-conexas de todas as celulas
    def comps(S,neigh):
        seen=set(); out=[]
        for s in S:
            if s in seen: continue
            stack=[s]; seen.add(s); comp=[]
            while stack:
                p=stack.pop(); comp.append(p)
                for q in neigh(p):
                    if q in S and q not in seen: seen.add(q); stack.append(q)
            out.append(comp)
        return out
    n4=lambda p:[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
    n8=lambda p:[(p[0]+a,p[1]+b) for a in (-1,0,1) for b in (-1,0,1) if (a,b)!=(0,0)]
    parts=comps(cells,n4)
    parts.sort(key=lambda comp:min(i-j for i,j in comp))   # ordem ao longo da diagonal (de um extremo ao outro)
    result=[]
    for comp in parts:
        S=set(comp); total=0; total4=0
        maxl=max(layer_of[p] for p in comp)
        for lvl in range(1,maxl+1):
            L={p for p in comp if layer_of[p]==lvl}
            total+=len(comps(L,n8)); total4+=len(comps(L,n4))
        result.append((total,total4,sum(1 for _ in comp)))
    return result

# ---- lado dos divisores (independente, reescrito) ----
def divs(n): return [d for d in range(1,n+1) if n%d==0]
def runs(ds):
    out=[[ds[0]]]
    for x in ds[1:]:
        if x<=2*out[-1][-1]: out[-1].append(x)
        else: out.append([x])
    return out

A249351_rows={1:[1],2:[1,1,1],3:[1,1,0,1,1],4:[1]*7,5:[1,1,1,0,0,0,1,1,1],6:[1,1,1,1,1,2,1,1,1,1,1],
7:[1,1,1,1,0,0,0,0,0,1,1,1,1],8:[1]*15,9:[1,1,1,1,1,0,0,1,1,1,0,0,1,1,1,1,1],10:[1]*9+[0]+[1]*9,
11:[1]*6+[0]*9+[1]*6,12:[1]*9+[2]*5+[1]*9}

sys.path.insert(0,'.')
sys.argv=[sys.argv[0],'1']
_N=N; exec(open("verifica_modelo.py",encoding="utf-8").read().split("t0 = time.time()")[0]); N=_N

t0=time.time(); bad=[]; n8_vs_n4=0
for n in range(1,N+1):
    cells=srs_cells(n)
    sigma=sum(divs(n))
    if len(cells)!=sigma: bad.append(('area',n,len(cells),sigma))
    w=widths_diag(cells,n)
    if n in A249351_rows and w!=A249351_rows[n]: bad.append(('A249351',n,w))
    if w!=w[::-1]: bad.append(('simetria',n))
    geo=subparts_geometric(cells,n)
    prop=[p['ups'] for p in parts_and_subparts(n)]
    if [g[0] for g in geo]!=prop: bad.append(('geo!=proponente',n,geo,prop))
    if any(g[0]!=g[1] for g in geo): n8_vs_n4+=1
    rs=runs(divs(n)); odd=[sum(1 for x in c if x%2) for c in rs]
    if [g[0] for g in geo]!=odd: bad.append(('geo!=impares',n,geo,odd))
    # conjectura A400974 com a contagem geometrica
    e1=(n&-n).bit_length()
    cen_len=len(rs[len(rs)//2]) if len(rs)%2 else 0
    cen_sub=geo[len(geo)//2][0] if len(geo)%2 else 0
    if cen_len!=e1*cen_sub: bad.append(('conjectura',n,cen_len,e1,cen_sub))
print(f"N={N} tempo={time.time()-t0:.1f}s falhas={len(bad)} ; n com 8-conexo != 4-conexo nas camadas: {n8_vs_n4}")
for b in bad[:15]: print(b)
