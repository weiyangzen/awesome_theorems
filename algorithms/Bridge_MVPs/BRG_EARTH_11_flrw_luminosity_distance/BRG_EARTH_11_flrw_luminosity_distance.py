"""Flat Lambda-CDM FLRW Luminosity Distance Simpson Integrator
Domain: earth | CatCore: CAT-COMP-08 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
import math
def dl_mpc(z,H0=70.0,Om=0.3,n=200):
    f=lambda zp:1/math.sqrt(Om*(1+zp)**3+(1-Om)); h=z/n
    s=f(0)+f(z)+4*sum(f((2*i-1)*h) for i in range(1,n//2+1))+2*sum(f(2*i*h) for i in range(1,n//2))
    return (1+z)*(299792.458/H0)*(h/3)*s
def selftest(): assert 6580<dl_mpc(1.0)<6630

if __name__ == "__main__":
    selftest()
