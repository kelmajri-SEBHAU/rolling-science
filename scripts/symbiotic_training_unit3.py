#!/usr/bin/env python3
"""Reproduce the exploratory calculations for symbiotic-training Unit 3.

All parameters are synthetic structural test values, not empirical estimates.
"""
from __future__ import annotations
import math

A0 = 100.0
THETA = 40.0
WEIGHT = 4.0
P_E = math.cos(math.radians(15.0)) ** 2
P_D = math.cos(math.radians(5.0)) ** 2
DELTA_E = 0.08
DELTA_D = 0.015
T_E = 1.0
T_D = 1.5
STEPS = (1, 6, 7, 11, 20, 30, 365)


def state(n: int, p: float, delta: float, step_days: float) -> dict[str, float]:
    probability = p ** n
    remaining = A0 * (1.0 - delta) ** n
    loss = A0 - remaining
    breach = max(0.0, THETA - remaining)
    harm_load = loss + WEIGHT * breach
    expected_days = n * step_days / probability
    return {
        "probability": probability,
        "remaining": remaining,
        "loss": loss,
        "harm_load": harm_load,
        "expected_days": expected_days,
    }


def main() -> None:
    print("Synthetic parameters: pE=cos^2(15 deg), pD=cos^2(5 deg)")
    print("Time convention for BOTH paths: N * step_days / (p ** N)")
    print()
    print("N | P_E% | P_D% | UE_days | UD_days | R_E | H_E | R_D | H_D | UE_branches | UD_checks")
    for n in STEPS:
        e = state(n, P_E, DELTA_E, T_E)
        d = state(n, P_D, DELTA_D, T_D)
        branches = 2 ** n if n <= 63 else "2^" + str(n)
        checks = 2 * n
        print(
            f"{n:>3} | {100*e['probability']:>7.3f} | {100*d['probability']:>7.3f} | "
            f"{e['expected_days']:>10.3f} | {d['expected_days']:>10.3f} | "
            f"{e['remaining']:>7.3f} | {e['harm_load']:>8.3f} | "
            f"{d['remaining']:>7.3f} | {d['harm_load']:>8.3f} | "
            f"{branches!s:>12} | {checks:>9}"
        )

    crossing = math.log(T_D / T_E) / math.log(P_D / P_E)
    print()
    print(f"Continuous time-crossing N*: {crossing:.4f}")
    print("Integer comparison: UE faster at N=6; UD faster at N=7.")
    print(f"At N=365, P_D^N = {100 * P_D**365:.4f}% (path success probability).")
    print(f"At N=365, R_D = {A0 * (1-DELTA_D)**365:.6f} (remaining balance).")
    print(f"At delta_D=0.02, R_D = {A0 * (1-0.02)**365:.6f} (remaining balance).")
    print("The source claim '89.48% accuracy' is not defined or reproduced by these equations.")


if __name__ == "__main__":
    main()
