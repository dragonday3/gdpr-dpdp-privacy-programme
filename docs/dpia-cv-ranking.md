# Impact assessment: CV ranking

> Fictional company. Portfolio exercise. Not legal advice.

**Not finished on purpose.** The risk ratings (R-01) and the final recommendation (R-02) are reserved decisions in the [runbook](runbook.md) and are blank. This page holds the facts, the legal questions, the risks and the possible measures. It covers CV ranking today (A-04) and the past tuning on client CVs (A-05). Facts (P-NNN) are in the [profile](../data/profile.yml), legal points (L-NN) in the [source list](../data/sources.yml).

## 1. In what capacity this is written

The company designed the ranking and runs it for its clients. Whether it acts as processor or as controller is open (Q-02), and so is whose duty this assessment is. It is therefore written in two capacities at once:

| If the company is | This page is | Who must decide on it |
|---|---|---|
| Processor | A product assessment that helps clients with their own. It does not replace theirs (L-20, L-78). | Each client, for its own vacancies |
| Controller, alone or with the client | The company's own assessment, due before the processing began (L-20) | The company, together with the client if they decide jointly |

Whether the GDPR binds the company directly is also open (Q-01). If it does not, the duties below fall on the clients, who pass them on by contract.

Nobody outside the company was asked: no applicant, client or works council (GDPR Art. 35(9)). There is no data protection officer to ask (P-035).

## 2. What happens

| Step | What happens | Facts |
|---|---|---|
| 1 | An applicant uploads a CV on a job page with the client's logo. | P-008 |
| 2 | The CV goes to a vendor in the United States, V-02, which turns it into text and fields. | DF-03, TR-02 |
| 3 | The ranking service compares the text with the job description and gives a score from 0 to 100. | P-010, DF-04 |
| 4 | The recruiter sees the list sorted by score, with the matched keywords. | P-010 |
| 5 | If the client chose a cut-off, applications below it are hidden. A recruiter can open the hidden list. | P-011 |
| 6 | The client makes the hiring decision for its own vacancy. | A-03 |

**Human involvement.** The recruiter works with the list. For hidden applications a person is involved only if someone opens the list, and the company does not know how often that happens (P-011).

**The earlier version** was tuned on client CVs and hiring outcomes in 2025 and ran until February 2026. The current version was built from synthetic CVs (P-013, P-014). Whether the copy and the earlier model were deleted is not recorded (P-040).

**Purpose:** score and sort applications for the client's vacancy. **Keeping:** scores in the production databases are deleted within 90 days after a client leaves. For a client that stays, no period is recorded for scores, nor for the ranking service's own copy. Clients can set a period for applications (P-028). The full record is in [records of processing](records.md), A-04 and A-05.

## 3. The open role, both ways

The facts on who decides what are P-010 to P-015 and P-040. A recruiter that matches CVs with its own database can be a joint controller for the matching, while a supplier that only follows instructions is a processor (L-14). A processor may choose some practical means itself, but one that decides purposes and means counts as a controller for that processing (L-100). Neither branch is preferred here. Counsel to confirm.

| Question | If processor | If controller |
|---|---|---|
| Legal basis | The client's. Which one is not recorded. | The company needs its own. None is recorded or shown. |
| Informing applicants | The client's duty. The company supplies the facts. | The company's own duty as well, or shared by an arrangement (GDPR Art. 26) |
| Automated decisions | The client answers for them. The company builds what the client needs to do so. | The company answers for its part as well |
| Tuning on client CVs | Needs the client's instruction. None is recorded (P-015). | A new purpose, which must be compatible with the first one or have consent or a law behind it (GDPR Art. 6(4)). No such test is recorded. |
| Transfers | The clauses for processors are the ones signed (P-022). | Those clauses were not written for this role. See the [transfer page](transfers.md). |

## 4. Necessity and proportionality

These are the questions a decision has to answer, with the facts on each side. The answer belongs to R-02.

| Question | Facts |
|---|---|
| Does ranking serve the purpose? | It sorts a long list and shows matched keywords (P-010). No test of how well scores match a recruiter's judgement is recorded. |
| Is there a milder way? | Ranking can be switched off per job, and is on by default (P-012). Hiding is a separate choice of the client (P-011). |
| Is only needed data used? | The ranking compares the CV only with the job description (P-010). The model gets no photo or date of birth as a field, but the CV text can contain both (P-016). |
| Is it kept only as long as needed? | Clients can set a period, and some have. There is no default (P-028). |
| Can people use their rights? | The job page offers no review by a person (P-041). Requests are forwarded to the client and not tracked (P-030). |

## 5. Automated decisions (GDPR Art. 22)

Art. 22 applies when three things come together. They are checked for the two ways clients use the score.

| Condition | Sorting only | Hiding below a cut-off |
|---|---|---|
| There is a decision | A score can itself be a decision if the client draws strongly on it (L-22). That case was about credit scores. | Hiding sets an application aside. |
| It is based only on automated processing | Depends on whether recruiters really read further than the top of the list. Not recorded. | Yes for an application nobody opens. A person who could look but does not is no involvement (L-75). |
| It has a legal or similar effect | E-recruiting without human intervention is the GDPR's own example (L-75). | The same. |

**Result:** for hidden applications that nobody opens, the facts fit all three conditions. For sorting only, it depends on facts that are not recorded. Applying the credit score case to CV ranking is an inference. Counsel to confirm.

Where Art. 22 applies, the decision needs one of three grounds: necessary for a contract with the applicant, allowed by law, or explicit consent (L-79). None is recorded. A person must be able to look again, hear the applicant and change the outcome, except where a law sets other safeguards. The job page offers no such route (P-041). If the CV text shows health, religion or other special category data, stricter conditions apply (GDPR Art. 22(4)).

## 6. What applicants are told

- The controller must say that automated decisions are made, how they work and what follows from them, at least where Art. 22 applies (L-77).
- On request, and where Art. 22(1) applies, the applicant can have the procedure explained as it was applied to their own CV (L-76). A list of matched keywords exists (P-010). A plain explanation of the score is not recorded.
- The job page does not say that CVs are scored and does not name the company. It links to a privacy notice only if the client added one (P-008, P-041).
- What clients tell applicants themselves is not known (P-041). Nobody was told about the tuning (P-015).

## 7. Bias

- The company has not tested whether scores differ by gender, age, nationality or gaps in employment (P-016). So there is no evidence of a difference, and none that there is no difference.
- CV text can carry these traits directly, through a photo or date of birth, and indirectly, through names, schools, dates or wording.
- The earlier version learned from past hiring outcomes (P-013), which can carry past preferences. The current version was built from synthetic CVs written by the team (P-014), which can carry the team's assumptions.
- A test needs data about the traits it tests for. Using real applicants' data for it needs its own legal basis. Synthetic CV pairs that differ in one trait avoid that.
- Equal treatment law in the Netherlands, Ireland and India was not assessed. The EU AI Act lists systems that evaluate applicants as high-risk, with requirements from 2 December 2027 (L-24, L-25). That is context only.

## 8. Risks and possible measures

In the order a CV travels through the service. **The order is not a ranking.** The transfer to V-02 is listed with its facts only; the vendor itself is a separate reserved decision (R-03).

<!-- risks:start -->
| ID | Risk to people | Who | Facts |
|---|---|---|---|
| RK-01 | Applicants do not know that their CV is scored, or by whose software. | Applicants to clients that have ranking switched on | P-008, P-012, P-041 |
| RK-02 | A CV is read by a vendor in the United States, and the applicant does not know. | Applicants to all clients that use the recruitment module | P-008, P-026, V-02, DF-03, TR-02 |
| RK-03 | An application is hidden because of its score, and no person looks at it. | Applicants to clients that hide applications below a score | P-010, P-011 |
| RK-04 | An applicant cannot find out why they got a score, or ask a person to look again. | All applicants whose CV is scored | P-010, P-030, P-041 |
| RK-05 | Scores differ between groups of people for reasons that have nothing to do with the job. | All applicants whose CV is scored | P-014, P-016 |
| RK-06 | The score is wrong, for example because a CV words a skill differently from the job description. | All applicants whose CV is scored | P-010, P-012 |
| RK-07 | CVs are used to improve the product without the applicant or the client knowing. | Applicants whose CVs were used for the tuning in 2025, and later ones if it happened again | P-013, P-014, P-015, P-040 |
| RK-08 | Staff see CVs or scores that they do not need for their work. | All applicants to clients | P-018, P-021, P-042 |
| RK-09 | Outsiders get at CVs or scores, or the data is lost or changed. | All applicants to clients | P-018, P-019, P-021, P-034 |
| RK-10 | CVs and scores stay on file after the vacancy is closed. | Applicants to clients that have set no period | P-017, P-027, P-028 |
| RK-11 | An Indian authority gets access to CVs of people in the EU. | Applicants to EU clients | P-018, P-019, P-023, P-043 |

Possible measures. Every owner and date is a proposal that nobody has accepted yet. Dates show when the work could be finished, and nothing else.

| ID | For | Possible measure | Proposed owner | Proposed date |
|---|---|---|---|---|
| ME-01 | RK-01 | Give clients a standard text for the job page: that CVs are scored, what is compared, and what the score is used for. | Compliance | 2027-02-26 |
| ME-02 | RK-01 | Make a link to the client's privacy notice a condition for publishing a job page. | Engineering and product | 2027-03-31 |
| ME-03 | RK-02 | Name the vendors that receive CVs, and the countries, in the standard text for the job page. | Compliance | 2027-02-26 |
| ME-04 | RK-02 | Write down the transfer route and the contract terms for this step, and share them with clients. | Compliance | 2027-02-26 |
| ME-05 | RK-03 | Record how often hidden applications are opened, and show the client the number. | Engineering and product | 2027-02-26 |
| ME-06 | RK-03 | Replace hiding with sorting only, or ask a recruiter to confirm before an application is hidden. | Engineering and product | 2027-04-30 |
| ME-07 | RK-04 | Add a way to ask for a review by a person on the job page, sent to the client's recruiter. | Engineering and product | 2027-04-30 |
| ME-08 | RK-04 | Write a plain explanation of what the score compares, and include the score and matched keywords in answers to access requests. | Data and machine learning | 2027-03-31 |
| ME-09 | RK-05 | Test whether scores differ by gender, age, nationality and gaps in employment, with a written method, and repeat it for each new version. | Data and machine learning | 2027-04-30 |
| ME-10 | RK-05 | Remove names, photos, dates of birth and nationality from the CV text before it is scored. | Data and machine learning | 2027-03-31 |
| ME-11 | RK-06 | Compare scores with the judgement of recruiters on a sample, and publish the result to clients. | Data and machine learning | 2027-04-30 |
| ME-12 | RK-06 | Tell recruiters in the product what the score cannot see. | Engineering and product | 2027-02-26 |
| ME-13 | RK-07 | Find out whether the copy of the CVs and the earlier model still exist, write it down, and settle with the clients what happens to them. | Data and machine learning | 2027-01-29 |
| ME-14 | RK-07 | State in every client contract whether CVs may be used to improve the product, and on what conditions. | Compliance | 2027-03-31 |
| ME-15 | RK-08 | Ask for a ticket number or reason before client data opens, and review the log every month. | IT and security | 2027-03-31 |
| ME-16 | RK-08 | Limit who can open recruitment data to the people who need it. | IT and security | 2027-02-26 |
| ME-17 | RK-09 | Review all staff access to production twice a year, not only when someone leaves. | IT and security | 2027-03-31 |
| ME-18 | RK-09 | Write a breach plan and keep an incident register. | Compliance | 2027-02-26 |
| ME-19 | RK-10 | Ask every client to choose a period when it opens a vacancy, and delete CV and score when it ends. | Engineering and product | 2027-04-30 |
| ME-20 | RK-10 | Record how long the ranking service keeps its own copy. | Data and machine learning | 2027-01-29 |
| ME-21 | RK-11 | Write a procedure for requests from authorities: who decides, how the client is told, how a request is challenged. | Compliance | 2027-02-26 |
| ME-22 | RK-11 | Show staff in Ahmedabad only the fields they need, with names and contact details masked by default. | Engineering and product | 2027-06-30 |

The facts behind the risks:

| ID | Fact |
|---|---|
| P-008 | Each client has its own job page under its own logo. Applicants upload a CV and contact details there. The page links to the client's privacy notice if the client has added one, and does not name the company. |
| P-010 | CV ranking gives each application a score from 0 to 100 by comparing the CV text with the job description. The recruiter's list is sorted by this score by default and shows the matched keywords. |
| P-011 | A client can hide applications below a score it chooses. A recruiter can still open the hidden list. 9 of 17 EU recruitment clients and 5 of 11 Indian recruitment clients use this setting. In 2026, 64,000 of 76,000 applications were scored and 18,000 were hidden. The company does not know how often hidden applications are opened. |
| P-012 | The company designed the ranking, chose what it looks at and decides when to change it. Clients can switch ranking on or off per job. It is on by default. |
| P-013 | An earlier version of the ranking model was tuned between March and September 2025 on about 38,000 CVs, with the hiring outcome, from 17 clients in all three countries. |
| P-014 | Tuning on client CVs stopped in October 2025. The current version, in use since February 2026, was built separately from synthetic CVs written by the team. The earlier version ran until then. |
| P-015 | No client contract mentions tuning or any other use of CVs to improve the product. Clients and applicants were not told. |
| P-040 | For the tuning, the data team copied the CVs from both production regions to a workspace in the India region (SYS-08). The 4 people in the team had access. Whether the copy and the earlier model were deleted is not recorded. |
| P-041 | The job pages do not say that CVs are scored, and offer no way to ask for a person to look again. What a client tells its applicants is not known. |
| P-016 | The company has not tested whether scores differ by gender, age, nationality or gaps in employment. The model does not receive photos or dates of birth as fields, but CV text can contain both. |
| P-017 | The production databases and files of EU clients are in Germany and those of Indian clients in Mumbai, both with the same hosting provider (V-01). Backups stay in the same region and are kept for 35 days. |
| P-018 | 9 engineers and all 12 support staff can open production data of EU and Indian clients from Ahmedabad, through a VPN with a second factor. Support uses a 'view as client' function. Its use is logged but nobody reviews the log. |
| P-042 | Staff open client data to work on a client's ticket or on an error. The system does not ask for a ticket number or reason. |
| P-043 | The company has never received a request for client data from an Indian authority. It has no procedure for one. |
| P-019 | Databases, files and backups are encrypted at rest and traffic is encrypted. The keys are held in the hosting provider's key service and managed by the company. |
| P-021 | Staff access is reviewed when someone leaves. There is no regular review. An outside firm tested the web application in May 2026 and its high-rated findings were fixed. The company holds no security or privacy certificate. |
| P-023 | No assessment of Indian law and practice is attached to the transfer clauses or on file. |
| P-026 | The agreements let the company use sub-processors listed on a web page, with 30 days' notice of changes. The page was last updated in March 2025 and lists V-01 to V-03. |
| P-027 | When a client leaves, its production data is deleted within 90 days of the contract end. This is done by hand from a checklist that covers databases and files. |
| P-028 | Clients can set how long applications are kept. There is no default, so nothing is deleted unless the client sets a period. 8 of 17 EU recruitment clients and 1 of 11 Indian recruitment clients have. |
| P-030 | People's requests about their data arrive by email to support. Requests from clients' employees or applicants are forwarded to the client. Nobody counts them or tracks dates. |
| P-034 | There is no written breach plan and no incident register. Nobody has been named as contact point for CERT-In. |

<!-- risks:end -->

## 9. What is still missing

- The ratings (R-01) and the recommendation (R-02).
- If the rating after the measures is High or Very high, the method says what follows (section 3; L-45).
- Counsel to confirm: the role (Q-02), the reach of the GDPR (Q-01) and Art. 22.
- Facts to collect: how often hidden applications are opened, whether the 2025 copy still exists, what clients tell applicants, and how well the score works.
- A review when the model, the cut-off setting or the use of CVs changes.

## Changelog

None.
