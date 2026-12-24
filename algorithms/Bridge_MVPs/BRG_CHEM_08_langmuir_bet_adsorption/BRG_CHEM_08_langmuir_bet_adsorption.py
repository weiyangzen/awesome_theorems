"""Langmuir Monolayer & BET Multilayer Adsorption Isotherm
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
def langmuir(P,K): return K*P/(1+K*P)
def bet(x,vm,c): return vm*c*x/((1-x)*(1+(c-1)*x))
def selftest(): assert abs(langmuir(0.4,2.5)-0.5)<1e-12 and abs(bet(1e-5,1.0,50)/(50e-5)-1)<1e-3

if __name__ == "__main__":
    selftest()
