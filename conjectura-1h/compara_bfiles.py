"""Compara o modelo com os b-files oficiais: A400974 (1..10000), A384230 (1..87), A280940 (62 termos, triangulo)."""
import sys; sys.argv=[sys.argv[0],'1']
exec(open('verifica_modelo.py', encoding='utf-8').read().split("t0 = time.time()")[0])
def readb(p):
    out=[]
    for line in open(p, encoding='utf-8', errors='ignore'):
        if line.startswith('#') or not line.strip(): continue
        out.append(int(line.split()[1]))
    return out
b400974=readb('bfiles/b400974.txt'); b384230=readb('bfiles/b384230.txt'); b280940=readb('bfiles/b280940.txt')
bad=0
for n in range(1,len(b400974)+1):
    runs=sublists(divisors(n)); c=runs[len(runs)//2] if len(runs)%2 else []
    if len(c)!=b400974[n-1]: bad+=1; print('A400974',n)
print('A400974 b-file: n=1..',len(b400974),'falhas',bad)
bad=0
for n in range(1,len(b384230)+1):
    parts=parts_and_subparts(n); s=parts[len(parts)//2]['ups'] if len(parts)%2 else 0
    if s!=b384230[n-1]: bad+=1; print('A384230',n)
print('A384230 b-file: n=1..',len(b384230),'falhas',bad)
flat=[]; n=1
while len(flat)<len(b280940):
    flat+= [p['ups'] for p in parts_and_subparts(n)]; n+=1
print('A280940 b-file (triangulo, ate n=%d):'%(n-1), 'igual' if flat[:len(b280940)]==b280940 else ('DIFERE',flat[:len(b280940)],b280940))
