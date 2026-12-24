"""Planck Blackbody Radiance & Wien Displacement Peak
Domain: earth | CatCore: CAT-COMP-05 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
import math
H,C,KB=6.62607015e-34,299792458.0,1.380649e-23
def planck(l,T): return (2*H*C*C/l**5)/math.expm1(H*C/(l*KB*T))
def selftest(): p=2.897771955e-3/5778; assert planck(p,5778)>planck(p*0.8,5778) and planck(p,5778)>planck(p*1.2,5778)

if __name__ == "__main__":
    selftest()
