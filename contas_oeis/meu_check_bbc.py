# Checagem independente do mediador: bilhar no cubo, direcao theta0 de BBC 2026.
# Letra = coordenada que cruza um inteiro (faces opostas mesma letra). Conta fatores distintos.
import numpy as np, sys
phi=(1+5**0.5)/2
th=np.array([0.5,1/phi,1/phi**2]); x0=np.array([0.0,0.1234567,0.7777777])
T=float(sys.argv[1]) if len(sys.argv)>1 else 2e6
ev=[]; lab=[]
for i in range(3):
    k0=np.floor(x0[i])+1 if i else 1.0   # x=0 esta na face: proximo cruzamento em 1
    ks=np.arange(k0, k0+th[i]*T)
    t=(ks-x0[i])/th[i]; ev.append(t); lab.append(np.full(t.size,i,np.int8))
t=np.concatenate(ev); l=np.concatenate(lab); w=l[np.argsort(t,kind='stable')]
print('simbolos',w.size,'freq',[round(float((w==i).mean()),4) for i in range(3)])
for n in range(5,16):
    code=np.zeros(w.size-n+1,np.int64)
    for j in range(n): code=code*3+w[j:w.size-n+1+j]
    u,c=np.unique(code,return_counts=True)
    print(n,len(u),'4n+4=',4*n+4,'4n-1=',4*n-1,'min_ocorr',c.min())
