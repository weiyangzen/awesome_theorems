"""Ionic Strength & Debye-Huckel Limiting Activity Coefficient
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
import math
def ionic_I(cz): return 0.5*sum(c*z*z for c,z in cz)
def gamma_dh(zp,zm,I): return 10**(-0.509*abs(zp*zm)*math.sqrt(I))
def selftest(): I=ionic_I([(0.01,2),(0.02,-1)]); assert abs(I-0.03)<1e-12 and 0<gamma_dh(2,-1,I)<1

if __name__ == "__main__":
    selftest()
