"""Nernst Cell Potential & Equilibrium Constant Solver
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
import math
R,F=8.314462618,96485.33212
def nernst(E0,n,Q,T=298.15): return E0-(R*T/(n*F))*math.log(Q)
def selftest():
    assert abs(nernst(1.1,2,1.0)-1.1)<1e-12 and abs(nernst(1.1,2,math.exp(2*F*1.1/(R*298.15))))<1e-9

if __name__ == "__main__":
    selftest()
