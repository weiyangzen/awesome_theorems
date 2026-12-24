"""Van der Waals Critical Point & Universal Critical Compressibility Zc=3/8
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
def vdw_crit(a,b,R=8.314462618): Vc=3*b; Pc=a/(27*b*b); Tc=8*a/(27*R*b); return Tc,Pc,Vc,Pc*Vc/(R*Tc)
def selftest(): assert abs(vdw_crit(0.3658,4.267e-5)[3]-0.375)<1e-12

if __name__ == "__main__":
    selftest()
