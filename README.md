# BriansHealthcareStuff

Healthcare at five price levels, from a kit that rides in a car to a national research hospital. Care is done by AGI robots that follow the same written protocols human nurses and doctors follow, with no human clinicians in the chain of care.

Monthly expenses are up to 1/3 of the upfront price, including health insurance.

$10.0K: Entry-level. Three packages: one for a room, one for a car, one for a smaller regional jet.

$1.00M: An entire house, or a transoceanic jet.

$100.M: Network of healthcare clinics or doctors' private practices.

$10.0B: Network of regional hospitals.

$1.00T: Network at the scale of a giant VA hospital, the hospital the US President goes to (Walter Reed), a research hospital, or an institute like the Broad Institute or Scripps Research.

## Specification

Version 0.8, draft:

- [docs/SPEC.md](docs/SPEC.md): all five price levels
- [docs/TIER-10K.md](docs/TIER-10K.md): the three $10.0K packages in detail
- [docs/CARE-ROBOT.md](docs/CARE-ROBOT.md): the robots, what they may do, and when they hand off
- [docs/PROTOCOLS.md](docs/PROTOCOLS.md): ten home-care protocols, drafts for review
- [docs/DECISIONS.md](docs/DECISIONS.md): patient first, with cost limits set by one-person-one-vote on NOMGR
- `policy/`: turns votes into the care list robots follow
- `robot/`: the protocols as data, and the program that runs them, for simulation only
- `data/tier-10k.json`: every price and assumption. Check it with `python3 tools/tier.py`

**In an emergency, call 911 or your local emergency number first.** Nothing here is medical advice, and no clinician has reviewed it yet. The care robot does not exist yet.

Licensed AGPL-3.0-or-later.
