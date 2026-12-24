#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Run a written care protocol one step at a time.

The robot may only do what a step says. An answer the protocol does not list, a failed action, or a dead
sensor ends in a hand-off to the next robot. How a run can end:

  done       finished
  declined   the person said no or stop, or pulled away; this is respected, not passed to another robot
  handoff    this robot cannot continue
  emergency  911 is called at once, without trying other robots first

If the robot has touched the person and the run ends any way but 'done', it does the protocol's make_safe step.
A protocol without a named reviewer runs in simulation only.
"""
import json, sys

# Pulling away counts as "stop", because some people cannot say it.
STOPS = ("stop", "pulls away")
ENDS = {"done", "declined", "handoff", "emergency"}
CALL = {"id": "call_911", "level": 0, "do": "Call 911 on speaker, sound the alarm for anyone nearby, and follow the dispatcher."}

TELL = {"id": "tell_people", "level": 0, "do": "Tell the person and family exactly what was found, and that it needs care the robots cannot give. "
        "Say what to watch for. If there is any emergency sign, or nobody answers, call 911."}

class Refused(Exception):
    pass

def top_level(p):
    """Level a robot needs before it may start. Emergency protocols set this lower than their hardest step."""
    return p.get("level", max(s["level"] for s in p["steps"]))

def validate(p):
    ids, by = [s["id"] for s in p["steps"]], {s["id"]: s for s in p["steps"]}
    bad = [] if len(ids) == len(by) else ["duplicate step ids"]
    for s in p["steps"]:
        bad += [f"{s['id']}: unknown target {t}" for t in s["next"].values() if t not in ENDS and t not in by]
        if s["level"] not in range(5):
            bad.append(f"{s['id']}: level must be 0 to 4")
        if "once" in s and s["once"] not in by:
            bad.append(f"{s['id']}: once must name a step")
    if any(s["level"] >= 2 for s in p["steps"]):
        if not p.get("make_safe"):
            bad.append("hands-on protocol without make_safe")
        # No path may reach a hands-on step without passing an 'ask' step first.
        seen, todo = set(), [ids[0]]
        while todo:
            i = todo.pop()
            if i in by and i not in seen:
                seen.add(i)
                if by[i]["level"] >= 2:
                    bad.append(f"{i}: touches the person before asking")
                if not by[i].get("consent"):
                    todo += by[i]["next"].values()
        for s in p["steps"]:
            if not s.get("consent"):
                continue
            if s["next"].get("no") != "declined":
                bad.append(f"{s['id']}: 'no' must end in declined")
            if "cannot answer" in s["next"]:
                t = by.get(s["next"]["cannot answer"], {"next": {}})["next"]
                if t.get("wishes say no") != "declined" or t.get("all true") != s["next"]["yes"]:
                    bad.append(f"{s['id']}: 'cannot answer' must lead to a best-interest check")
    seen, todo = set(), [ids[0]]
    while todo:
        i = todo.pop()
        if i in by and i not in seen:
            seen.add(i); todo += by[i]["next"].values()
    return bad + [f"{i}: never reached" for i in ids if i not in seen]

def run(p, act, permitted_level, simulation=False, max_steps=200, start=None, have=()):
    """act(step) returns a result string. have: names of the records available, checked against p['needs'].
    Returns (outcome, log)."""
    if validate(p):
        raise Refused("; ".join(validate(p)))
    if not simulation and not p.get("reviewed_by"):
        raise Refused(f"{p['id']} has no named clinical reviewer")
    missing = [n for n in p.get("needs", []) if n not in have]
    if missing:
        raise Refused(f"{p['id']} cannot start without: {', '.join(missing)}")
    by, cur, log = {s["id"]: s for s in p["steps"]}, start or p["steps"][0]["id"], []

    def do(s):
        try:
            return act(s)
        except Exception as e:
            return f"error: {e}"

    def note(step, result, to):
        log.append({"protocol": p["id"], "version": p["version"], "step": step, "result": result, "next": to})

    if top_level(p) > permitted_level:
        note(cur, "above permitted level", "handoff")
        return "handoff", log
    end, touched = "handoff", False
    while True:
        s = by[cur]
        if len(log) >= max_steps:
            note(cur, "too many steps", "handoff"); break
        if s["level"] > permitted_level:
            note(cur, "above permitted level", "handoff"); break
        touched = touched or s["level"] >= 2
        result = do(s)
        to = s["next"].get(result, "declined" if result in STOPS else "handoff")
        note(cur, result, to)
        if to in ENDS:
            end = to; break
        cur = to
    if end == "emergency":
        note(CALL["id"], do(CALL), end)
    if touched and end != "done":
        note("make_safe", do({"id": "make_safe", "level": 2, "do": p["make_safe"]}), end)
    return end, log

def next_start(p, part):
    """Where the next robot begins. Hands-on work starts over, asking again, because time has passed and make_safe undid it.
    After a 'once' step (a dose), never go back: a dose that may have been given counts as given."""
    by = {s["id"]: s for s in p["steps"]}
    ids = [e["step"] for e in part if e["step"] in by and e["result"] != "above permitted level"]
    once = [i for i in ids if "once" in by[i]]
    if once:
        return by[ids[-1]]["once"] if ids[-1] == once[-1] else ids[-1]
    if any(s["level"] >= 2 for s in p["steps"]):
        return None
    return ids[-1] if ids else "same"

def run_chain(p, robots, simulation=False, have=()):
    """robots: [(name, permitted_level, act), ...], least capable first.
    Returns (outcome, robot that ended the run or None, log). Ends in done, declined, emergency,
    or unresolved: no robot could continue, so the last one tells the people involved."""
    log, start, past_once = [], None, False
    for name, level, act in robots:
        out, part = run(p, act, level, simulation=simulation, start=start, have=have)
        log += [{"robot": name, **e} for e in part]
        if out != "handoff":
            return out, name, log
        n = next_start(p, part)
        past_once = past_once or any("once" in s for s in p["steps"] if s["id"] in [e["step"] for e in part])
        if n is None and past_once:
            n = [e["step"] for e in part if e["step"] != "make_safe"][-1]
        start = start if n == "same" else n
    if robots:
        try:
            result = robots[-1][2](TELL)
        except Exception as e:
            result = f"error: {e}"
        log.append({"robot": robots[-1][0], "protocol": p["id"], "version": p["version"], "step": TELL["id"], "result": result, "next": "unresolved"})
    return "unresolved", None, log

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        proto = json.load(f)
    print(f"SIMULATION of {proto['title']}. Records assumed available: {', '.join(proto.get('needs', [])) or 'none needed'}")
    def ask(s):
        print(f"\n[{s['id']}] {s['do']}")
        return input(f"  result {list(s['next'])}: ").strip() if "next" in s else "ok"
    print("\nOutcome:", run(proto, ask, 4, simulation=True, have=proto.get("needs", []))[0])
