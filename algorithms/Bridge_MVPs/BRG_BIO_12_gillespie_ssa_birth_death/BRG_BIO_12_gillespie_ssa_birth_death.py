"""Exact Gillespie Stochastic Simulation Algorithm (SSA) for mRNA Birth-Death
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
import math, random
def ssa(kp,gm,tend,seed=42):
    rng=random.Random(seed); n,t=0,0.0
    while t<tend:
        a0=kp+gm*n; dt=-math.log(max(1e-15,rng.random()))/a0
        if t+dt>tend: break
        t+=dt; n+=1 if rng.random()*a0<kp else -1
    return n
def selftest(): assert 15<sum(ssa(20,1,20,i) for i in range(40))/40<25

if __name__ == "__main__":
    selftest()
