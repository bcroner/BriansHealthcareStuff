#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Run a written care protocol one step at a time.

The robot may only do what a step says. Anything else -- an answer the protocol does not list, a failed
action, a missing sensor, a refusal, an action above the robot's permitted level -- ends in a hand-off.
A hand-off goes to the next robot in the chain, which picks up at the same step. If no robot can continue,
the outcome is 'emergency': keep the person safe and call emergency services.
A protocol without a named reviewer runs in simulation only.
"""
import json, sys

class Refused(Exception):
    pass

def validate(p):
    ids = [s["id"] for s in p["steps"]]
    bad = [] if len(ids) == len(set(ids)) else ["duplicate step ids"]
    ends = {"done", "handoff"}
    for s in p["steps"]:
        for t in s["next"].values():
            if t not in ends and t not in ids:
                bad.append(f"{s['id']}: unknown target {t}")
        if s["level"] not in range(5):
            bad.append(f"{s['id']}: level must be 0 to 4")
    seen, todo = set(), [ids[0]]
    by = {s["id"]: s for s in p["steps"]}
    while todo:
        i = todo.pop()
        if i in by and i not in seen:
            seen.add(i); todo += by[i]["next"].values()
    return bad + [f"{i}: never reached" for i in ids if i not in seen]

def run(p, act, permitted_level, simulation=False, max_steps=200, start=None):
    """act(step) returns a result string. Returns (outcome, log); outcome is 'done' or 'handoff'."""
    if validate(p):
        raise Refused("; ".join(validate(p)))
    if not simulation and not p.get("reviewed_by"):
        raise Refused(f"{p['id']} has no named clinical reviewer")
    by, cur, log = {s["id"]: s for s in p["steps"]}, start or p["steps"][0]["id"], []
    def note(step, result, to):
        log.append({"protocol": p["id"], "version": p["version"], "step": step, "result": result, "next": to})
    while len(log) < max_steps:
        s = by[cur]
        if s["level"] > permitted_level:
            note(cur, "above permitted level", "handoff"); return "handoff", log
        try:
            result = act(s)
        except Exception as e:
            result = f"error: {e}"
        to = s["next"].get(result, "handoff")
        note(cur, result, to)
        if to in ("done", "handoff"):
            return to, log
        cur = to
    note(cur, "too many steps", "handoff")
    return "handoff", log

def run_chain(p, robots, simulation=False):
    """robots: [(name, permitted_level, act), ...], least capable first.
    Returns (outcome, name of the robot that finished or None, log); outcome is 'done' or 'emergency'."""
    log, start = [], None
    for name, level, act in robots:
        out, part = run(p, act, level, simulation=simulation, start=start)
        log += [{"robot": name, **e} for e in part]
        if out == "done":
            return "done", name, log
        start = part[-1]["step"]
    return "emergency", None, log

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        proto = json.load(f)
    print(f"SIMULATION of {proto['title']}")
    def ask(s):
        print(f"\n{s['do']}")
        return input(f"  result {list(s['next'])}: ").strip()
    print("\nOutcome:", run(proto, ask, 1, simulation=True)[0])
