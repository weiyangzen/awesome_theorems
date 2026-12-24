"""Coriolis Parameter & Geostrophic Wind Balance
Domain: earth | CatCore: CAT-COMP-08 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
import math
def cor_f(lat): return 2*7.2921159e-5*math.sin(math.radians(lat))
def geo_v(dp,rho,lat): return abs(dp)/(rho*abs(cor_f(lat)))
def selftest(): assert abs(cor_f(0))<1e-15 and 1e-4<cor_f(45)<1.05e-4 and geo_v(1e-3,1.225,45)>5

if __name__ == "__main__":
    selftest()
