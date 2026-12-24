"""Huckel Pi-Electron Molecular Orbital Eigenvalues for Cyclic Polyenes
Domain: chem | CatCore: CAT-COMP-07 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
import math
def huckel_ring(n,a=0.0,b=-1.0): return sorted(a+2*b*math.cos(2*math.pi*k/n) for k in range(n))
def selftest(): assert abs(2*sum(huckel_ring(6)[:3])+8.0)<1e-12

if __name__ == "__main__":
    selftest()
