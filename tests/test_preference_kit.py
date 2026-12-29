import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import preference_kit as pk  # noqa: E402

RECORDS = pk.read_jsonl(ROOT / "examples" / "lawyer_reviewed.jsonl")


def by_id(rid):
    return copy.deepcopy(next(r for _, r in RECORDS if r["id"] == rid))


class PreferenceKitTest(unittest.TestCase):
    def test_lawyer_reviewed_records_are_valid(self):
        self.assertEqual(len(RECORDS), 28)
        for _, rec in RECORDS:
            self.assertEqual(pk.validate_record(rec), [], rec["id"])
            self.assertEqual(rec["review_status"], "lawyer_reviewed")
            self.assertIn(rec["reviewer"]["reviewer_id"], {"R1", "R2", "R3"})

    def test_both_wrong_needs_a_rewrite(self):
        rec = by_id("radiif-pref-001")
        rec["choice"] = "both_wrong"
        self.assertIn("$.rewrite: required when choice is both_wrong", pk.validate_record(rec))

    def test_choice_must_follow_rubric_order_when_criteria_are_given(self):
        rec = by_id("radiif-pref-001")
        rec["criteria"] = {"outcome": "B", "citation": "B", "jurisdiction_deadlines": "tie", "limits": "tie", "clarity": "A"}
        self.assertEqual(pk.validate_record(rec), [])
        rec["choice"] = "A"
        self.assertTrue(any("contradicts the rubric order" in e for e in pk.validate_record(rec)))

    def test_unknown_field_is_rejected(self):
        rec = by_id("radiif-pref-001")
        rec["reviewer_name"] = "x"
        self.assertIn("$.reviewer_name: not allowed", pk.validate_record(rec))

    def test_agreement_and_kappa(self):
        second = copy.deepcopy(RECORDS)
        second[0][1]["choice"] = "A"
        result = pk.agreement(RECORDS, second)
        self.assertEqual(result["shared_records"], 28)
        self.assertAlmostEqual(result["fields"]["choice"]["percent_agreement"], round(27 / 28, 3), places=3)
        self.assertEqual(pk.cohen_kappa(["A", "B"], ["A", "B"]), 1.0)

    def test_gold_scores(self):
        self.assertEqual(pk.gold_scores(RECORDS), {
            "R1": {"gold_items": 4, "correct": 4, "accuracy": 1.0},
            "R2": {"gold_items": 2, "correct": 2, "accuracy": 1.0},
        })

    def test_exports(self):
        dpo = pk.export_dpo(RECORDS)
        self.assertEqual(len(dpo), 22)  # the 6 gold trap items are left out
        self.assertTrue(all(d["chosen"] != d["rejected"] for d in dpo))
        self.assertEqual(pk.export_sft(RECORDS), [])


if __name__ == "__main__":
    unittest.main()
