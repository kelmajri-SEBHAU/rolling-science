#!/usr/bin/env python3
"""Audit the written bargaining equations for exploratory Unit 4.

This reproduces the stated formulas and flags source values that do not follow.
The 40-round population simulation is intentionally not fabricated: its transition
rules are missing from the handoff.
"""
from __future__ import annotations

DELTA = 0.20
THETA = 4.0
WEIGHT = 4.0
H_MAX = 2.0
D_A = 0.0
D_H = 2.0


def metrics(b: float) -> dict[str, float]:
    r = 10.0 - b
    t = (1.0 - DELTA) * b
    loss = DELTA * b
    breach = max(0.0, THETA - r)
    h = loss + WEIGHT * breach
    u_h = 5.0 + 3.5 * t - 0.9 * b - 0.3 * loss
    u_a = 1.6 * b
    nash = (u_h - D_H) * (u_a - D_A)
    return {"b": b, "R": r, "T": t, "L": loss, "H": h,
            "U_H": u_h, "U_A": u_a, "Nash": nash}


def main() -> None:
    cases = (("Utilitarian claim", 10.0), ("Traditional Nash claim", 8.83),
             ("Harm-constrained claim", 6.0))
    print("b | R | T | L | H | U_H(recomputed) | U_A(recomputed) | Nash product")
    for label, b in cases:
        m = metrics(b)
        print(f"{label}: " + " | ".join(f"{m[k]:.4f}" for k in
              ("b", "R", "T", "L", "H", "U_H", "U_A", "Nash")))

    # With the written equations, U_H=5+1.84b and U_A=1.6b.
    # Both utilitarian sum and Nash product are increasing on [0,10].
    unconstrained = metrics(10.0)
    constrained = metrics(6.0)  # R >= theta implies b <= 6.
    print()
    print(f"Written-formula utilitarian maximum on [0,10]: b=10, H={unconstrained['H']:.2f}")
    print(f"Written-formula Nash maximum on [0,10]: b=10, Nash={unconstrained['Nash']:.2f}")
    print(f"With R >= theta=4, maximum feasible b=6, H={constrained['H']:.2f}")
    print()
    print("The reported U_H values 5.30, 5.83, and 6.91 do not follow from the written formula.")
    print("The reported interior Nash solution b=8.83 does not follow from the written objective.")
    print("The 40-round population results are NOT reproducible: transition/escalation/audit rules are absent.")
    print(f"Check only: P(at least one | p=1.55%, M=10) = {100*(1-(1-0.0155)**10):.3f}%")


if __name__ == "__main__":
    main()
