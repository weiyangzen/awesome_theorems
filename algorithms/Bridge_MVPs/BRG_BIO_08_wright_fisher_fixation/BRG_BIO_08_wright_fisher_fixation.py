"""Kimura Diffusion Fixation Probability in Wright-Fisher Genetics
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
import math
def kimura(p0,Ne,s): return p0 if abs(s)<1e-12 else (1-math.exp(-4*Ne*s*p0))/(1-math.exp(-4*Ne*s))
def selftest(): assert abs(kimura(0.25,1000,0)-0.25)<1e-12 and kimura(0.1,500,0.01)>0.1

if __name__ == "__main__":
    selftest()
