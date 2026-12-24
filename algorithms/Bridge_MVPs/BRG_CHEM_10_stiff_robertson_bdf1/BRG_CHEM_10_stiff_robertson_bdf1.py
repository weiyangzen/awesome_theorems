"""Mass-Conserving Implicit Euler Solver for Stiff 3-Species Kinetics
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
def kin_impl(c0,k1,k2,dt,n):
    a,b,c=c0
    for _ in range(n): a=a/(1+k1*dt); b=(b+k1*dt*a)/(1+k2*dt); c=c+k2*dt*b
    return a,b,c
def selftest(): a,b,c=kin_impl((1,0,0),100,0.5,0.05,40); assert abs(a+b+c-1)<1e-12 and c>0.5

if __name__ == "__main__":
    selftest()
