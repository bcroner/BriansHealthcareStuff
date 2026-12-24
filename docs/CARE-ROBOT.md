# The Care Bot, version 0.2

**The owner's design decision:** all care, at every price level, is done by AGI robots that follow specific written instructions, the same ones human nurses and doctors must follow.

**Where it stands today:** no such robot exists. [GrabABot](https://github.com/bcroner/GrabABot) has a safety supervisor and a bridge to a real research robot, but no care skills. This page is the route from here to the design.

## 1. How it works

1. **Every action comes from a protocol**: numbered, versioned, and approved by a named clinician.
2. **The robot does what the step says and nothing else.** It cannot invent a step.
3. **Everything is logged**: protocol, version, step, result.
4. **Same protocol, every level.** A step works the same way in a bedroom and in a $1.00T hospital.

[`robot/protocol.py`](../robot/protocol.py) does this now, in simulation. It refuses to run on a real person unless a reviewer is named. Two sample protocols are included, **neither reviewed**. Try one:

`python3 robot/protocol.py robot/protocols/unresponsive.json`

## 2. When the protocol runs out

Protocols do not cover every patient. Many contain steps like "notify the physician" or "use clinical judgment", and those need an answer a robot can execute.

The evidence cuts both ways:

- **For robots:** doctors in the same area [differ widely in how often they give appropriate care](https://news.harvard.edu/study-finds-significant/), even where clear guidelines have existed for years. A robot would be consistent.
- **Against protocol-only care:** guidelines are mostly written for one disease at a time. Family doctors report they [fit poorly when a patient has several](https://pmc.ncbi.nlm.nih.gov/articles/PMC4636666), and that they adjust for the person.

So the runner has one fixed rule: **anything the protocol does not list ends in a hand-off.** That includes an unexpected answer, a failed action, a dead sensor, or the patient saying no.

**Hand-off goes to** a licensed human clinician, or 911. **[proposed]** Later it could go first to a more capable robot at the next price level, with a human wherever the law requires one.

## 3. Levels of robot care

A robot is allowed up to a set level. A step above it ends in a hand-off.

| Level | Robot does | Needed first |
|---|---|---|
| **0** | Watch, remind, call for help, guide a person | Reviewed protocols, home safety tests |
| **1** | Fetch, clean, carry, read instruments | Reliable grasping; a stop button that always works |
| **2** | Touch: help someone sit up, run the patient lift, change a dressing | FDA clearance for that use; force limits tested on dummies |
| **3** | Give medicines already prescribed | Everything above, plus identity, dose and allergy checks |
| **4** | Diagnose, prescribe, do procedures | Clearance for each use, and a change in law in most places |

**What is real in 2026:**

- Hospital robots such as Moxi [carry supplies and medicines](https://www.cbsnews.com/news/robots-hospitals-health-care-moxi) and leave touching patients to staff. That is level 1.
- State and federal rules [restrict prescribing to licensed professionals](https://thenextweb.com/news/utah-ai-prescription-refills-doctronic?type=AI). Utah waived its rules for one AI that renews existing prescriptions, and the state's medical licensing board asked for a halt.
- So levels 0 and 1 can be built now. Level 4 depends on lawmakers as much as engineers.

## 4. Rules at every level

1. **911 first.** The robot never delays the call to finish a protocol.
2. **The patient can refuse**, at any time, and can always ask for a human.
3. **A stop button and a stop word** halt motion at once, without dropping or trapping anyone.
4. **Losing power, network or a sensor** means: stop safely and hand off.
5. **No self-changes.** The robot cannot edit protocols or raise its own level.
6. **Cameras and records belong to the patient.** Nothing leaves the home without consent, except in an emergency call.
7. **Someone is accountable.** Each protocol and each robot has a named responsible party and insurance.

A known gap: at levels 0 and 1 the robot cannot do CPR. If a person collapses with nobody else there, it can only call for help and bring the AED. That is why two adults still take the class.

## 5. Next steps

1. Get `kit-check` reviewed. It touches equipment, not patients, so it is the safest first job.
2. Connect the runner to GrabABot's safety supervisor, so either one can stop the robot.
3. Run `kit-check` on the research robot.
4. Have a nurse list the ten most common home-care tasks, and write a protocol for each.
5. Ask the FDA early which level 2 uses need clearance, and by which route.
