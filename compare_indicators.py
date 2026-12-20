"""Compare hospital efficiency across choices of patient and emergency care indicators."""

import itertools
import json
from statistics import mean
from typing import Any

from scipy.optimize import linprog

from ccr_output import solve_output_oriented_ccr_with_slacks
from hospital_data import ALL_OUTPUTS, INPUTS, RECORDS, ROOT, TARGET, positive_peers


def output_combinations() -> list[tuple[str, ...]]:
    output_names = [name for name, _label in ALL_OUTPUTS]
    combos: list[tuple[str, ...]] = []
    for size in range(1, 6):
        combos.extend(itertools.combinations(output_names, size))
    return combos


def solve_input_oriented_ccr(records: list[dict[str, Any]], outputs: tuple[str, ...], dmu_index: int) -> dict[str, Any]:
    target = records[dmu_index]
    n = len(records)

    # Variables are [lambda_1, ..., lambda_n, theta].
    c = [0.0] * n + [1.0]
    a_ub: list[list[float]] = []
    b_ub: list[float] = []

    for col in INPUTS:
        a_ub.append([float(record[col]) for record in records] + [-float(target[col])])
        b_ub.append(0.0)

    for col in outputs:
        a_ub.append([-float(record[col]) for record in records] + [0.0])
        b_ub.append(-float(target[col]))

    result = linprog(
        c,
        A_ub=a_ub,
        b_ub=b_ub,
        bounds=[(0.0, None)] * (n + 1),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(f"CCR failed for {target['dmu']} with outputs={outputs}: {result.message}")

    lambdas = [float(value) for value in result.x[:n]]
    theta = float(result.x[-1])
    return {
        "dmu": target["dmu"],
        "score": theta,
        "peers": positive_peers(records, lambdas),
    }


def compare_groups(scenarios: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Compare the target's mean scores with and without each indicator."""
    comparisons = []
    for name, label in ALL_OUTPUTS:
        included, excluded = [], []
        for case in scenarios:
            group = included if name in case["outputs"] else excluded
            group.append(case["scores"][TARGET])
        with_mean, without_mean = mean(included), mean(excluded)
        comparisons.append({
            "indicator": name,
            "label": label,
            "count_with": len(included),
            "count_without": len(excluded),
            "mean_with": with_mean,
            "mean_without": without_mean,
            "difference": with_mean - without_mean,
        })
    return sorted(comparisons, key=lambda row: row["difference"], reverse=True)


def run() -> dict[str, Any]:
    baseline = [solve_output_oriented_ccr_with_slacks(i) for i in range(len(RECORDS))]
    scores = {r["dmu"]: r["phase1_radial"]["score"] for r in baseline}
    target = next(r["phase1_radial"] for r in baseline if r["dmu"] == TARGET)
    scenarios = []
    for outputs in output_combinations():
        scenario_scores = {
            record["dmu"]: solve_input_oriented_ccr(RECORDS, outputs, i)["score"]
            for i, record in enumerate(RECORDS)
        }
        scenarios.append({"outputs": list(outputs), "scores": scenario_scores})

    summary = {
        "target": TARGET,
        "baseline_score": target["score"],
        "baseline_rank": 1 + sum(s > target["score"] + 1e-7 for s in scores.values()),
        "peers": target["peers"],
        "projected_outputs": target["radial_projected_outputs"],
        "baseline_scores": dict(sorted(scores.items(), key=lambda item: -round(item[1], 10))),
        "scenario_count": len(scenarios),
        "highest_score": max(case["scores"][TARGET] for case in scenarios),
        "comparisons": compare_groups(scenarios),
    }
    return {"summary": summary, "baseline": baseline, "scenarios": scenarios}


if __name__ == "__main__":
    results = run()
    folder = ROOT / "outputs"
    folder.mkdir(exist_ok=True)
    for name, data in results.items():
        text = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
        (folder / f"{name}.json").write_text(text + "\n", encoding="utf-8")

    summary = results["summary"]
    print(f"{TARGET}　基本分析 {summary['baseline_score']:.4f}（{summary['baseline_rank']}位）")
    print(f"{summary['scenario_count']}通りの比較　指標を含む平均 / 含まない平均 / 差")
    for row in summary["comparisons"]:
        print(f"{row['mean_with']:.4f} / {row['mean_without']:.4f} / "
              f"{row['difference']:+.4f}　{row['label']}")
