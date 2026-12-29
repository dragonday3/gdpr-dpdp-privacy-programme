# Transfer assessment

> Fictional company. Portfolio exercise. Not legal advice.

Part 1 assesses access from India to data of EU clients (TR-01, TR-05). Part 2 lists the rules and facts for two vendors in the United States. All transfers are in the [records](records.md).

## Part 1: India

### The steps

They follow EDPB Recommendations 01/2020 (L-83) and were not chosen to fit the result:

1. Describe the transfer.
2. Name the transfer tool and check that it fits.
3. Assess Indian law and practice on access by authorities, against the four essential guarantees (L-86).
4. Look for extra measures that would work.
5. Name the formal steps.
6. Set the review.

The clauses make both sides answer for this assessment (L-87). The exporter is the client. The company, as importer, supplies the facts. No assessment was on file before this one (P-023).

### Step 1: the transfer

| | TR-01 | TR-05 |
|---|---|---|
| What | Engineers and support staff in Ahmedabad open data of EU clients that is stored in Germany | CVs of EU clients were copied to Mumbai for tuning in 2025 |
| Why it is a transfer | Remote viewing counts (L-16) | The data was copied to India |
| Data | Employee records, sickness data, applications, scores | CVs and hiring outcomes |
| Form | Readable on screen (P-018) | Not recorded whether names were removed (P-040) |
| State | Ongoing | Ended; whether the copy still exists is not recorded (P-040) |

### Step 2: the tool

India has no adequacy decision (L-18), so a safeguard under GDPR Art. 46 is needed. The derogations in Art. 49 are for specific situations and were not relied on: the access here is part of daily work.

| Situation | Tool |
|---|---|
| The GDPR does not bind the company directly (Q-01) | The 2021 clauses, controller to processor, can be used. Most EU clients have signed them. The three oldest have only the terms of service, so for them there is no tool (P-022). |
| The GDPR binds the company directly | The clauses are not meant for this case (L-15). No other tool is recorded. |
| TR-05, if the company acted as controller (Q-02) | The signed clauses are for a processor. No other tool is recorded. |

The rest of Part 1 assumes that the clauses can be used.

### Step 3: Indian law and practice

**What the official texts say**

| Law | What it allows | Could it reach this data? |
|---|---|---|
| IT Act s.69 (L-88) | Government orders to intercept, monitor or decrypt information in any computer resource. Whoever is in charge of the computer must help. | Yes by its wording: it covers any computer resource. |
| IT Act s.69B and 70B(6) (L-89) | Collecting traffic data, and CERT-In's power to call for information from any body corporate | Yes by its wording |
| BNSS s.94 (L-91) | Orders by a court or the officer in charge of a police station to produce documents and electronic communications | Yes, if needed for an investigation |
| Telecommunications Act s.20(2) and the 2024 rules (L-92) | Interception of messages carried by a telecommunication service | Open for the company itself (L-93) |
| DPDP Act s.17(2)(a) and 36 (L-94) | Exempts notified state bodies from the Act, and lets the government require information. From 13 May 2027. | Yes, for the power to require information |

**Against the four guarantees**

| Guarantee | What supports it | What speaks against it |
|---|---|---|
| Clear rules | The powers are in published laws with listed grounds (L-88, L-91). | Grounds such as public order, and the investigation of any offence, are broad. |
| Necessary and proportionate | The Supreme Court requires a law, a legitimate aim and proportionate means (L-95). Section 69 orders are said to be time-limited and a last resort (L-90, unverified). | Whether each power meets that test was not settled in the texts read. |
| Independent oversight | Interception orders under the telecommunication rules go to a review committee (L-92). BNSS s.94 can be used by a court. | The committee's members are all officials. Section 69 names no judge (L-88). A review committee for its orders is reported too, also made up of officials and criticised for its workload (L-90, unverified). A police officer can use BNSS s.94 without a court. |
| Effective remedies | Courts can issue writs to protect fundamental rights, and the right to life and liberty covers any person, not only citizens (L-96). | None of the provisions read makes the authority tell the person, so someone in the EU may never know (L-97, open). The IT Act bars claims against the government for acts in good faith (L-101). |

**Practice**

- The company has never had such a request and has no procedure for one (P-043). That counts, but never decides the matter by itself (L-85).
- A 2021 study written for the EDPB was critical on all these points (L-98). It gives its authors' views and is older than three of the laws above.
- No official figures on how often section 69 is used were found (L-102, unverified). This is a gap in this assessment.

### Step 4: extra measures

"Would it work?" asks only whether a measure could give the protection EU law requires against access by authorities. It is not a risk rating (R-01).

| Measure | Status | Would it work? |
|---|---|---|
| Encryption at rest and in transit | In place (P-019) | Not against an order to the company: it manages the keys, and staff see readable data. |
| Access for EU clients only from inside the EU | Not in place; the company has no staff there (P-002) | It would end TR-01 for that work. |
| Masked data by default, full view only for a ticket | Not in place (P-042) | It would reduce what can be reached. It does not remove it. |
| Procedure to check, challenge and report requests | Not in place (P-043), although the clauses require the actions (L-87) | It supports the clauses. It cannot bind an authority (L-84). |
| Contract terms on transparency | Partly, through the clauses | Same limit. |

If Indian powers go too far and apply in practice to this data, the EDPB knows no technical measure that works while staff read it in the clear (L-84).

### Step 5: formal steps

- Get clauses signed with the clients that have only the terms of service, if the clauses can be used at all (Q-01).
- Share this assessment with every EU client, since each is an exporter and must agree with it.
- Find out whether the tuning copy still exists (P-040).

### Step 6: review

Review once a year, and at once after a request from an authority, a change in the laws above, a decision on Q-01, or new Commission clauses for importers under the GDPR (L-15). The DPDP provisions start on 13 May 2027, so review before then.

### Conclusion

**On the recorded facts, equivalent protection is not shown.** Section 69 of the IT Act could reach this data by its wording. Nothing on file documents that it is not applied to companies like this one in practice, and the measures in place do not prevent access.

Whether the Indian powers go beyond what EU law accepts is open (L-99). **Counsel to confirm this conclusion.** The exporter then has three options (L-83):

| Option | What it needs |
|---|---|
| Stop access from India to data of EU clients | Support and engineering from inside the EU or a country with an adequacy decision |
| Add measures | Masking, access only for a ticket and a request procedure. Counsel must say whether that is enough, given L-84. |
| Go on without further measures | A detailed report showing that these laws are not applied to this kind of data and company in practice. The facts on file do not support one yet. |

## Part 2: V-02 and V-03

Both ratings are reserved (R-03, R-04). This part gives rules and facts, and no conclusion.

**The rules**

- A US company on the EU-US Data Privacy Framework list is covered by an adequacy decision (L-67). An appeal against it is pending (L-68, L-69).
- Without that, a safeguard such as the transfer clauses is needed, with an assessment of the country's law and practice (GDPR Art. 46; L-87).
- Under the clauses with its clients, the company may pass data to a vendor outside the EU only on the client's documented instructions, and only if the vendor is bound by the clauses or covered by another recognised safeguard (L-70).
- A sub-processor needs the client's authorisation and a written contract with the same duties in substance (L-71).

**The facts**, from the [vendor page](vendors.md):

| | V-02 | V-03 |
|---|---|---|
| Transfer | TR-02 | TR-03 |
| Based and processes in | United States | United States |
| Contract | Data processing agreement signed in 2023, with transfer clauses | Provider's standard data processing agreement, accepted online, with transfer clauses |
| On the framework list | Not recorded | Not recorded |
| Sub-processors | List sent on request, no notice of changes | Public list, 14 days' notice |
| On the company's own list of sub-processors | Yes (P-026) | Yes (P-026) |
| Assessment of US law on file | Not recorded | Not recorded |

## Changelog

None.
