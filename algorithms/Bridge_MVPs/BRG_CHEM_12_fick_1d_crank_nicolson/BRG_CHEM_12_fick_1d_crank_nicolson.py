#!/usr/bin/env python3
"""BRG_CHEM_12_fick_1d_crank_nicolson — 1D Fick Diffusion Implicit Crank-Nicolson Solver (Neumann Zero-Flux BCs, Thomas Tridiagonal Algorithm).
Domain: matter_physical_chemical_and_materials_sciences | CatCore Isomorphism: CAT-COMP-08
License: MITNC-1.0 (Clean-Room Implementation)
"""
from __future__ import annotations


def thomas_solve(a: list[float], b: list[float], c: list[float], d: list[float]) -> list[float]:
    n = len(b)
    cp = [0.0] * n
    dp = [0.0] * n
    cp[0] = c[0] / b[0]
    dp[0] = d[0] / b[0]
    for i in range(1, n):
        denom = b[i] - a[i] * cp[i - 1]
        cp[i] = c[i] / denom if i < n - 1 else 0.0
        dp[i] = (d[i] - a[i] * dp[i - 1]) / denom
    x = [0.0] * n
    x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def fick_crank_nicolson(u0: list[float], r: float, steps: int) -> list[float]:
    """Advance u_t = D u_xx with Neumann zero-flux BCs via implicit Crank-Nicolson (unconditionally stable for any r = D*dt/dx^2 > 0)."""
    u = list(u0)
    n = len(u)
    alpha = 0.5 * r
    a = [-alpha] * n
    b = [1.0 + 2.0 * alpha] * n
    c = [-alpha] * n
    a[0] = 0.0
    c[-1] = 0.0
    # Zero-flux Neumann BCs: u[-1] = u[0], u[n] = u[n-1]
    b[0] = 1.0 + alpha
    b[-1] = 1.0 + alpha
    for _ in range(steps):
        rhs = [0.0] * n
        rhs[0] = (1.0 - alpha) * u[0] + alpha * u[1]
        for i in range(1, n - 1):
            rhs[i] = alpha * u[i - 1] + (1.0 - 2.0 * alpha) * u[i] + alpha * u[i + 1]
        rhs[-1] = alpha * u[-2] + (1.0 - alpha) * u[-1]
        u = thomas_solve(a, b, c, rhs)
    return u


def selftest() -> None:
    u0 = [0.0] * 11
    u0[5] = 1.0
    # Test r = 2.0 > 0.5 (explicit FTCS would blow up; implicit Crank-Nicolson is unconditionally stable & mass-conserving!)
    u = fick_crank_nicolson(u0, r=2.0, steps=20)
    assert abs(sum(u) - 1.0) < 1e-12, f"Mass not conserved: {sum(u)}"
    assert all(x >= -1e-12 for x in u) and u[5] < 0.5 and abs(u[4] - u[6]) < 1e-12


if __name__ == "__main__":
    selftest()
    print("PASS: BRG_CHEM_12_fick_1d_crank_nicolson")
