import json
import unittest

from compare_indicators import run
from hospital_data import ALL_OUTPUTS, OUTPUTS, ROOT, TARGET


class HospitalAnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        results = run()
        cls.summary = results["summary"]
        cls.cases = {tuple(c["outputs"]): c["scores"] for c in results["scenarios"]}
        cls.expected = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))

    def test_patient_volumes(self) -> None:
        self.assertEqual(self.summary["baseline_rank"], 21)
        self.assertAlmostEqual(self.summary["baseline_score"], 0.840149831)
        self.assertEqual(
            {peer["dmu"] for peer in self.summary["peers"]},
            {"順天堂大学医学部附属順天堂医院", "東海大学医学部付属病院"},
        )
        for key, value in self.expected["projected_outputs"].items():
            self.assertAlmostEqual(self.summary["projected_outputs"][key], value)

    def test_input_and_output_scores_agree(self) -> None:
        baseline = self.summary["baseline_scores"]
        self.assertEqual(len(baseline), 23)
        self.assertEqual(sum(abs(score - 1) < 1e-7 for score in baseline.values()), 9)
        for name, score in self.expected["baseline_scores"].items():
            self.assertAlmostEqual(baseline[name], score)
            self.assertAlmostEqual(self.cases[tuple(OUTPUTS)][name], score)

    def test_all_combinations(self) -> None:
        self.assertEqual(self.summary["scenario_count"], 218)
        self.assertEqual(len(self.cases), 218)
        indicators = {name for name, _ in ALL_OUTPUTS}
        for outputs, scores in self.cases.items():
            self.assertTrue(1 <= len(outputs) <= 5)
            self.assertTrue(set(outputs) <= indicators)
            self.assertEqual(scores.keys(), self.expected["baseline_scores"].keys())
            self.assertTrue(all(0 < value <= 1 + 1e-7 for value in scores.values()))
        self.assertAlmostEqual(self.summary["highest_score"], 0.993488336)

    def test_ambulance_acceptances(self) -> None:
        combined = (*OUTPUTS, "ambulance_acceptances")
        self.assertAlmostEqual(self.cases[combined][TARGET], 0.947024873)
        top = self.summary["comparisons"][0]
        self.assertEqual(top["indicator"], "ambulance_acceptances")
        self.assertAlmostEqual(top["difference"], 0.130564881)

    def test_group_means(self) -> None:
        for actual, expected in zip(self.summary["comparisons"], self.expected["comparisons"], strict=True):
            self.assertEqual(actual["indicator"], expected["indicator"])
            self.assertEqual((actual["count_with"], actual["count_without"]), (99, 119))
            for key in ("mean_with", "mean_without", "difference"):
                self.assertAlmostEqual(actual[key], expected[key])
