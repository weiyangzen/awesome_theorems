"""Normalized Least-Mean-Squares (NLMS) Adaptive Noise Canceller
Domain: dsp | CatCore: CAT-COMP-01 | X4S L1: engineering_energy_robotics_and_built_systems
License: MIT-NC
"""
import random
def nlms(x, d, order=3, mu=0.5):
    w=[0.0]*order
    for n in range(order-1,len(x)):
        xv=[x[n-k] for k in range(order)]; e=d[n]-sum(a*b for a,b in zip(w,xv)); nm=sum(v*v for v in xv)+1e-8
        w=[wi+(mu*e/nm)*xi for wi,xi in zip(w,xv)]
    return w
def selftest():
    rng=random.Random(7); x=[rng.gauss(0,1) for _ in range(300)]; tw=[0.8,-0.4,0.25]
    d=[sum(tw[k]*x[n-k] for k in range(3)) if n>=2 else 0.0 for n in range(300)]
    w=nlms(x,d); assert all(abs(w[i]-tw[i])<1e-4 for i in range(3))

if __name__ == "__main__":
    selftest()
