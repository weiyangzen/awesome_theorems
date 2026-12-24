"""5-Point Quadratic Savitzky-Golay Polynomial Preservation Filter
Domain: dsp | CatCore: CAT-COMP-01 | X4S L1: scientific_infrastructure_instrumentation_and_research_automation
License: MIT-NC
"""
def savgol5(y):
    c=[-3,12,17,12,-3]; o=list(y)
    for i in range(2,len(y)-2): o[i]=sum(c[j]*y[i-2+j] for j in range(5))/35.0
    return o
def selftest():
    y=[2*t*t-3*t+5 for t in range(10)]; s=savgol5(y); assert all(abs(s[i]-y[i])<1e-12 for i in range(2,8))

if __name__ == "__main__":
    selftest()
