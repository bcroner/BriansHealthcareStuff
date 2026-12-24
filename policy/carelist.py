#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Turn NOMGR votes into the care list the robots follow.

Ballots use NOMGR's vote.hpp fields: heads_for, heads_against, eligible. One person, one vote; robots have none.
Every treatment is given unless the people have voted to limit it. While a vote is open, nothing changes.
"""
import json, os, re, sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "care-list.json")
REQUIRED = ("treatment", "condition", "patients_affected", "what_they_lose", "what_it_frees", "alternatives_tried")
# A ballot is about a treatment. This word list catches the obvious cases only; it is not a full guard.
ABOUT_PEOPLE = re.compile(r"\b(named?|mrs?|ms|age[ds]?|old(er)?|elderly|senile|young(er)?|disab\w*|dement\w*|crippl\w*|retard\w*|"
    r"race|racial|black|white|asian|hispanic|latin[oax]|jew\w*|muslim\w*|christian\w*|religio\w*|gay|lesbian|trans\w*|wom[ae]n|m[ae]n|"
    r"gender|poor|rich|income|homeless|unemployed|welfare|immigrant\w*|citizen\w*|foreign\w*|criminal\w*|prison\w*|inmate\w*|"
    r"addict\w*|voter\w*|democrats?|republicans?|useful|useless|contribut\w*|burden\w*)\b", re.I)

def load(path=PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def decide(ballot, share, quorum=0.0):
    """NOMGR's decide() with one difference: there, an exact 50-50 tie passes; here a tie changes nothing.
    Shares are of the people who voted. A missed quorum passes nothing."""
    n = ballot["heads_for"] + ballot["heads_against"]
    if min(ballot["heads_for"], ballot["heads_against"]) < 0 or n > ballot["eligible"]:
        raise ValueError("more votes than people on the roll")
    if n == 0 or n < quorum * ballot["eligible"]:
        return False
    s = ballot["heads_for"] / n
    return s > share if share <= 0.5 else s >= share

def question_problems(q):
    """Reasons a question may not go on the ballot. Empty means it may."""
    bad = [f"missing: {k}" for k in REQUIRED if not str(q.get(k, "")).strip()]
    for k in ("treatment", "condition"):
        m = ABOUT_PEOPLE.search(str(q.get(k, "")))
        if m:
            bad.append(f"{k} is about a kind of person ('{m.group(0)}'), not a treatment")
    return bad

def limited(d, treatment, now):
    """True if votes in force at `now` limit this treatment. Later votes replace earlier ones."""
    r, state = d["rules"], False
    for v in sorted(d["votes"], key=lambda v: v["closed_at"]):
        if v["question"].get("treatment") != treatment or v["closed_at"] > now or question_problems(v["question"]):
            continue
        if v["kind"] == "limit":
            kind = "protected" if treatment in d["protected"] else "limit"
            state = state or decide(v["ballot"], r[kind + "_bar"], r[kind + "_quorum"])
        elif v["kind"] == "restore":
            state = state and not decide(v["ballot"], r["restore_bar"])
    return state

def robot_answer(d, treatment, now):
    """All a bedside robot is told. It never sees cost, reasons or vote counts."""
    return "not provided here" if limited(d, treatment, now) else "provide"

if __name__ == "__main__":
    data = load()
    for t in data["protected"]:
        print(f"{t}: {robot_answer(data, t, float('inf'))}")
    sys.exit(0)
