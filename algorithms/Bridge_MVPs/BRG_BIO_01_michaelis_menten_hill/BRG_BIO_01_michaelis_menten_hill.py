"""Michaelis-Menten & Cooperative Hill Enzyme Kinetics
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
def hill(S,Vm,K,n=1.0): return Vm*(S**n)/(K**n+S**n)
def selftest(): assert abs(hill(2,10,2,1)-5)<1e-12 and abs(hill(2,10,2,4)-5)<1e-12

if __name__ == "__main__":
    selftest()
