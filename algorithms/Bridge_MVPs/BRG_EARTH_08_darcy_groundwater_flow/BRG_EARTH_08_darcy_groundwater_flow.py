"""Darcy Saturated Porous Media Flux Law
Domain: earth | CatCore: CAT-COMP-08 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
def darcy(K,dh,dl): return -K*(dh/dl)
def selftest(): assert abs(darcy(1e-4,-5,100)-5e-6)<1e-15

if __name__ == "__main__":
    selftest()
