#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check a tier file: upfront budget, budget by place, monthly budget. Standard library only."""
import json, os, sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "tier-10k.json")

def load(path=PATH):
    with open(path) as f:
        return json.load(f)

def upfront(d, price="now"):
    items = sum(i["qty"] * i[price] for i in d["items"])
    allow = sum(q * p for _, _, q, p, _ in d["allowances"])
    taxable = allow + sum(i["qty"] * i[price] for i in d["items"] if i.get("taxable", True))
    tax = taxable * d["sales_tax"]
    total = items + allow + tax
    return {"items": items, "allowances": allow, "tax": tax, "total": total, "left": d["ceiling_usd"] - total}

def by_place(d, price="now"):
    """Before tax."""
    r = {}
    for i in d["items"]:
        r[i["place"]] = r.get(i["place"], 0) + i["qty"] * i[price]
    for _, place, q, p, _ in d["allowances"]:
        r[place] = r.get(place, 0) + q * p
    return r

def reserve(d):
    """Straight-line replacement at list price plus tax, per month."""
    y = sum(i["qty"] * i["list"] / i["life_y"] * (1 + (d["sales_tax"] if i.get("taxable", True) else 0)) for i in d["items"])
    y += sum(q * p / life for _, _, q, p, life in d["allowances"]) * (1 + d["sales_tax"])
    return y / 12

def monthly(d, premium="employer_share_paid", dpc=True):
    c = d["dpc"]
    r = {"Health insurance premium": d["insurance"][premium] / 12,
         "Direct primary care membership": (c["adults"] * c["adult_fee"] + c["children"] * c["child_fee"]) if dpc else 0,
         "Saving toward deductibles": d["deductible"]["per_person"] * d["deductible"]["persons_met"] / 12,
         **d["monthly_other"], "Replacement reserve": reserve(d)}
    r["Total"] = sum(r.values())
    r["Left under the ceiling"] = d["ceiling_usd"] * d["monthly_fraction"] - r["Total"]
    return r

def check(d):
    bad = []
    if upfront(d)["left"] < 0:
        bad.append("upfront total is over the ceiling")
    if upfront(d)["left"] < d["prescribed_example"]["list"] * (1 + d["sales_tax"]):
        bad.append("money left does not cover the prescribed-equipment example")
    h = d["heat"]
    hot = {"aed": h["aed_standby_max_f"], "naloxone": h["medicine_store_max_f"]}
    for i in d["items"]:
        if i["place"] == "car" and hot.get(i["id"], 999) < h["parked_car_f"]:
            bad.append(f"{i['id']} must not live in a parked car")
    return bad

def main():
    d = load(sys.argv[1] if len(sys.argv) > 1 else PATH)
    for label, price in (("prices found", "now"), ("list prices", "list")):
        print(f"UPFRONT, {label}: " + "  ".join(f"{k} ${v:,.2f}" for k, v in upfront(d, price).items()))
    print("BY PLACE, before tax: " + "  ".join(f"{k} ${v:,.2f}" for k, v in by_place(d).items()))
    for label, kw in (("employer pays its share", {}), ("family pays full premium", {"premium": "full_premium"}),
                      ("full premium, no membership", {"premium": "full_premium", "dpc": False})):
        print(f"\nMONTHLY, {label}")
        for k, v in monthly(d, **kw).items():
            print(f"  {k:42s} ${v:9,.2f}")
    bad = check(d)
    print("\n" + ("PROBLEMS:\n  " + "\n  ".join(bad) if bad else "CHECKS PASS"))
    return bool(bad)

if __name__ == "__main__":
    sys.exit(main())
