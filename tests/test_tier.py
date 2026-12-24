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

    def test_core_is_bought_once(self):
        one = sum(tier.upfront(self.d, [p])["subtotal"] for p in self.d["packages"])
        core = sum(l[1] * l[3] for l in tier.lines(self.d, ["core"]))
        self.assertAlmostEqual(tier.upfront(self.d, list(self.d["packages"]))["subtotal"], one - 2 * core)

    def test_over_budget_is_caught(self):
        d = copy.deepcopy(self.d)
        d["packages"]["room"]["items"][0]["list"] = 9000
        self.assertIn("room: over the ceiling", tier.check(d))

    def test_document_matches_data(self):
        for line in tier.markdown(self.d).splitlines():
            self.assertIn(line, self.doc)
        self.assertIn(tier.usd(tier.upfront(self.d, list(self.d["packages"]))["total"]), self.doc)
        self.assertIn(tier.usd(-tier.monthly(self.d, "room", "full_premium", False)["Left under the ceiling"]), self.doc)

if __name__ == "__main__":
    unittest.main()
