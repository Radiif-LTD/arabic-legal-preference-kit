import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import preference_kit as pk  # noqa: E402

SAMPLE = pk.read_jsonl(ROOT / "examples" / "sample.jsonl")


class PreferenceKitTest(unittest.TestCase):
    def test_sample_records_are_valid(self):
        for _, rec in SAMPLE:
            self.assertEqual(pk.validate_record(rec), [], rec["id"])

    def test_both_wrong_needs_a_rewrite(self):
        rec = copy.deepcopy(SAMPLE[1][1])
        del rec["rewrite"]
        self.assertIn("$.rewrite: required when choice is both_wrong", pk.validate_record(rec))

    def test_choice_must_follow_rubric_order(self):
        rec = copy.deepcopy(SAMPLE[0][1])
        rec["choice"] = "A"  # outcome says B, so A contradicts the rubric
        self.assertTrue(any("contradicts the rubric order" in e for e in pk.validate_record(rec)))

    def test_unknown_field_is_rejected(self):
        rec = copy.deepcopy(SAMPLE[0][1])
        rec["phone"] = "000"
        self.assertIn("$.phone: not allowed", pk.validate_record(rec))

    def test_agreement_and_kappa(self):
        second = copy.deepcopy(SAMPLE)
        second[0][1]["choice"] = "tie"
        result = pk.agreement(SAMPLE, second)
        self.assertEqual(result["shared_records"], 3)
        self.assertAlmostEqual(result["fields"]["choice"]["percent_agreement"], 0.667, places=3)
        self.assertEqual(pk.cohen_kappa(["A", "B"], ["A", "B"]), 1.0)

    def test_gold_scores(self):
        self.assertEqual(pk.gold_scores(SAMPLE), {"R-01": {"gold_items": 1, "correct": 1, "accuracy": 1.0}})

    def test_exports(self):
        dpo = pk.export_dpo(SAMPLE)
        self.assertEqual([d["id"] for d in dpo], ["demo-001"])  # tie/both_wrong and gold excluded
        self.assertIn("فقرتان قصيرتان", dpo[0]["chosen"])
        sft = pk.export_sft(SAMPLE)
        self.assertEqual([s["id"] for s in sft], ["demo-002"])


if __name__ == "__main__":
    unittest.main()
