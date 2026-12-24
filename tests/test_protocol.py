# SPDX-License-Identifier: AGPL-3.0-or-later
import glob, itertools, json, os, sys, unittest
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

    def test_chain_resumes_at_the_failed_step(self):
        seen = []
        first = lambda s: "ok" if s["id"] == "aed" else "unsure"
        second = lambda s: seen.append(s["id"]) or "ok"
        out, who, log = P.run_chain(load("kit-check"), [("bedside", 1, first), ("clinic", 1, second)], simulation=True)
        self.assertEqual((out, who, seen), ("done", "clinic", ["meds", "temp", "supplies"]))
        self.assertEqual(log[1]["robot"], "bedside")

    def test_chain_exhausted_tells_people(self):
        lost = lambda s: "unsure"
        out, who, log = P.run_chain(load("kit-check"), [("a", 1, lost), ("b", 4, lost)], simulation=True)
        self.assertEqual((out, who, log[-1]["step"]), ("unresolved", None, "tell_people"))

    def test_chain_cannot_skip_review(self):
        with self.assertRaises(P.Refused):
            P.run_chain(load("kit-check"), [("a", 1, lambda s: "ok")])

    def test_loops_and_bad_targets_stop(self):
        p = load("kit-check"); p["steps"][0]["next"]["ok"] = "aed"; p["steps"] = p["steps"][:1]
        self.assertEqual(P.run(p, lambda s: "ok", 1, simulation=True)[0], "handoff")
        p["steps"][0]["next"]["ok"] = "nowhere"
        with self.assertRaises(P.Refused):
            P.run(p, lambda s: "ok", 1, simulation=True)

def script(p, answers, seen):
    """Act out a protocol: listed answers where given, otherwise the first listed result."""
    def act(s):
        seen.append(s["id"])
        return answers.get(s["id"], next(iter(s.get("next", {"ok": 0}))))
    return act

def every():
    for f in sorted(glob.glob(os.path.join(ROOT, "robot", "protocols", "*.json"))):
        with open(f, encoding="utf-8") as h:
            yield json.load(h)

def go(p, answers):
    seen = []
    return P.run(p, script(p, answers, seen), 4, simulation=True, have=p["needs"]) + (seen,)

class TestHomeCare(unittest.TestCase):
    def test_every_answer_of_every_step(self):
        """Walk to each step by a shortest path, then try every listed answer plus an unlisted one and a stop."""
        n = 0
        for p in every():
            by, paths, todo = {s["id"]: s for s in p["steps"]}, {p["steps"][0]["id"]: {}}, [p["steps"][0]["id"]]
            while todo:
                i = todo.pop(0)
                for r, t in by[i]["next"].items():
                    if t in by and t not in paths:
                        paths[t] = {**paths[i], i: r}; todo.append(t)
            for s in p["steps"]:
                for r in [*s["next"], "unlisted", "stop", "pulls away"]:
                    seen = []
                    base = script(p, {**paths[s["id"]], s["id"]: r}, seen)
                    out, log = P.run(p, base, 4, simulation=True, max_steps=60, have=p["needs"])
                    self.assertIn(out, P.ENDS); n += 1
                    touched = any(by[i]["level"] >= 2 for i in seen if i in by)
                    self.assertEqual("make_safe" in seen, touched and out != "done", (p["id"], s["id"], r))
                    self.assertEqual("call_911" in seen, out == "emergency")
                    if r == "unlisted":
                        self.assertEqual(out, "handoff")
                    if r in ("stop", "pulls away"):
                        self.assertEqual(out, "declined")
        self.assertGreater(n, 300)

    def test_asks_before_touching(self):
        for p in every():
            if any(s["level"] >= 2 for s in p["steps"]) and p["id"] != "UNRESPONSIVE":
                q = json.loads(json.dumps(p))
                for s in q["steps"]:
                    s.pop("consent", None)
                self.assertTrue(any("before asking" in b for b in P.validate(q)), p["id"])

    def test_no_and_stop_are_not_passed_on(self):
        p = load("lift-transfer")
        for answers in ({"ask": "no"}, {"move": "stop"}):
            first, second = [], []
            out, who, _ = P.run_chain(p, [("a", 4, script(p, answers, first)), ("b", 4, script(p, {}, second))], simulation=True, have=p["needs"])
            self.assertEqual((out, who, second), ("declined", "a", []))
        self.assertEqual(first[-1], "make_safe")

    def test_people_who_cannot_answer(self):
        for p in every():
            if not any(s.get("consent") for s in p["steps"]):
                continue
            n = {"ask": "cannot answer", "more": "no"}
            self.assertEqual(go(p, n)[0], "done", p["id"])
            for r, want in (("wishes say no", "declined"), ("upset or pulls away", "declined"), ("anything unclear", "handoff")):
                out, _, seen = go(p, {**n, "interest": r})
                self.assertEqual(out, want)
                self.assertNotIn("make_safe", seen)  # nobody was touched

    def test_best_interest_check_cannot_be_removed(self):
        p = load("bed-bath")
        next(s for s in p["steps"] if s["id"] == "ask")["next"]["cannot answer"] = "room"
        self.assertTrue(any("best-interest" in b for b in P.validate(p)))

    def test_cost_is_never_a_bedside_question(self):
        for p in every():
            text = json.dumps([p["steps"], p.get("make_safe"), p.get("needs")]).lower()
            for w in ("cost", "price", "afford", "expens", "budget", "society", "social value", "worth"):
                self.assertNotIn(w, text, p["id"])

    def test_limited_medicine_is_explained_not_given(self):
        out, _, seen = go(load("give-medicine"), {"listed": "not provided here"})
        self.assertEqual((out, seen[-1]), ("handoff", "tell_limit"))
        self.assertNotIn("give", seen)

    def test_needs_records(self):
        p = load("give-medicine")
        with self.assertRaises(P.Refused):
            P.run(p, script(p, {}, []), 4, simulation=True, have=["allergy list"])

    def test_never_a_second_dose(self):
        p = load("give-medicine")
        def fails_at(step, result, seen):
            def act(s):
                seen.append(s["id"])
                if s["id"] == step:
                    if result is None:
                        raise IOError("arm fault")
                    return result
                return next(iter(s.get("next", {"ok": 0})))
            return act
        after = ["give", "record", "watch", "report"]
        for a, b in itertools.product(after, after):
            for ra, rb in itertools.product((None, "unlisted"), repeat=2):
                logs = [[], [], []]
                robots = [("1", 4, fails_at(a, ra, logs[0])), ("2", 4, fails_at(b, rb, logs[1])), ("3", 4, fails_at("", None, logs[2]))]
                P.run_chain(p, robots, simulation=True, have=p["needs"])
                self.assertEqual(sum(l.count("give") for l in logs), 1, (a, b, ra, rb))

    def test_restart_asks_again(self):
        p, second = load("turn-in-bed"), []
        P.run_chain(p, [("a", 4, script(p, {"turn": "new pain"}, [])), ("b", 4, script(p, {}, second))], simulation=True, have=p["needs"])
        self.assertIn("ask", second)

    def test_emergency_does_not_wait_for_the_chain(self):
        p, second = load("after-fall"), []
        out, who, _ = P.run_chain(p, [("a", 4, script(p, {"injury": "any of these"}, [])), ("b", 4, script(p, {}, second))], simulation=True, have=p["needs"])
        self.assertEqual((out, who, second), ("emergency", "a", []))

    def test_underpowered_robot_never_starts(self):
        p, seen = load("bed-bath"), []
        self.assertEqual(P.run(p, script(p, {}, seen), 1, simulation=True, have=p["needs"])[0], "handoff")
        self.assertEqual(seen, [])

    def test_document_is_current(self):
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import protocol_doc
        with open(os.path.join(ROOT, "docs", "PROTOCOLS.md"), encoding="utf-8") as f:
            self.assertEqual(f.read(), protocol_doc.render())

if __name__ == "__main__":
    unittest.main()
