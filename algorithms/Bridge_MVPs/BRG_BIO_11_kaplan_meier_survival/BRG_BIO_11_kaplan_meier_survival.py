"""Kaplan-Meier Product-Limit Survival Estimator
Domain: bio | CatCore: CAT-COMP-05 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
def km(ts,es):
    od=sorted(zip(ts,es)); n,s,out,i=len(od),1.0,[],0
    while i<len(od):
        t=od[i][0]; d=c=0
        while i<len(od) and od[i][0]==t:
            if od[i][1]: d+=1
            else: c+=1
            i+=1
        if d>0: s*=(1-d/n); out.append((t,s))
        n-=(d+c)
    return out
def selftest(): c=km([1,2,3,4],[1,0,1,1]); assert abs(c[0][1]-0.75)<1e-12 and abs(c[1][1]-0.375)<1e-12 and abs(c[2][1])<1e-12

if __name__ == "__main__":
    selftest()
