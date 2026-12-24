"""Kermack-McKendrick SIR Epidemic RK4 Integrator & Mass Conservation
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
def sir(S,I,R,b,g,dt=0.1,n=1000):
    N=S+I+R; f=lambda s,i:(-b*s*i/N,b*s*i/N-g*i,g*i)
    for _ in range(n):
        k1=f(S,I); k2=f(S+.5*dt*k1[0],I+.5*dt*k1[1]); k3=f(S+.5*dt*k2[0],I+.5*dt*k2[1]); k4=f(S+dt*k3[0],I+dt*k3[1])
        S+=dt*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6; I+=dt*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6; R+=dt*(k1[2]+2*k2[2]+2*k3[2]+k4[2])/6
    return S,I,R
def selftest(): S,I,R=sir(999.0,1.0,0.0,0.4,0.1); assert abs(S+I+R-1000)<1e-9 and R>950

if __name__ == "__main__":
    selftest()
