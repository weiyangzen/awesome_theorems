"""1D Discrete Kalman Filter & Riccati Covariance Convergence
Domain: dsp | CatCore: CAT-COMP-03 | X4S L1: engineering_energy_robotics_and_built_systems
License: MIT-NC
"""
def kalman_1d(obs, q=0.05, r=0.5):
    x,p=0.0,1.0; out=[]
    for z in obs: pp=p+q; k=pp/(pp+r); x=x+k*(z-x); p=(1-k)*pp; out.append(x)
    return out, p
def selftest():
    est,p=kalman_1d([5.0]*30); assert abs(est[-1]-5.0)<1e-3 and p<0.2

if __name__ == "__main__":
    selftest()
