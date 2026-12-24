"""Orthonormal 1D Haar Wavelet Transform & Parseval Energy Conservation
Domain: dsp | CatCore: CAT-COMP-02 | X4S L1: formal_computational_and_inference_sciences
License: MIT-NC
"""
import math
def haar_f(x): s=math.sqrt(0.5); return [(x[2*i]+x[2*i+1])*s for i in range(len(x)//2)],[(x[2*i]-x[2*i+1])*s for i in range(len(x)//2)]
def haar_i(a,d): s=math.sqrt(0.5); return [v for x,y in zip(a,d) for v in ((x+y)*s,(x-y)*s)]
def selftest():
    x=[1.0,4.0,-2.0,7.0,3.0,0.5,-1.5,2.0]; a,d=haar_f(x)
    assert abs(sum(v*v for v in x)-sum(v*v for v in a+d))<1e-12 and all(abs(u-v)<1e-12 for u,v in zip(x,haar_i(a,d)))

if __name__ == "__main__":
    selftest()
