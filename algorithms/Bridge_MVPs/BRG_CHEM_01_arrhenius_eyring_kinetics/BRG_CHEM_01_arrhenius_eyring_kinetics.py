"""Arrhenius & Eyring Transition-State Rate Constant Solver
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
import math
R,KB,H=8.314462618,1.380649e-23,6.62607015e-34
def arrhenius(A,Ea,T): return A*math.exp(-Ea/(R*T))
def eyring(dG,T): return (KB*T/H)*math.exp(-dG/(R*T))
def selftest(): assert arrhenius(1e12,50000,400)>arrhenius(1e12,50000,300) and eyring(75000,298.15)>0

if __name__ == "__main__":
    selftest()
