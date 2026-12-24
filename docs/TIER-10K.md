# The $10.0K level, version 0.5

Three packages, each its own $10,000 purchase: **Room**, **Car** and **Regional jet**. [Care Bots](CARE-ROBOT.md) do the hands-on work by following written protocols. The Room package has two, the others have one.

Every package starts with the same go-bag. Buy more than one and you need only one go-bag: all three cost $12,467.21 together.

| | Room | Car | Regional jet |
|---|---|---|---|
| Core go-bag and classes | $3,427.63 | $3,427.63 | $3,427.63 |
| Package equipment | $3,654.00 | $1,951.19 | $2,530.00 |
| Sales tax, 8% assumed | $545.89 | $409.67 | $455.97 |
| **Upfront total** | $7,627.52 | $5,788.49 | $6,413.60 |
| **Held for prescribed equipment** | $2,372.48 | $4,211.51 | $3,586.40 |
| Monthly: employer pays its share | $2,375.55 | $1,857.99 | $1,861.64 |
| Left under $3,333.33 | $957.78 | $1,475.34 | $1,471.69 |
| Monthly: family pays full premium | $4,111.55 | $3,593.99 | $3,597.64 |
| Left under $3,333.33 | -$778.22 | -$260.66 | -$264.31 |

Prices were found 2026-12-24. Lines marked "est." below are estimates, not quotes. Everything comes from [`data/tier-10k.json`](../data/tier-10k.json); run `python3 tools/tier.py` after changing it.

**Care Bots do not exist yet.** The packages are designed to be useful before it arrives, with trained family members doing the hands-on work. **No clinician has reviewed this list.**

## 1. The packages

**Core go-bag, in every package**

| Item | Cost |
|---|---|
| [Philips HeartStart Home AED (M5068A)](https://aedshop.philips.com/us/products/heartstart-home-aed.html) | $1,600.00 |
| [Masimo MightySat Medical pulse oximeter](https://shop.masimo.com/en-us/product/health-monitoring/137737.html) | $299.99 |
| [TytoCare home exam kit](https://www.bestbuy.com/site/reviews/tytocare-tytohome-remote-exam-kit-white/6332714) | $299.99 |
| [KardiaMobile 6L personal ECG](https://www.walmart.com/ip/951877725) | $129.00 |
| [Omron 5 Series upper-arm blood pressure monitor](https://www.walmart.com/browse/health-medicine/omron-upper-arm-bp-monitors/976760_1005860_1161882_5775476) | $49.49 |
| [NAR bleeding control kit with C-A-T tourniquet](https://www.narescue.com/public-access-individual-bleeding-control-kit-vacuum-sealed.html) | $66.19 |
| [Naloxone nasal spray, over the counter, 2 doses](https://www.thepricer.org/how-much-does-narcan-cost/) | $34.97 |
| [Red Cross Adult and Pediatric First Aid/CPR/AED class](https://www.redcross.org/take-a-class/classes/adult-and-pediatric-first-aid%2Fcpr%2Faed-bl-r.25/a65Vx000006hcgA.html), 2 | $258.00 |
| Infant/child AED pads | $130.00 est. |
| Go-bag, padded, with labeled pouches | $120.00 est. |
| First-aid supplies: dressings, splint, burn gel, cold packs, gloves, masks | $150.00 est. |
| Over-the-counter medicines, chosen with a pharmacist | $150.00 est. |
| Two thermometers, adult and child | $60.00 est. |
| Insulated medicine case with temperature logger | $80.00 est. |

**Room package adds**

| Item | Cost |
|---|---|
| [Full-electric homecare bed set, foam mattress, half rails](https://www.walmart.com/ip/2062015630) | $999.00 |
| Bedding: waterproof cover and two sheet sets | $120.00 est. |
| Overbed table and exam light | $140.00 est. |
| Folding transport wheelchair | $180.00 est. |
| Bedside commode and shower chair | $120.00 est. |
| Room air purifier, HEPA | $200.00 est. |
| Backup battery for bed, purifier and chargers | $500.00 est. |
| Call button and room monitor | $80.00 est. |
| Two medicine lockboxes and a sharps container | $90.00 est. |
| Smoke/CO alarm and fire extinguisher | $85.00 est. |
| Body scale | $40.00 est. |
| Patient lift with sling, floor type | $700.00 est. |
| Robot charging corners, each: circuit check, mat, wall guard, 2 | $400.00 est. |

**Car package adds**

| Item | Cost |
|---|---|
| [Second NAR bleeding control kit, fixed in the car](https://www.narescue.com/public-access-individual-bleeding-control-kit-vacuum-sealed.html) | $66.19 |
| Car box: first-aid supplies, blankets, water, light | $120.00 est. |
| Seat-belt cutter and window breaker, front and rear, 2 | $30.00 est. |
| Triangles, vests, small fire extinguisher | $85.00 est. |
| Satellite messenger for places without cell service | $150.00 est. |
| Cooled and heated 12 V compartment for AED and medicines | $350.00 est. |
| Second battery so the compartment never drains the car | $300.00 est. |
| Bolted storage and cargo barrier | $250.00 est. |
| Folding rescue stretcher | $200.00 est. |
| Seat restraint for the robot | $400.00 est. |

**Regional jet package adds**

| Item | Cost |
|---|---|
| Satellite messenger for places without cell service | $150.00 est. |
| Soft cases sized for under-seat stowage | $150.00 est. |
| Noise-canceling electronic stethoscope | $300.00 est. |
| Headset for talking to a ground doctor | $150.00 est. |
| Folding aisle transfer chair | $400.00 est. |
| Protective kit: gloves, masks, gowns, waste bags | $60.00 est. |
| Battery-fire containment bag | $120.00 est. |
| Stowage restraint for the robot | $400.00 est. |
| Aircraft operator's review of the installation | $800.00 est. |

Recheck two items: the pulse oximeter was shown as unavailable, and the TytoCare price is an old retail one. The KardiaMobile [does not detect heart attacks](https://store.alivecor.com/products/kardiamobile6l).

## 2. Room

- **Job:** recovery after surgery or illness, long-term care, video visits.
- **Robot's work:** watch, measure, fetch, clean, remind. Later, move a person using the **patient lift**, never by carrying them.
- **Why two robots:** [most lifts need two or more helpers](https://fda.gov/media/88149/download). Two also means one can charge while the other keeps watch.
- **Layout:** bed reachable from both sides, and a clear path to door and bathroom for the wheelchair and the lift.
- **Power:** the backup battery runs the bed and purifier. Each robot charges from its own outlet. Anyone who depends on powered equipment needs a plan for a long outage.

## 3. Car

- **Job:** a crash, sudden illness or breakdown, until an ambulance arrives.
- **Heat is the design problem.** A car parked in summer sun averaged [116°F inside after one hour](https://news.asu.edu/20180516-discoveries-asu-study-hot-cars-can-hit-deadly-temperatures-within-one-hour). The AED's standby limit is [109°F](https://www.documents.philips.com/assets/20170523/5777e26b79a1438b8138a77c014ef7d9.pdf), and medicines such as epinephrine belong at about [68 to 77°F](https://allergyasthmanetwork.org/?p=14666). This package adds a cooled and heated compartment on its own battery. **Until it passes a hot-week test, take the go-bag with you when you park.**
- **Robot's work:** ride belted and powered down, or stay home. An unrestrained robot is a projectile in a crash.
- **Rule:** stop somewhere safe, call 911, then treat. This is not an ambulance.

## 4. Regional jet

- **Job:** an illness in flight, until landing. This package adds to the aircraft's own equipment and never replaces it.
- US airliners that need a flight attendant already carry an [approved medical kit, plus an AED if payload capacity is over 7,500 lb](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-G/part-121/subpart-X). The FAA [proposed changing the contents rules](https://public-inspection.federalregister.gov/2026-15929.pdf) in 2026. Private operators follow different rules, so ask what is aboard.
- **Robot's work:** none in flight until the aircraft operator approves its battery, stowage and restraint. It must be stowed for takeoff and landing.
- Tell the crew first. They can reach doctors on the ground and divert.
- Oxygen: only a concentrator that [meets FAA acceptance criteria](https://www.inogen.com/product/rove6-system/), never your own cylinder. Anyone with heart or lung disease or recent surgery should ask their doctor before flying.

## 5. The money held back

It buys what a doctor prescribes: epinephrine, a glucose monitor, a CPAP machine, oxygen. Each package keeps enough for an oxygen concentrator, the most expensive likely case ([$1,703 for home use](https://www.theseniorlist.com/portable-oxygen-concentrator/inogen/), [$2,795 portable](https://www.theseniorlist.com/portable-oxygen-concentrator/inogen/rove-6/)). Do not buy oxygen equipment without a prescription.

## 6. Monthly budget: one third of $10,000

**Monthly, room package**

The Car and Jet packages cost about $515 less, mostly because they have one robot. A household with several packages pays for insurance once and can share the Room package's two robots.

| | Employer pays its share | Family pays full premium |
|---|---|---|
| Health insurance, average family plan | $622.58 | $2,358.58 |
| Care Bot lease, 2 (price anchor) | $998.00 | $998.00 |
| Saving toward deductibles | $325.83 | $325.83 |
| Dental, vision and hearing (allowance) | $200.00 | $200.00 |
| Medicines and restocking (allowance) | $100.00 | $100.00 |
| Power for the room and two robots (allowance) | $20.00 | $20.00 |
| Replacement reserve | $109.13 | $109.13 |
| Total | $2,375.55 | $4,111.55 |
| Left under the ceiling | $957.78 | -$778.22 |

- **Health insurance counts toward the one third.** A family with an employer's share fits easily. A family paying the whole [average premium](https://www.kff.org/private-insurance/workers-now-pay-7471-on-average-annually-for-family-health-coverage-up-9-or-621-from-2025-benchmark-employer-health-benefits-survey-finds/) is $778.22 over. Its premium would have to be about $1,580 a month or less.
- **No clinic membership.** Robots take the hand-offs, so the earlier $406.92 a month for a human doctor's practice is gone. Until those robots exist, a family needs its own doctor.
- **The robot figure is only an anchor:** the [$499 a month lease each](https://www.eweek.com/news/how-much-does-a-humanoid-robot-cost/) of a home chore robot. A robot cleared for care will probably cost more.
- **Deductibles** assume two people each reach the [$1,955 average](https://www.fiercehealthcare.com/payers/kff-employer-family-premiums-5-28k-2026).

## 7. Safety rules

1. **911 first** for chest pain, trouble breathing, stroke signs, heavy bleeding, seizure, a severe allergic reaction, or anyone who will not wake. Poison Help: 1-800-222-1222. Mental health crisis: 988. These are US numbers.
2. **A normal reading does not rule out an emergency.** This applies to robots too.
3. **Bed rails can trap and kill.** The FDA has [reports of deaths](https://www.fda.gov/medical-devices/bed-rail-safety/safety-concerns-about-bed-rails). Do not use this bed for a small child, and ask a clinician before using rails for anyone confused, sedated or very weak.
4. **Medicines stay locked up**, in original packaging. Children's doses come from the label, a pharmacist or their doctor.
5. **Check the kit monthly**, by person or by robot, using [`kit-check`](../robot/protocols/kit-check.json).

## 8. Accepted when

- [ ] A doctor, a paramedic, a nurse and a pharmacist have reviewed each package.
- [ ] A live cart for each package is within budget.
- [ ] Room: the AED reaches the bedside in under 1 minute, at night.
- [ ] Car: the compartment stays in range through a hot week without draining the car.
- [ ] Jet: the go-bag passes security and fits under a seat, and the operator has approved the rest in writing.
