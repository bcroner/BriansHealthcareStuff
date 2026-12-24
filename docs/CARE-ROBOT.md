# The Care Bot, version 0.5

**The owner's design decision:** all care, at every price level, is done by AGI robots that follow specific written instructions, the same ones human nurses and doctors must follow. No human clinicians are in the chain of care.

**Where it stands today:** no such robot exists. [GrabABot](https://github.com/bcroner/GrabABot) has a safety supervisor and a bridge to a real research robot, but no care skills. This page is the route from here to the design.

## 1. How it works

1. **Every action comes from a protocol**: numbered, versioned, and signed off by a named reviewer.
2. **The robot does what the step says and nothing else.** It cannot invent a step.
3. **Everything is logged**: protocol, version, step, result.
4. **Same protocol, every level.** A step works the same way in a bedroom and in a $1.00T hospital.

[`robot/protocol.py`](../robot/protocol.py) does this now, in simulation. It refuses to run on a real person unless a reviewer is named. There are [ten home-care protocols](PROTOCOLS.md) plus a kit check and an unresponsive-person protocol. **None has been reviewed.** Try one:

`python3 robot/protocol.py robot/protocols/unresponsive.json`

## 2. When the protocol runs out

Protocols do not cover every patient. Many contain steps like "notify the physician" or "use clinical judgment", and those need an answer a robot can execute.

The evidence cuts both ways:

- **For robots:** doctors in the same area [differ widely in how often they give appropriate care](https://news.harvard.edu/study-finds-significant/), even where clear guidelines have existed for years. A robot would be consistent.
- **Against protocol-only care:** guidelines are mostly written for one disease at a time. Family doctors report they [fit poorly when a patient has several](https://pmc.ncbi.nlm.nih.gov/articles/PMC4636666), and that they adjust for the person.

So the runner has one fixed rule: **anything the protocol does not list ends in a hand-off.** That includes an unexpected answer, a failed action, or a dead sensor. If the patient says no, the task ends. If they cannot answer, a [best-interest check](DECISIONS.md) decides.

### The hand-off chain is all robots

| Step | Who | What it does |
|---|---|---|
| 1 | The robot at the bedside, car or jet | Runs the protocol |
| 2 | House or clinic robot | Takes over with the full log. Hands-on tasks start over, asking the person again. A dose that may have been given is never repeated |
| 3 | Hospital robot | Same, with more skills and equipment |
| 4 | Research hospital robot | Hardest cases; writes new protocols from what went wrong |
| No robot can continue | The last robot | Tells the person and family what was found, and that it needs care the robots cannot give |
| **Any emergency sign** | 911 | Called at once, by the first robot. It never waits for the chain |

`run_chain()` in [`robot/protocol.py`](../robot/protocol.py) does this now, in simulation.

A more capable robot must bring **something new**: another skill, sensor or protocol. Passing a problem to a second robot with the same limits only adds delay.

911 still reaches human dispatchers and ambulance crews. The project does not run its own ambulances, so removing that step would leave people with nobody.

## 3. Levels of robot care

A robot is allowed up to a set level. A step above it ends in a hand-off.

| Level | Robot does | Proof needed before it touches a patient |
|---|---|---|
| **0** | Watch, remind, call for help, guide a person | Reviewed protocols, home safety tests |
| **1** | Fetch, clean, carry, read instruments | Reliable grasping; a stop button that always works |
| **2** | Touch: help someone sit up, run the patient lift, change a dressing | Force limits tested on dummies, then supervised trials with volunteers |
| **3** | Give medicines | Everything above, plus identity, dose and allergy checks with a measured error rate |
| **4** | Diagnose, prescribe, do procedures | Trials for each use showing results at least as good as good human care |

**The proof is there to protect patients, whatever the law says.** A robot that has not been tested can injure or kill someone.

**What is real in 2026:** hospital robots such as Moxi [carry supplies and medicines](https://www.cbsnews.com/news/robots-hospitals-health-care-moxi), which is level 1. Levels 2 to 4 still have to be built and proven.

**Legal status, for the record:** the design does not depend on today's law, but operating it does. Prescribing is [restricted to licensed professionals](https://thenextweb.com/news/utah-ai-prescription-refills-doctronic?type=AI), and robots that treat patients are likely to count as medical devices under FDA rules. Utah's waiver for an AI that renews prescriptions shows one legal way in: a state-approved pilot.

## 4. Rules at every level

1. **911 first.** The robot never delays the call to finish a protocol.
2. **The patient can refuse**, at any time, and can leave for human care elsewhere. The robot never blocks that.
3. **A stop button and a stop word** halt motion at once, without dropping or trapping anyone.
4. **Losing power, network or a sensor** means: stop safely and hand off.
5. **No self-changes.** The robot cannot edit protocols or raise its own level.
6. **Cameras and records belong to the patient.** Nothing leaves the home without consent, except in an emergency call.
7. **Someone is accountable.** Each protocol and each robot has a named responsible party and insurance.

A known gap: no protocol here covers CPR or clearing a choking person's airway. If someone collapses or chokes with nobody else there, the robot can only call for help and bring the AED. That is why two adults in the family still take the class.

## 5. Next steps

1. Get `kit-check` reviewed. It touches equipment, not patients, so it is the safest first job.
2. Connect the runner to GrabABot's safety supervisor, so either one can stop the robot.
3. Run `kit-check` on the research robot.
4. Have a nurse, a pharmacist and a physical therapist correct the [ten drafts](PROTOCOLS.md). Start with the medicine reminder and the after-a-fall check, which involve no lifting and no handling of medicine.
5. Pick one level 2 task and design its trial, including how it is stopped if someone is hurt.
