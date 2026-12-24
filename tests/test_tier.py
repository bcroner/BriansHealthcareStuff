# SPDX-License-Identifier: AGPL-3.0-or-later
"""Run with: python3 -m unittest discover tests"""
import copy, os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tier

class TestTier(unittest.TestCase):
    def setUp(self):
        self.d = tier.load()
        with open(os.path.join(ROOT, "docs", "TIER-10K.md")) as f:
            self.doc = f.read()

    def test_checks_pass(self):
        self.assertEqual(tier.check(self.d), [])

    def test_places_add_up(self):
        u = tier.upfront(self.d)
        self.assertAlmostEqual(sum(tier.by_place(self.d).values()), u["items"] + u["allowances"])

    def test_hot_car_rule_catches_aed(self):
        d = copy.deepcopy(self.d)
        next(i for i in d["items"] if i["id"] == "aed")["place"] = "car"
        self.assertTrue(any("aed" in p for p in tier.check(d)))

    def test_over_budget_is_caught(self):
        d = copy.deepcopy(self.d)
        d["items"][0]["now"] = 9000
        self.assertIn("upfront total is over the ceiling", tier.check(d))

    def test_document_matches_data(self):
        nums = [tier.upfront(self.d, p)[k] for p in ("now", "list") for k in ("total", "tax")]
        nums += [tier.upfront(self.d)["left"], *tier.by_place(self.d).values()]
        for kw in ({}, {"premium": "full_premium"}):
            m = tier.monthly(self.d, **kw)
            nums += [m["Total"], abs(m["Left under the ceiling"]), m["Health insurance premium"], m["Replacement reserve"]]
        nums.append(tier.monthly(self.d, "full_premium", False)["Left under the ceiling"])
        for n in nums:
            self.assertIn(f"${n:,.2f}", self.doc)
        for name, _, q, p, _ in self.d["allowances"]:
            self.assertIn(f"| ${q * p:,} |", self.doc, name)

if __name__ == "__main__":
    unittest.main()
