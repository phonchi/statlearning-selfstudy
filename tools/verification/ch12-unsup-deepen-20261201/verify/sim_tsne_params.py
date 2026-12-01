import numpy as np
rng=np.random.default_rng(1201)
import sys
K,m,p=3,int(sys.argv[1]),10
C=rng.normal(0,4,(K,p)); X=np.vstack([C[k]+rng.normal(0,1,(m,p)) for k in range(K)]); lab=np.repeat(np.arange(K),m)
n=len(X); D=((X[:,None]-X[None])**2).sum(-1)
def cond(perp):
    P=np.zeros((n,n)); target=np.log(perp)
    for i in range(n):
        lo,hi,beta=0,np.inf,1.0
        d=np.delete(D[i],i)
        for _ in range(200):
            w=np.exp(-(d-d.min())*beta); pr=w/w.sum(); H=-(pr*np.log(pr+1e-300)).sum()
            if abs(H-target)<1e-10: break
            if H>target: lo=beta; beta=beta*2 if hi==np.inf else (beta+hi)/2
            else: hi=beta; beta=(beta+lo)/2
        P[i,np.arange(n)!=i]=pr
    return P
Pc=cond(float(sys.argv[2])); P=(Pc+Pc.T)/(2*n)
print('sumP',P.sum(), 'perp check', [round(float(np.exp(-(r[r>0]*np.log(r[r>0])).sum())),3) for r in Pc[:3]])
Y0=rng.uniform(-0.01,0.01,(n,2))
def run(h,alpha,T=400,Tee=50):
    Y=Y0.copy(); kls=[]
    for t in range(T):
        a=alpha if t<Tee else 1
        diff=Y[:,None]-Y[None]; W=1/(1+(diff**2).sum(-1)); np.fill_diagonal(W,0); Z=W.sum(); Q=W/Z
        G=((a*P-Q)*W)[:,:,None]*diff
        Y=Y-h*G.sum(1)
        Qs=np.maximum(Q,1e-300); kls.append(float((P[P>0]*np.log(P[P>0]/Qs[P>0])).sum()))
    return Y,kls
for h in (1,2,5,10,20):
    Y,k=run(h,12)
    cen=np.array([Y[lab==c].mean(0) for c in range(K)])
    within=np.mean([np.linalg.norm(Y[lab==c]-cen[c],axis=1).mean() for c in range(K)])
    between=np.mean([np.linalg.norm(cen[a]-cen[b]) for a in range(K) for b in range(a+1,K)])
    print(h,'KL',round(k[0],3),round(k[49],3),round(k[-1],3),'spread',round(float(np.abs(Y).max()),2),'within/between',round(within/between,3))
