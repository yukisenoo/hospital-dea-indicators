"""Load the hospital observations and identify peers with positive weights."""

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "data" / "hospitals.json").read_text(encoding="utf-8"))
TARGET = DATA["target"]
RECORDS = DATA["records"]
INPUTS = DATA["inputs"]
OUTPUTS = ["inpatient_day_avg", "outpatient_day_avg"]
ALL_OUTPUTS = [(col["name"], col["label"]) for col in DATA["outputs_all"]]


def positive_peers(records: list[dict[str, Any]], lambdas: list[float]) -> list[dict[str, float | str]]:
    return [
        {"dmu": record["dmu"], "lambda": float(value)}
        for record, value in zip(records, lambdas)
        if value > 1e-7
    ]
