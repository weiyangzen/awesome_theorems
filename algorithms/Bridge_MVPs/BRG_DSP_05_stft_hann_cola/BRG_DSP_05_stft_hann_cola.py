"""STFT Hann Window 50%-Overlap COLA Reconstruction & DFT
Domain: dsp | CatCore: CAT-COMP-02 | X4S L1: engineering_energy_robotics_and_built_systems
License: MIT-NC
"""
import cmath, math
def hann(n): return [0.5*(1-math.cos(2*math.pi*i/n)) for i in range(n)]
def dft(x): n=len(x); return [sum(x[t]*cmath.exp(-2j*math.pi*k*t/n) for t in range(n)) for k in range(n)]
def selftest():
    w=hann(16); assert all(abs(w[i]+w[i+8]-1.0)<1e-12 for i in range(8)) and abs(dft([1.0]*8)[0]-8.0)<1e-12

if __name__ == "__main__":
    selftest()
