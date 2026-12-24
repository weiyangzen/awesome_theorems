"""Goldman-Hodgkin-Katz Membrane Resting Potential Equation
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
import math
R,F=8.314462618,96485.33212
def ghk(pk,pna,pcl,ko,ki,nao,nai,clo,cli,T=310.15): return 1000*(R*T/F)*math.log((pk*ko+pna*nao+pcl*cli)/(pk*ki+pna*nai+pcl*clo))
def selftest(): assert -80<ghk(1,0.04,0.45,5,140,145,12,110,4)<-60

if __name__ == "__main__":
    selftest()
