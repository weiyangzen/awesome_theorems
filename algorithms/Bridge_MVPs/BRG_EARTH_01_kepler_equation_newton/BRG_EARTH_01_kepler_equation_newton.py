"""Kepler Elliptic Orbit Equation M = E - e sin(E) Newton Solver
Domain: earth | CatCore: CAT-COMP-06 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
import math
def kepler(M,e):
    E=M if e<0.8 else math.pi
    for _ in range(30):
        f=E-e*math.sin(E)-M
        if abs(f)<1e-13: break
        E-=f/(1-e*math.cos(E))
    return E
def selftest(): assert all(abs(kepler(1.234,e)-e*math.sin(kepler(1.234,e))-1.234)<1e-12 for e in (0.0,0.25,0.85))

if __name__ == "__main__":
    selftest()
