"""Canonical Partition Function, Free Energy & Gibbs-Shannon Entropy Bridge
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
import math
def thermo(es,beta):
    em=min(es); ws=[math.exp(-beta*(e-em)) for e in es]; Z=sum(ws); ps=[w/Z for w in ws]
    return sum(p*e for p,e in zip(ps,es)), -sum(p*math.log(p) for p in ps if p>0), em-math.log(Z)/beta
def selftest():
    U,S,F=thermo([0.0,1.0,2.0,3.0],0.7); assert abs(F-(U-S/0.7))<1e-12

if __name__ == "__main__":
    selftest()
