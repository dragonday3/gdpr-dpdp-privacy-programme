# Scoring method

> Fictional company. Portfolio exercise. Not legal advice.

Fixed before anything was scored, together with version 1 of the [company profile](../data/profile.yml). Any later change goes in the changelog below with a date and a reason.

The scales are written for this project. Legal references (L-NN) are in [`data/sources.yml`](../data/sources.yml).

## 1. Rules for every score

1. Every score cites facts (P-NNN), and says in a sentence why it is not one step lower or higher.
2. If a fact is missing, write "not evidenced" and judge as if the safeguard were absent.
3. If two levels fit, take the higher.
4. Risk means risk to the people the data is about. Fines, lost clients and bad press are not counted.
5. Scores support a decision. They do not make it, and "compliant" is never a result.

## 2. Which activities need an impact assessment

Every activity in the profile is screened. Answer yes or no, with a reason, to:

- the three cases in GDPR Art. 35(3), and
- the nine criteria in WP 248: scoring or profiling; automated decisions with a significant effect; systematic monitoring; sensitive data; large scale; matching datasets; vulnerable people (employees count); new technology; blocking a right, service or contract.

| Answers | Result |
|---|---|
| Any Art. 35(3) case | Assessment needed |
| Two or more criteria | Assessment needed, unless a written reason says why not (L-21) |
| One criterion | Judgement, with a written reason |
| None | Not needed |

Then check the Dutch and Irish authorities' own lists, which can add activities. The screening also says **whose** duty the assessment is: it falls on the controller (L-20).

An activity the GDPR does not cover is screened too, with the result "no duty". An activity that has ended gets "was needed before it started".

## 3. Risk to people

Score each risk twice: **now**, with the safeguards the facts show, and **after** the planned measures.

**Severity:** what happens to the person if it goes wrong.

| | Level | Meaning |
|---|---|---|
| 1 | Minor | Annoyance or a little lost time. Fixed easily. |
| 2 | Limited | Real inconvenience, cost or stress, but the person can put it right with some effort. |
| 3 | Serious | Significant harm that changes something important for the person. Hard to put right. |
| 4 | Severe | Lasting or irreversible harm to health, livelihood, safety or freedom. |

**Likelihood:** how often it is expected to happen, given the safeguards. Missing or unreviewed safeguards are a reason for a higher level, not a level of their own.

| | Level | Meaning |
|---|---|---|
| 1 | Remote | Not expected within three years. |
| 2 | Possible | Could happen once in three years. |
| 3 | Likely | Expected within the next 12 months. |
| 4 | Near certain | Already happens, or follows from how the system works. |

**Level:**

| Severity ↓ / Likelihood → | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **4** | Medium | High | Very high | Very high |
| **3** | Medium | Medium | High | Very high |
| **2** | Low | Medium | Medium | High |
| **1** | Low | Low | Low | Medium |

The level is looked up by the build, never typed. The number of people affected is written next to the score and does not change it. Between risks of the same level, the one affecting more people comes first.

A planned measure lowers a score only if it has an owner and a date, and only on the scale it really affects. Access controls lower likelihood. Collecting less data can lower severity.

| Level after measures | What follows |
|---|---|
| Low | Accept and record. |
| Medium | Accept with a named owner and a review date. |
| High or Very high | The level stays on record with a written decision. If it cannot be brought down, the controller must consult its authority (L-45). |

## 4. Vendors

**Exposure** comes first and decides how much evidence to ask for.

| Exposure | When |
|---|---|
| High | Special category data, CVs, pay or bank data, or full access to production |
| Medium | Any other personal data |
| Low | Business contact details only |

A vendor takes the highest line that fits.

**Seven checks**, each answered met, partly, not met or not evidenced:

1. Contract with the terms GDPR Art. 28(3) asks for
2. Sub-processors known, with notice of changes
3. Place of processing known, with a valid transfer route where one is needed
4. Security evidence that is current (24 months or newer) and covers the service used
5. Breach notice fast enough for the company to meet its own duties
6. Deletion or return at the end, and limits on keeping data meanwhile
7. No use of the data for the vendor's own purposes, or a clear basis for it

At High exposure all seven checks count. At Medium, checks 1, 3, 4, 5 and 6 count. At Low, checks 1 and 3 count. The others are still answered.

**Rating:** a judgement, with its reason.

| Rating | Meaning |
|---|---|
| Accept | Every check that counts at this exposure is met, or is partly met with a reason why that is enough. |
| Accept with conditions | Named shortfalls can be fixed by a set date, and using the vendor until then is defensible. |
| Do not accept | A shortfall is too serious to carry, or cannot be fixed. Stop or replace. |

## 5. Gaps

| Priority | When |
|---|---|
| High | A duty in force today with nothing in place, or a gap behind a High or Very high risk |
| Medium | A duty in force today that is partly met, or a DPDP duty starting on 13 May 2027 with nothing in place |
| Low | Everything else |

If a duty applies only in one branch of an open question, the gap is rated as if that branch were true, marked "only if", and counted separately from the rest. If the priority depends on a reserved rating that has not been made, it reads "waiting for the reserved item".

## 6. Assessed in words, not scored

- **Legitimate interests:** purpose, necessity and balance, in that order. Failing one ends it.
- **Transfers to India:** route, Indian law and practice, extra measures, conclusion. The steps are fixed in the transfer assessment, after EDPB Recommendations 01/2020 have been read, and before its conclusion is written.
- **Breach and request decisions:** facts, decision, reason, time. The risk scale can inform a breach decision and does not replace it.

## Changelog

- 2026-12-29: section 2 names two more results, "no duty" and "was needed before it started". Reason: the profile has activities outside the GDPR and one that has ended, and the first version had no result for them. No score had been given. The other rules are unchanged.
