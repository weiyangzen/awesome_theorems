"""Seismic P-Wave Snell Critical Refraction Angle
Domain: earth | CatCore: CAT-COMP-08 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
import math
def crit_deg(v1,v2): return math.degrees(math.asin(v1/v2))
def selftest(): assert abs(crit_deg(6,8)-48.59037789)<1e-5

if __name__ == "__main__":
    selftest()
