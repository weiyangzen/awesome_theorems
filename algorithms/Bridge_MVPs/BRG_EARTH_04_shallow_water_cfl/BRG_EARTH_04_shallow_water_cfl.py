#!/usr/bin/env python3
"""BRG_EARTH_04_shallow_water_cfl — 1D Shallow-Water Gravity-Wave Speed & Courant-Friedrichs-Lewy (CFL) Stability Condition.
Domain: earth_planetary_environmental_and_space_sciences | CatCore Isomorphism: CAT-COMP-06
License: MITNC-1.0 (Clean-Room Implementation)
"""
from __future__ import annotations
import math


def shallow_water_cfl(H: float, dx: float, dt: float, u_adv: float = 0.0, g: float = 9.81) -> tuple[float, float, bool]:
    """Return (wave_speed c = sqrt(g*H), Courant number CFL = (|u_adv|+c)*dt/dx, is_cfl_stable)."""
    c = math.sqrt(g * H)
    cfl = (abs(u_adv) + c) * dt / dx
    return c, cfl, (cfl <= 1.0)


def selftest() -> None:
    c, cfl_ok, stable = shallow_water_cfl(H=4000.0, dx=1000.0, dt=4.0)
    assert abs(c - math.sqrt(9.81 * 4000.0)) < 1e-9
    assert stable and abs(cfl_ok - c * 4.0 / 1000.0) < 1e-12
    _, cfl_bad, unstable = shallow_water_cfl(H=4000.0, dx=1000.0, dt=10.0)
    assert (not unstable) and cfl_bad > 1.0


if __name__ == "__main__":
    selftest()
    print("PASS: BRG_EARTH_04_shallow_water_cfl")
