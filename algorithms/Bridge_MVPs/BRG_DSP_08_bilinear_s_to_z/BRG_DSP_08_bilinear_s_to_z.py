"""Tustin Bilinear Transform (Laplace s-Plane -> Digital z-Plane)
Domain: dsp | CatCore: CAT-COMP-01 | X4S L1: engineering_energy_robotics_and_built_systems
License: MIT-NC
"""
def bilinear_lp(wc, fs): k=2.0*fs; b0=wc/(k+wc); return (b0,b0),(1.0,(wc-k)/(k+wc))
def selftest():
    b,a=bilinear_lp(100.0,1000.0); assert abs(sum(b)/sum(a)-1.0)<1e-12 and abs(a[1])<1.0

if __name__ == "__main__":
    selftest()
