"""Discrete Analytic Signal & Instantaneous Envelope via Hilbert Multiplier
Domain: dsp | CatCore: CAT-COMP-02 | X4S L1: engineering_energy_robotics_and_built_systems
License: MIT-NC
"""
import cmath, math
def analytic_env(x):
    n=len(x); X=[sum(x[t]*cmath.exp(-2j*math.pi*k*t/n) for t in range(n)) for k in range(n)]
    H=[1.0 if k in (0,n//2) else (2.0 if k<n//2 else 0.0) for k in range(n)]
    return [abs(sum(X[k]*H[k]*cmath.exp(2j*math.pi*k*t/n) for k in range(n))/n) for t in range(n)]
def selftest():
    sig=[3.5*math.cos(2*math.pi*4*t/32) for t in range(32)]; assert all(abs(e-3.5)<1e-9 for e in analytic_env(sig))

if __name__ == "__main__":
    selftest()
