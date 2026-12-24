"""Windowed-Sinc FIR Low-Pass Filter (MA(q) Convolution Kernel)
Domain: dsp | CatCore: CAT-COMP-01 | X4S L1: engineering_energy_robotics_and_built_systems
License: MIT-NC
"""
import math
def design_fir_lowpass(n, fc):
    m=n-1; h=[(2*fc if abs(i-m/2)<1e-12 else math.sin(2*math.pi*fc*(i-m/2))/(math.pi*(i-m/2)))*(0.54-0.46*math.cos(2*math.pi*i/m)) for i in range(n)]
    s=sum(h); return [v/s for v in h]
def selftest():
    h=design_fir_lowpass(15,0.2); assert abs(sum(h)-1.0)<1e-12 and abs(h[0]-h[-1])<1e-12

if __name__ == "__main__":
    selftest()
