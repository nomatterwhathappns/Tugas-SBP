import json
import unittest
from pathlib import Path

from core.bayes import diagnose, KnowledgeBaseError


ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "data" / "knowledge_base.json").open(encoding="utf-8") as file:
    KB = json.load(file)


class TestBayesDiagnosis(unittest.TestCase):
    def test_ransomware_signature_symptom(self):
        result = diagnose(["E5"], KB)
        self.assertEqual(result[0]["id"], "RANSOMWARE")

    def test_adware_related_symptoms(self):
        result = diagnose(["E2", "E3"], KB)
        self.assertEqual(result[0]["id"], "ADWARE")

    def test_spyware_related_symptom(self):
        result = diagnose(["E6"], KB)
        self.assertEqual(result[0]["id"], "SPYWARE")

    def test_worm_related_symptom(self):
        result = diagnose(["E10"], KB)
        self.assertEqual(result[0]["id"], "WORM")

    def test_posterior_sums_to_one(self):
        result = diagnose(["E1", "E4", "E8"], KB)
        self.assertAlmostEqual(sum(item["probability"] for item in result), 1.0)

    def test_empty_symptoms_rejected(self):
        with self.assertRaises(ValueError):
            diagnose([], KB)

    def test_unknown_symptom_rejected(self):
        with self.assertRaises(ValueError):
            diagnose(["E999"], KB)

    def test_duplicate_symptom_rejected(self):
        with self.assertRaises(ValueError):
            diagnose(["E2", "E2"], KB)

    def test_invalid_prior_sum_rejected(self):
        broken = dict(KB)
        broken["priors"] = dict(KB["priors"])
        broken["priors"]["TROJAN"] = 0.5
        with self.assertRaises(KnowledgeBaseError):
            diagnose(["E1"], broken)


if __name__ == "__main__":
    unittest.main()
