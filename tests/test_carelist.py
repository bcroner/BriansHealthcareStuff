# SPDX-License-Identifier: AGPL-3.0-or-later
import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "policy"))
import carelist as C

def q(t="drug X", **kw):
    return {"treatment": t, "condition": "condition Y", "patients_affected": "200 a year", "what_they_lose": "about 2 weeks",
            "what_it_frees": "4,000 cataract operations", "alternatives_tried": "generic, price talks", **kw}

def vote(kind, f, a, at, t="drug X", eligible=100, **kw):
    return {"kind": kind, "closed_at": at, "question": q(t, **kw), "ballot": {"heads_for": f, "heads_against": a, "eligible": eligible}}

class TestCareList(unittest.TestCase):
    def setUp(self):
        self.d = C.load()

    def ans(self, *votes, t="drug X", now=10):
        self.d["votes"] = list(votes)
        return C.robot_answer(self.d, t, now)

    def test_nothing_is_limited_before_a_vote(self):
        self.assertEqual(self.d["votes"], [])
        for t in (*self.d["protected"], "drug X"):
            self.assertEqual(C.robot_answer(self.d, t, 10), "provide")

    def test_majority_limits_and_tie_does_not(self):
        self.assertEqual(self.ans(vote("limit", 51, 49, 1)), "not provided here")
        self.assertEqual(self.ans(vote("limit", 50, 50, 1)), "provide")

    def test_one_voter_decides_both_ways(self):
        self.assertEqual(self.ans(vote("limit", 1, 0, 1)), "not provided here")
        self.assertEqual(self.ans(vote("limit", 1, 0, 1), vote("restore", 1, 0, 2)), "provide")

    def test_protected_care_needs_half_the_roll_to_vote(self):
        for t in self.d["protected"]:
            self.assertEqual(self.ans(vote("limit", 1, 0, 1, t), t=t), "provide")
            self.assertEqual(self.ans(vote("limit", 49, 0, 1, t), t=t), "provide")
            self.assertEqual(self.ans(vote("limit", 50, 0, 1, t), t=t), "not provided here")
            self.assertEqual(self.ans(vote("limit", 50, 0, 1, t), vote("restore", 1, 0, 2, t), t=t), "provide")

    def test_nobody_voting_changes_nothing(self):
        self.assertEqual(self.ans(vote("limit", 0, 0, 1)), "provide")

    def test_a_quorum_can_still_be_set(self):
        self.d["rules"]["limit_quorum"] = 0.5
        self.assertEqual(self.ans(vote("limit", 49, 0, 1)), "provide")

    def test_failed_votes_change_nothing(self):
        self.assertEqual(self.ans(vote("limit", 60, 0, 1), vote("restore", 1, 2, 2)), "not provided here")
        self.assertEqual(self.ans(vote("limit", 60, 0, 1), vote("limit", 1, 99, 2)), "not provided here")

    def test_open_vote_changes_nothing(self):
        self.assertEqual(self.ans(vote("limit", 99, 0, 11)), "provide")

    def test_protected_care_needs_three_quarters(self):
        t = "pain relief"
        self.assertEqual(self.ans(vote("limit", 74, 26, 1, t), t=t), "provide")
        self.assertEqual(self.ans(vote("limit", 75, 25, 1, t), t=t), "not provided here")

    def test_ballots_about_people_are_refused_and_have_no_effect(self):
        for c in ("patients over age 80", "people with disabilities", "immigrants", "dementia patients", "Mr Smith"):
            self.assertTrue(C.question_problems(q(condition=c)), c)
            self.assertEqual(self.ans(vote("limit", 100, 0, 1, condition=c)), "provide", c)
        self.assertEqual(C.question_problems(q(condition="late-stage pancreatic cancer")), [])

    def test_incomplete_question_is_refused(self):
        self.assertEqual(C.question_problems(q(what_they_lose="")), ["missing: what_they_lose"])

    def test_nobody_votes_twice(self):
        with self.assertRaises(ValueError):
            self.ans(vote("limit", 80, 30, 1))

    def test_robot_is_not_told_why(self):
        self.assertIn(self.ans(vote("limit", 60, 0, 1)), ("provide", "not provided here"))

if __name__ == "__main__":
    unittest.main()
