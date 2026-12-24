"""Stellar Structure Lane-Emden Polytrope ODE Integrator (n=1 -> xi_1=pi)
Domain: earth | CatCore: CAT-COMP-06 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
import math
def lane_emden(n,dx=0.005,m=1000):
    x,y,dy=1e-5,1-(1e-5)**2/6,-1e-5/3
    for _ in range(m):
        if y<=0: break
        f=lambda xx,yy,dd:(dd,-(2/xx)*dd-max(0.0,yy)**n)
        k1=f(x,y,dy); k2=f(x+.5*dx,y+.5*dx*k1[0],dy+.5*dx*k1[1]); k3=f(x+.5*dx,y+.5*dx*k2[0],dy+.5*dx*k2[1]); k4=f(x+dx,y+dx*k3[0],dy+dx*k3[1])
        y+=dx*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6; dy+=dx*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6; x+=dx
    return x
def selftest(): assert abs(lane_emden(1.0)-math.pi)<0.02

if __name__ == "__main__":
    selftest()
