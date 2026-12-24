"""Spherical Haversine Great-Circle Geodesic Distance
Domain: earth | CatCore: CAT-COMP-08 | X4S L1: cosmos_earth_environment_and_sustainability_sciences
License: MIT-NC
"""
import math
def hav(a1,o1,a2,o2,R=6371.0088):
    p1,p2=math.radians(a1),math.radians(a2); dp,dl=math.radians(a2-a1),math.radians(o2-o1)
    return 2*R*math.asin(math.sqrt(min(1.0,math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2)))
def selftest(): assert abs(hav(0,0,90,0)-math.pi*6371.0088/2)<1e-6

if __name__ == "__main__":
    selftest()
