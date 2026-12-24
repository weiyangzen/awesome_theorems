"""Oral Pharmacokinetics Bateman Function & AUC Conservation
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
import math
def bateman(t,D,F,V,ka,ke): return (F*D*ka/(V*(ka-ke)))*(math.exp(-ke*t)-math.exp(-ka*t))
def selftest(): assert abs(sum(bateman(i*0.01,100,0.8,10,1.5,0.2)*0.01 for i in range(6000))-40.0)<0.05

if __name__ == "__main__":
    selftest()
