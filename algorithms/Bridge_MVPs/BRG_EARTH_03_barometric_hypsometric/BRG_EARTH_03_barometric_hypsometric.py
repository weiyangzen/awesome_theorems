"""Hydrostatic Tropospheric Lapse-Rate Atmospheric Pressure Profile
Domain: earth | CatCore: CAT-COMP-08 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
def p_trop(z): return 101325.0*(1-0.0065*z/288.15)**(9.80665/(287.05*0.0065))
def selftest(): assert abs(p_trop(0)-101325)<1e-9 and 49000<p_trop(5500)<52000

if __name__ == "__main__":
    selftest()
