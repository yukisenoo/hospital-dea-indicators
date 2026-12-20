"""Estimate the joint increase in inpatient and outpatient volumes, then maximize slacks."""

from functools import partial
from typing import Any

from scipy.optimize import linprog

from hospital_data import INPUTS, OUTPUTS, RECORDS, positive_peers as select_peers

positive_peers = partial(select_peers, RECORDS)


def project(cols: list[str], lambdas: list[float]) -> dict[str, float]:
    return {
        col: sum(float(record[col]) * lambdas[i] for i, record in enumerate(RECORDS))
        for col in cols
    }


def solve_output_phase1(dmu_index: int) -> dict[str, Any]:
    target = RECORDS[dmu_index]
    n = len(RECORDS)

    # Variables are [lambda_1, ..., lambda_n, phi].
    # Maximize phi by minimizing -phi.
    c = [0.0] * n + [-1.0]
    a_ub: list[list[float]] = []
    b_ub: list[float] = []

    for col in INPUTS:
        a_ub.append([float(record[col]) for record in RECORDS] + [0.0])
        b_ub.append(float(target[col]))

    for col in OUTPUTS:
        a_ub.append([-float(record[col]) for record in RECORDS] + [float(target[col])])
        b_ub.append(0.0)

    result = linprog(
        c,
        A_ub=a_ub,
        b_ub=b_ub,
        bounds=[(0.0, None)] * n + [(1.0, None)],
        method="highs",
    )
    if not result.success:
        raise RuntimeError(f"output CCR phase 1 failed for {target['dmu']}: {result.message}")

    lambdas = [float(value) for value in result.x[:n]]
    phi = float(result.x[-1])
    return {
        "phi": phi,
        "score": 1.0 / phi,
        "lambdas": lambdas,
        "peers": positive_peers(lambdas),
        "radial_projected_outputs": {
            col: phi * float(target[col])
            for col in OUTPUTS
        },
    }


def solve_output_phase2(dmu_index: int, phi: float) -> dict[str, Any]:
    target = RECORDS[dmu_index]
    n = len(RECORDS)
    m = len(INPUTS)
    s = len(OUTPUTS)

    # Variables are [lambda_1..lambda_n, s_minus_1..s_minus_m, s_plus_1..s_plus_s].
    # Fix phase-1 phi and maximize normalized input/output slacks.
    c = (
        [0.0] * n
        + [-1.0 / float(target[col]) for col in INPUTS]
        + [-1.0 / float(target[col]) for col in OUTPUTS]
    )
    a_eq: list[list[float]] = []
    b_eq: list[float] = []

    for i, col in enumerate(INPUTS):
        row = [float(record[col]) for record in RECORDS]
        row += [0.0] * m
        row[n + i] = 1.0
        row += [0.0] * s
        a_eq.append(row)
        b_eq.append(float(target[col]))

    for r, col in enumerate(OUTPUTS):
        row = [float(record[col]) for record in RECORDS]
        row += [0.0] * m
        row += [0.0] * s
        row[n + m + r] = -1.0
        a_eq.append(row)
        b_eq.append(phi * float(target[col]))

    result = linprog(
        c,
        A_eq=a_eq,
        b_eq=b_eq,
        bounds=[(0.0, None)] * (n + m + s),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(f"output CCR phase 2 failed for {target['dmu']}: {result.message}")

    lambdas = [float(value) for value in result.x[:n]]
    input_slacks = {
        col: max(0.0, float(result.x[n + i]))
        for i, col in enumerate(INPUTS)
    }
    output_slacks = {
        col: max(0.0, float(result.x[n + m + r]))
        for r, col in enumerate(OUTPUTS)
    }
    projected_inputs = project(INPUTS, lambdas)
    projected_outputs = project(OUTPUTS, lambdas)
    return {
        "phi": phi,
        "score": 1.0 / phi,
        "lambdas": lambdas,
        "peers": positive_peers(lambdas),
        "input_slacks": input_slacks,
        "output_slacks": output_slacks,
        "projected_inputs": projected_inputs,
        "projected_outputs": projected_outputs,
        "input_reduction_pct": {
            col: input_slacks[col] / float(target[col])
            for col in INPUTS
        },
        "output_expansion_pct": {
            col: projected_outputs[col] / float(target[col]) - 1.0
            for col in OUTPUTS
        },
        "extra_output_slack_pct": {
            col: output_slacks[col] / float(target[col])
            for col in OUTPUTS
        },
    }


def solve_output_oriented_ccr_with_slacks(dmu_index: int) -> dict[str, Any]:
    phase1 = solve_output_phase1(dmu_index)
    phase2 = solve_output_phase2(dmu_index, float(phase1["phi"]))
    return {
        "dmu": RECORDS[dmu_index]["dmu"],
        "phase1_radial": phase1,
        "phase2_slack_max": phase2,
    }
