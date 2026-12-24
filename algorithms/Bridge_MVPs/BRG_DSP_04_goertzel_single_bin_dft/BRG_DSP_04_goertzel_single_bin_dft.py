"""Goertzel Second-Order Resonator for O(N) Single-Bin DFT
Domain: dsp | CatCore: CAT-COMP-02 | X4S L1: engineering_energy_robotics_and_built_systems
License: MIT-NC
"""
import math
def goertzel_power(xs, k):
    c=2*math.cos(2*math.pi*k/len(xs)); s1=s2=0.0
    for x in xs: s0=x+c*s1-s2; s2,s1=s1,s0
    return s1*s1+s2*s2-c*s1*s2
def selftest():
    sig=[math.cos(2*math.pi*5*t/64) for t in range(64)]; assert abs(goertzel_power(sig,5)-1024.0)<1e-6 and goertzel_power(sig,7)<1e-9

if __name__ == "__main__":
    selftest()
