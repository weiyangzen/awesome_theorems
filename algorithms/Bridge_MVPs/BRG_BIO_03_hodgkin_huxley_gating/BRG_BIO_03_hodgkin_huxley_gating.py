"""Hodgkin-Huxley Voltage-Gated Potassium Channel Kinetics
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
import math
def hh_n(V): x=10.0-V; a=0.1 if abs(x)<1e-7 else 0.01*x/(math.exp(x/10)-1); b=0.125*math.exp(-V/80); return a/(a+b),1/(a+b)
def selftest(): n0,t0=hh_n(0); n50,_=hh_n(50); assert 0.25<n0<0.40 and n50>n0 and t0>0

if __name__ == "__main__":
    selftest()
