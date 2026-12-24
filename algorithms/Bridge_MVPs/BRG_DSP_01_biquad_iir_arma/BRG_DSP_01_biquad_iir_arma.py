"""Direct-Form II Transposed Biquad IIR Filter (ARMA(2,2) Isomorphism)
Domain: dsp | CatCore: CAT-COMP-01 | X4S L1: engineering_energy_robotics_and_built_systems
License: MIT-NC
"""
def biquad_filter(x, b, a):
    b0,b1,b2=b; a0,a1,a2=a; b0,b1,b2,a1,a2=b0/a0,b1/a0,b2/a0,a1/a0,a2/a0; z1=z2=0.0; out=[]
    for xi in x:
        y=b0*xi+z1; z1=b1*xi-a1*y+z2; z2=b2*xi-a2*y; out.append(y)
    return out
def selftest():
    y=biquad_filter([1.0,0.0,0.0,0.0],(1.0,0.0,0.0),(1.0,-0.5,0.0))
    assert all(abs(y[n]-0.5**n)<1e-12 for n in range(4))

if __name__ == "__main__":
    selftest()
