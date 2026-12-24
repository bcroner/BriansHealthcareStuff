#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check the $10.0K packages. `tier.py` prints totals, `tier.py --markdown` prints the tables used in docs/TIER-10K.md."""
import json, os, sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "tier-10k.json")
CASES = (("Employer pays its share", {}), ("Family pays full premium", {"premium": "full_premium"}))

def load(path=PATH):
    with open(path) as f:
        return json.load(f)

def lines(d, parts):
    """(name, qty, list, now, life, taxable, src) for 'core' and/or package names."""
    r = []
    for p in parts:
        s = d["core"] if p == "core" else d["packages"][p]
        r += [(i["name"], i["qty"], i["list"], i["now"], i["life_y"], i.get("taxable", True), i["src"]) for i in s["items"]]
        r += [(n, q, c, c, y, True, None) for n, q, c, y in s["allowances"]]
    return r

def upfront(d, packages, price="now"):
    """The core is bought once, however many packages are chosen."""
    k = 2 if price == "list" else 3
    ls = lines(d, ["core", *packages])
    sub = sum(l[1] * l[k] for l in ls)
    tax = d["sales_tax"] * sum(l[1] * l[k] for l in ls if l[5])
    return {"subtotal": sub, "tax": tax, "total": sub + tax, "left": d["ceiling_usd"] * len(packages) - sub - tax}

def reserve(d, packages):
    """Straight-line replacement at list price plus tax, per month."""
    return sum(q * c / y * (1 + d["sales_tax"] * t) for _, q, c, _, y, t, _ in lines(d, ["core", *packages])) / 12

def monthly(d, package, premium="employer_share_paid", dpc=True):
    c = d["dpc"]
    r = {"Health insurance, average family plan": d["insurance"][premium] / 12,
         "Care Bot lease (price anchor)": d["robot"]["monthly"],
         "Clinic membership, for hand-offs": (c["adults"] * c["adult_fee"] + c["children"] * c["child_fee"]) if dpc else 0,
         "Saving toward deductibles": d["deductible"]["per_person"] * d["deductible"]["persons_met"] / 12,
         **d["monthly_all"], **d["packages"][package]["monthly_other"], "Replacement reserve": reserve(d, [package])}
    r["Total"] = sum(r.values())
    r["Left under the ceiling"] = d["ceiling_usd"] * d["monthly_fraction"] - r["Total"]
    return r

def check(d):
    bad = []
    for p, s in d["packages"].items():
        left = upfront(d, [p], "list")["left"]
        if left < 0:
            bad.append(f"{p}: over the ceiling")
        elif left < s["prescribed_example"]["list"] * (1 + d["sales_tax"]):
            bad.append(f"{p}: money left does not cover {s['prescribed_example']['name']}")
        if monthly(d, p)["Left under the ceiling"] < 0:
            bad.append(f"{p}: monthly cost is over the ceiling")
    return bad

def usd(v):
    return f"-${-v:,.2f}" if v < 0 else f"${v:,.2f}"

def markdown(d):
    ps = d["packages"]
    out = ["| | " + " | ".join(s["title"] for s in ps.values()) + " |", "|---" * (len(ps) + 1) + "|"]
    core = sum(l[1] * l[3] for l in lines(d, ["core"]))
    out.append("| Core go-bag and classes | " + " | ".join([usd(core)] * len(ps)) + " |")
    out.append("| Package equipment | " + " | ".join(usd(sum(l[1] * l[3] for l in lines(d, [p]))) for p in ps) + " |")
    u = {p: upfront(d, [p]) for p in ps}
    for k, t in (("tax", "Sales tax, 8% assumed"), ("total", "**Upfront total**"), ("left", "**Held for prescribed equipment**")):
        out.append(f"| {t} | " + " | ".join(usd(u[p][k]) for p in ps) + " |")
    for label, kw in CASES:
        m = {p: monthly(d, p, **kw) for p in ps}
        out.append(f"| Monthly: {label[0].lower() + label[1:]} | " + " | ".join(usd(m[p]["Total"]) for p in ps) + " |")
        out.append("| Left under $3,333.33 | " + " | ".join(usd(m[p]["Left under the ceiling"]) for p in ps) + " |")
    for p in ("core", *ps):
        out += ["", f"**{'Core go-bag, in every package' if p == 'core' else ps[p]['title'] + ' package adds'}**", "", "| Item | Cost |", "|---|---|"]
        for n, q, _, now, _, _, src in lines(d, [p]):
            name = f"[{n}]({src.split(' ')[0]})" if src else n
            out.append(f"| {name}{f', {q}' if q > 1 else ''} | {usd(q * now)}{'' if src else ' est.'} |")
    out += ["", "**Monthly, room package**", "", "| | " + " | ".join(c[0] for c in CASES) + " |", "|---|---|---|"]
    a, b = (monthly(d, "room", **kw) for _, kw in CASES)
    out += [f"| {k} | {usd(a[k])} | {usd(b[k])} |" for k in a]
    return "\n".join(out)

def main():
    d = load()
    if "--markdown" in sys.argv:
        print(markdown(d)); return 0
    for p in d["packages"]:
        for price in ("now", "list"):
            print(f"{p:5s}{price:5s}" + "  ".join(f"{k} {usd(v)}" for k, v in upfront(d, [p], price).items()))
    print("all three, core once: " + "  ".join(f"{k} {usd(v)}" for k, v in upfront(d, list(d["packages"])).items()))
    bad = check(d)
    print("PROBLEMS:\n  " + "\n  ".join(bad) if bad else "CHECKS PASS")
    return bool(bad)

if __name__ == "__main__":
    sys.exit(main())
