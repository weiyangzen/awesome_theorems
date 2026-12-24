"""Levinson-Durbin Toeplitz Recursion for AR(p) Spectral Estimation
Domain: dsp | CatCore: CAT-COMP-01 | X4S L1: formal_computational_and_inference_sciences
License: MIT-NC
"""
def levinson_durbin(r):
    p=len(r)-1; a=[1.0]+[0.0]*p; e=float(r[0])
    for k in range(1,p+1):
        kap=-(r[k]+sum(a[j]*r[k-j] for j in range(1,k)))/e; ap=list(a)
        for j in range(1,k): a[j]=ap[j]+kap*ap[k-j]
        a[k]=kap; e*=(1.0-kap*kap)
    return a[1:], e
def selftest():
    c,e=levinson_durbin([0.6**k/0.64 for k in range(3)]); assert abs(c[0]+0.6)<1e-12 and abs(e-1.0)<1e-12

if __name__ == "__main__":
    selftest()
