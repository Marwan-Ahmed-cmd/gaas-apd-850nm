import numpy as np
q=1.602e-19; eps=12.9*8.854e-14; Vbi=1.40
lay=[(0.0,0.2,-1e18),(0.2,1.4,-1e14),(1.4,1.8,-7e16),(1.8,2.3,1e18)]  # cm^-3, negative=acceptor
def solve(V):
    # find xp (depletion into p+ from y=0.2 upward) s.t. integral = V+Vbi
    def prof(xp):
        y=np.linspace(0.2-xp,2.3,40001); E=np.zeros_like(y); dy=(y[1]-y[0])*1e-4
        N=np.array([[-1e18,-1e14,-7e16,1e18][0 if yy<0.2 else 1 if yy<1.4 else 2 if yy<1.8 else 3] for yy in y])
        Eacc=0;Es=[]
        for n in N:
            Eacc+= -q*n/eps*dy  # field magnitude grows in p (acceptor) regions
            Es.append(Eacc)
        Es=np.array(Es); m=np.argmax(Es<0) if (Es<0).any() else len(Es)
        Es[m:]=0
        return y,Es
    lo,hi=-1.79,0.2
    for _ in range(60):
        xp=(lo+hi)/2; y,E=prof(xp); Vt=np.trapezoid(E,y*1e-4)
        if Vt<V+Vbi: lo=xp
        else: hi=xp
    return y,E
res={}
for V in (5,10,20,37):
    y,E=solve(V); res[V]=(y,E); print(V, "Emax=%.3g V/cm"%E.max(), "E_absorber_mid=%.3g"%np.interp(0.8,y,E))

