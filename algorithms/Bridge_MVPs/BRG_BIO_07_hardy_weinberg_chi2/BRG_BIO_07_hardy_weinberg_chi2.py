"""Hardy-Weinberg Equilibrium Allele Frequency & Chi-Square Test
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
def hw(a,ab,b):
    N=a+ab+b; p=(2*a+ab)/(2.0*N); q=1-p
    return p, sum((o-e)**2/e for o,e in zip((a,ab,b),(N*p*p,2*N*p*q,N*q*q)) if e>0)
def selftest(): p,c=hw(36,48,16); assert abs(p-0.6)<1e-12 and abs(c)<1e-12

if __name__ == "__main__":
    selftest()
