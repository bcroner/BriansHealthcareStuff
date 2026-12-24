# SPDX-License-Identifier: AGPL-3.0-or-later
import copy, glob, json, os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "robot"))
import protocol as P

def load(n):
    with open(os.path.join(ROOT, "robot", "protocols", n + ".json")) as f:
        return json.load(f)

class TestProtocol(unittest.TestCase):
    def test_samples_are_valid_and_marked_unreviewed(self):
        for f in glob.glob(os.path.join(ROOT, "robot", "protocols", "*.json")):
            with open(f) as h:
                p = json.load(h)
            self.assertEqual(P.validate(p), [])
            self.assertIsNone(p["reviewed_by"])

    def test_unreviewed_never_runs_for_real(self):
        with self.assertRaises(P.Refused):
            P.run(load("kit-check"), lambda s: "ok", 1)

    def test_happy_path(self):
        out, log = P.run(load("kit-check"), lambda s: "ok", 1, simulation=True)
        self.assertEqual((out, len(log)), ("done", 4))

    def test_unlisted_answer_and_failure_hand_off(self):
        def broken(s):
            raise IOError("camera lost")
        for act in (lambda s: "maybe", lambda s: None, broken):
            out, log = P.run(load("kit-check"), act, 1, simulation=True)
            self.assertEqual((out, len(log)), ("handoff", 1))

    def test_level_limit(self):
        done = []
        out, _ = P.run(load("kit-check"), lambda s: done.append(s) or "ok", 0, simulation=True)
        self.assertEqual((out, done), ("handoff", []))

    def test_911_comes_before_the_aed(self):
        order = []
        ans = {"speak": "no response", "call": "connected", "aed": "delivered", "guide": "responders arrived"}
        P.run(load("unresponsive"), lambda s: order.append(s["id"]) or ans[s["id"]], 1, simulation=True)
        self.assertLess(order.index("call"), order.index("aed"))

    def test_loops_and_bad_targets_stop(self):
        p = load("kit-check"); p["steps"][0]["next"]["ok"] = "aed"; p["steps"] = p["steps"][:1]
        self.assertEqual(P.run(p, lambda s: "ok", 1, simulation=True)[0], "handoff")
        p["steps"][0]["next"]["ok"] = "nowhere"
        with self.assertRaises(P.Refused):
            P.run(p, lambda s: "ok", 1, simulation=True)

if __name__ == "__main__":
    unittest.main()
