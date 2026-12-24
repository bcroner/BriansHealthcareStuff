# BriansHealthcareStuff specification, version 0.1

**Status: draft.** The $10.0K level is worked out in [TIER-10K.md](TIER-10K.md). The other four are outlines.

Text marked **[proposed]** is a suggestion that is not in the README and needs the owner's yes or no.

## 1. The five levels

Each costs 100 times the one before it.

| Level | Upfront | Monthly **[proposed]** | Place | Job **[proposed]** |
|---|---|---|---|---|
| 1 | $10.0K | $3,333 | Automobile, single bedroom, smaller regional jet | Keep someone alive until help arrives; recover in one room |
| 2 | $1.00M | $333,333 | Entire house, transoceanic jet | Hospital-level care at home for one household; treat someone hours from land |
| 3 | $100M | $33.3M | Clinic, doctor's private practice | Prevent, diagnose and treat without a hospital stay |
| 4 | $10.0B | $3.33B | Regional hospital | Emergency, surgery, birth and intensive care for a region |
| 5 | $1.00T | $333B | Giant VA hospital, Walter Reed, research hospital, Broad Institute, Scripps Research | Hardest cases, training, and new cures |

## 2. Rules common to every level **[proposed]**

| Rule | Meaning |
|---|---|
| Monthly ceiling | One third of upfront, as in [SophiesBakeries](https://github.com/bcroner/SophiesBakeries). |
| Hand-off | Every level knows when to pass a patient up, and how. A level that cannot hand off is not finished. |
| One record | The patient owns a record that moves with them, in the FHIR standard format. |
| Clinicians decide | Software and robots measure, remind, fetch and lift. A licensed person diagnoses, prescribes and operates. |
| Cleared devices | Anything that diagnoses or treats is FDA-cleared or approved. The project's own designs start with things that are not medical devices, such as bags, mounts and furniture. |
| Emergency care first | Nobody is refused emergency care over payment. |

## 3. Decision needed: what the three upper prices buy

The $10.0K price matches a real shopping list. The upper three are far above what one building costs:

| Level | Real cost of one | The price would cover |
|---|---|---|
| $100M | Fitting out outpatient space averages [$412 per sq ft](https://www.jll.com/en-us/insights/benchmarking-the-cost-of-fit-outs-for-todays-outpatient-care-environment), so $4.12M for a 10,000 sq ft clinic, before the building shell | About 24 clinics |
| $10.0B | A 300-bed replacement hospital [can exceed $1B](https://webiis08.mondaq.com/unitedstates/healthcare/1718922/who-can-afford-a-billion-dollar-replacement-hospital) | Up to 10 hospitals |
| $1.00T | The VA hospital in Aurora, Colorado cost [just under $1.7B](https://www.cpr.org/news/story/auroras-delayed-budget-busting-va-hospital-to-finally-open) | About 590 of them |

$1.00T is also about six years of [all VA medical care at the 2026 level, $167.7B](https://www.appropriations.senate.gov/imo/media/doc/fy26_mcva_bill_summary_-_majority.pdf), or over 1,300 years of the [Broad Institute's 2026 core revenue, about $748M](https://www.broadinstitute.org/node/5559736).

The monthly rule breaks at the top: $333B a month is about twice what VA medical care gets in a year.

| Option | Effect |
|---|---|
| **A. Network budget [proposed]** | The price funds many sites plus training, research and a permanent endowment. Each level gets a separate cost per site. Keeps the README's prices. |
| B. One site per level | Prices drop to real single-site costs. Loses the 100x steps. |
| C. Spend it all on one site | Keeps the prices, but nobody has a hospital design that could use the money. |

Sections 5 to 7 assume A. For level 5, an endowment fits better than a monthly ceiling.

## 4. Level 2: $1.00M, entire house or transoceanic jet

- **House:** step-free entry, wide doors, accessible bathroom, elevator or lift if there are stairs; one care suite with ceiling lift, medical bed and room for visiting nurses; whole-house air filtration and water treatment; generator plus battery; remote monitoring; a contract for nurse visits, home imaging and lab draws.
- **Jet:** approved stretcher installation, oxygen supply, patient monitor, power, and a ground-based doctor on call. A trained attendant flies when there is a patient. Equipment alone does not make it an air ambulance.
- **Hardest problem:** an ocean crossing can put the nearest hospital hours away. The design must state how long it can keep someone stable.
- **Links to:** [BriansPrivateJets](https://github.com/bcroner/BriansPrivateJets).
- **Decide first:** house, jet, or both within $1.00M? Is certifying the jet installation a separate budget?

## 5. Level 3: $100M, clinic or private practice

- **Purpose:** a repeatable clinic people can use the same day, with evening and weekend hours.
- **Site:** exam rooms, procedure room, lab, X-ray and ultrasound, pharmacy, dental, vision, mental health, physical therapy, and video visits.
- **Private practice version:** one to three doctors in a smaller copy of the same design, sharing the network's lab, billing and records.
- **Rules:** professional and facility licenses, CLIA for labs, DEA registration for controlled drugs, HIPAA privacy, radiation rules, accessibility, malpractice cover. They vary by state.
- **Decide first:** first city, cost per site, who employs the doctors. Some states restrict non-doctors from owning practices.

## 6. Level 4: $10.0B, regional hospital

- **Purpose:** the place levels 1 to 3 send their emergencies.
- **Services:** emergency and trauma, operating rooms, intensive care, birth and newborn care, heart and stroke care, cancer care, imaging, dialysis, inpatient mental health, helipad.
- **Resilience:** keeps running through a long power, water or network failure, and expands for a disaster or epidemic.
- **Rules:** everything in level 3, plus hospital license, Medicare certification, EMTALA, trauma designation, and in some states a certificate of need.
- **Decide first:** region, bed count, build new or take over a failing hospital.
- **Main limit:** nurses and doctors, not buildings. Staffing and training come before construction.

## 7. Level 5: $1.00T, national medical center and research institute

- **Purpose:** the hardest cases, and the research that improves every other level.
- **Hospital:** veterans' care including prosthetics, spinal injury, burns, blindness and trauma recovery; every specialty; a secure suite for a head of state. Walter Reed has [251 beds and about 6,600 full-time staff](https://freida.ama-assn.org/institution/230275), so "giant" is about depth, not beds alone.
- **Institute:** genomics, drug discovery, imaging, data science, vaccine and medicine manufacturing, and clinical trials beside the patients they serve.
- **Rules:** everything in level 4, plus independent ethics review of human research, FDA oversight of trials, biosafety, and animal research rules.
- **Output:** results, data and methods published openly, with patients' privacy protected, and useful findings pushed down to level 1.
- **Decide first:** one campus or several, relation to the VA and the military, how the endowment is split between care and research.

## 8. Names

Walter Reed, the VA, the Broad Institute, Scripps Research and all product makers are reference points for quality and scale. None is connected with this project.

## 9. Road to version 0.2

1. Settle section 3 and the questions in [TIER-10K.md](TIER-10K.md).
2. Have a doctor, a paramedic and a pharmacist review the $10.0K level.
3. Assemble the go-bag and run the practice drill.
4. Write the hand-off sheet: one page that goes with the patient from level 1 to an ambulance.
5. Flesh out the $1.00M level.
