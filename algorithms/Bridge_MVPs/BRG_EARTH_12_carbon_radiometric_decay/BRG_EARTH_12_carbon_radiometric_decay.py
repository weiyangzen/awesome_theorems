"""Radiocarbon C-14 Decay Chronometer & Half-Life Inversion
Domain: earth | CatCore: CAT-COMP-05 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
import math
def c14_age(f): return -5730.0*math.log(f)/math.log(2)
def selftest(): assert abs(c14_age(0.5)-5730)<1e-9 and abs(c14_age(0.25)-11460)<1e-9

if __name__ == "__main__":
    selftest()
