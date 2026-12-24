"""Bragg X-Ray Diffraction d-Spacing & Miller Index Solver
Domain: chem | CatCore: CAT-COMP-08 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
import math
def bragg_2th(a,h,k,l,lam=1.5406): return 2*math.degrees(math.asin(lam*math.sqrt(h*h+k*k+l*l)/(2*a)))
def selftest(): assert abs(bragg_2th(5.431,1,1,1)-28.442)<0.02

if __name__ == "__main__":
    selftest()
