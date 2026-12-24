"""Exact Charge-Balance Monoprotic Acid-Base Buffer pH Solver
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
import math
def buffer_ph(Ca,Cb,Ka,Kw=1e-14):
    lo,hi=1e-14,1.0
    for _ in range(100):
        m=0.5*(lo+hi)
        if m**3+(Ka+Cb)*m**2+-(Ka*Ca+Kw)*m-Ka*Kw>0: hi=m
        else: lo=m
    return -math.log10(0.5*(lo+hi))
def selftest(): assert abs(buffer_ph(0.1,0.1,1.8e-5)+math.log10(1.8e-5))<1e-3

if __name__ == "__main__":
    selftest()
