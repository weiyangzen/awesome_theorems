"""Planetary Radiative Energy Balance & Greenhouse Equilibrium Temperature
Domain: earth | CatCore: CAT-COMP-05 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
def eq_temp(S0=1361.0,alb=0.30,em=0.612): return (((1-alb)*S0/4.0)/(em*5.670374419e-8))**0.25
def selftest(): assert 254<eq_temp(em=1.0)<256 and 287<eq_temp(em=0.612)<289

if __name__ == "__main__":
    selftest()
