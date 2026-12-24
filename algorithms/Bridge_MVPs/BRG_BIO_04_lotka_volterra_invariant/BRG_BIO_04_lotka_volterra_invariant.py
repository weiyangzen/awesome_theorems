"""Lotka-Volterra Predator-Prey RK4 Integrator & First-Integral Invariant
Domain: bio | CatCore: CAT-COMP-06 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
import math
def lv_h(x,y,a,b,c,d): return d*x-c*math.log(x)+b*y-a*math.log(y)
def lv(x,y,a,b,c,d,dt=0.01,n=200):
    f=lambda u,v:(a*u-b*u*v,d*u*v-c*v)
    for _ in range(n):
        k1=f(x,y); k2=f(x+.5*dt*k1[0],y+.5*dt*k1[1]); k3=f(x+.5*dt*k2[0],y+.5*dt*k2[1]); k4=f(x+dt*k3[0],y+dt*k3[1])
        x+=dt*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6; y+=dt*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6
    return x,y
def selftest(): h0=lv_h(2,1,1.1,0.4,0.4,0.1); x,y=lv(2,1,1.1,0.4,0.4,0.1); assert abs(lv_h(x,y,1.1,0.4,0.4,0.1)-h0)<1e-6

if __name__ == "__main__":
    selftest()
