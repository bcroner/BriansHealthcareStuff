# How care decisions are made, version 0.4

**The owner's principle:** maximize the patient's health and well-being first, while making sure this does not come at an unbearable cost to society. Maximizing social value is the reason for maximizing patient health.

**Who decides:** the people, directly, one person one vote, on [NOMGR](https://github.com/bcroner/NOMGR). No committee, no officials, no doctors' panel, no owner's veto. That covers cost limits, appeals, and what care is possible for people who cannot speak for themselves.

The sections below turn that into rules a robot can follow. Anything not in those two decisions is **[proposed]**.

## 1. Two questions, kept apart

| Question | Who answers it | When |
|---|---|---|
| **What is best for this patient?** | The robot caring for them | At the bedside, every time |
| **What can society bear?** | The people, by vote on NOMGR | In advance, the same for everyone |

**A bedside robot never weighs cost.** It cannot see one, and no protocol may ask about one. The tests enforce this.

**Why keep them apart:** the principle can be read in a dangerous way. If a robot could weigh a patient's "social value", it could decide that someone old, disabled or poor is not worth treating. That would defeat the principle: people who fear being judged by their caregiver hide symptoms and avoid care, and everyone's health suffers. So social value here means the good that comes from **caring well for everyone**. It is never a score for a person.

## 2. When the patient can answer

They decide. No means no, at any step, even when the robot disagrees. The robot says plainly what it thinks is best and what could happen, and asks once.

## 3. When the patient cannot answer

This covers people who cannot understand or respond, such as someone with advanced dementia. The robot may go ahead only if **all** of these are true:

1. The care is in their care plan.
2. It helps their health or comfort today.
3. Nothing in their past wishes, or their chosen decision-maker's instructions, says no.
4. It is the gentlest way to do it.
5. They look calm.

If they pull away or get upset, the robot stops, comforts them, and tries later in a different way. **It never holds anyone down.** The [Alzheimer's Association](https://www.alz.org/help-support/caregiving/daily-care/bathing?form=FUNJJLUZQLZ) gives the same advice for bathing. If the same care has already been put off twice, it goes to a more capable robot to find another way, so gentleness does not turn into neglect.

**Medicine is stricter.** The prescription must say it is for someone who cannot agree, and their decision-maker must have agreed. It is never hidden in food.

### When nobody can speak for them

**They get the care that is possible, and the people's vote says what is possible.** A patient with no family, no decision-maker and no recorded wishes gets everything on the voted care list, medicine included, just like anyone else. Being alone is never a reason to get less.

Three safeguards, because nobody is there to notice a mistake:

1. **Search first.** Look for a friend, neighbor or anyone who knows them well, and keep looking. The [American Geriatrics Society](https://eurekalert.org/news-releases/674278) advises this too.
2. **A second robot checks** the prescription, allergies and likely benefit on its own, and must agree. If they disagree, it goes up the chain.
3. **Start with the least that works,** and review it often.

Treatment is not held up while the search goes on.

**Emergencies:** the robot calls 911 at once. It does not need permission to do that.

This follows the shape of England's [Mental Capacity Act](https://www.legislation.gov.uk/ukpga/2005/9/notes/division/6/1/2/3), which requires best interests, weighs past and present wishes, and keeps the person involved. US rules vary by state.

## 4. How the vote sets limits

**Everything is provided until the people vote to limit it.** While a vote is open, nothing changes.

| Vote | Bar **[proposed]** | Minimum turnout |
|---|---|---|
| Limit a treatment | More than half of those who vote | None |
| Bring any treatment back | More than half of those who vote | None |
| Limit protected care | Three quarters of those who vote, NOMGR's bar for ratifying an amendment | Half of everyone on the roll **[proposed number]** |

**Decided: no minimum turnout, except for protected care.** If one person votes on an ordinary treatment, that person decides. Power comes with the responsibility to use it, and not voting leaves the decision to those who do. Protected care is different because a mistake there kills people before anyone can vote it back.

Two things make the responsibility fair **[proposed]**:

- **Notice.** Every ballot is announced well ahead, to everyone on the roll, and by name of treatment to the patients now receiving it.
- **A way to vote from bed.** Skipping a vote is only a choice if voting was possible. Someone unconscious or in surgery did not neglect a duty.

**Protected care:** emergency care, pain relief, food and water, being kept clean, and company at the end of life.

**What goes on the ballot:** the treatment and the condition, how many patients it affects, what they would lose, what care the money would pay for instead, and which cheaper ways were tried. A question missing any of these cannot be put. A cost is unbearable only if paying it **takes needed care from other patients who would lose more**; voters see both sides of that.

**A ballot is about a treatment, never about a kind of person.** "Drug X for late-stage cancer" can be put to a vote. "Care for people over 80", "care for disabled people" or "care for Mr. Smith" cannot. Most voters could need drug X one day. Many will never belong to the group they would be voting against.

**Robots do not vote.** NOMGR's roll holds only human beings. Care Bots also never advise patients how to vote or fill in a ballot for them.

### Why any limit on a majority vote

This is the one place where these rules hold the majority back, so it needs a reason. NOMGR already does the same: no vote there can punish someone under a law passed after the act, or spend gold the fund does not have. Those rules are about what a question may ask, not who decides.

Healthcare needs one more, because most voters are healthy. The people a limit hurts are always few, often too ill to vote, and easy to outvote. **Oregon tried a public ranking of care** around 1990. At its community meetings, [two thirds of those attending were health care providers and only 5% were on Medicaid](https://facultystaff.richmond.edu/~bmayes/pdf/oregon_i.pdf), the program being ranked. The first plan was [rejected as inconsistent with the Americans with Disabilities Act](https://pmc.ncbi.nlm.nih.gov/articles/PMC1113411). A vote of everyone fixes the first problem. Only a rule about the question fixes the second.

### Appeals

Also decided by vote:

- **"This limit is wrong."** Anyone may put a vote to bring the treatment back.
- **"The limit was applied to me wrongly."** A NOMGR case, decided by everyone. It asks only whether the rule was broken.

**A patient's records never go on a ballot.** The question describes the facts without a name, and only what the patient agrees to share. If the patient cannot agree, a stand-in description with no identifying details is used.

**Votes take time and illness does not wait.** Care already being given continues until the appeal is decided.

### In code

[`policy/carelist.py`](../policy/carelist.py) turns vote results into the list robots follow. The robot is told only "provide" or "not provided here", never the cost or the count. It uses NOMGR's ballot fields, but is not connected to NOMGR yet. One difference: **in NOMGR an exact 50-50 tie passes; here a tie changes nothing.** The word check that refuses ballots about people catches obvious wording only, so a clever question could slip through.

## 5. At each price level

| Level | How cost is handled |
|---|---|
| $10.0K and $1.00M | The household's budget: one third of the upfront price a month. If money runs short, cut equipment upgrades and spares first, never the care itself |
| $100M and up | The voted care list, under section 4. It limits what the network pays for, not what a family buys itself |

## 6. Still to decide

- **Which roll votes?** Everyone on NOMGR, or everyone the network serves?
- **The bars** in section 4, the turnout number for protected care, and how much notice a ballot needs.
- **How do very ill people vote?** They need a way that works from a hospital bed.
- **Who writes the ballot facts?** Whoever does has real power over the result. One option: anyone may write them, and opponents may add a reply of equal length.
