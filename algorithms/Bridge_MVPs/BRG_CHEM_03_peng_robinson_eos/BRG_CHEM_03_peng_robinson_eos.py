"""Peng-Robinson Cubic Equation of State Pressure Solver
Domain: chem | CatCore: CAT-COMP-05 | X4S L1: matter_physical_chemical_and_materials_sciences
License: MIT-NC
"""
import math
R=8.314462618
def pr_p(T,Vm,Tc,Pc,w):
    k=0.37464+1.54226*w-0.26992*w*w; al=(1+k*(1-math.sqrt(T/Tc)))**2
    a=0.45724*(R*Tc)**2/Pc*al; b=0.07780*R*Tc/Pc
    return R*T/(Vm-b)-a/(Vm*(Vm+b)+b*(Vm-b))
def selftest(): assert abs(pr_p(300,10,190.56,4.599e6,0.011)-R*300/10)/(R*300/10)<1e-3

if __name__ == "__main__":
    selftest()
