# GDPR and DPDP privacy programme

The privacy programme of one **fictional** HR software company in Ahmedabad that serves clients in the Netherlands, Ireland and India, under the GDPR and India's Digital Personal Data Protection Act 2023. The plan is to write the programme and then test it on a synthetic database.

The company does not exist. Nothing here is legal advice, and nothing here is a finding that anyone is compliant.

## Status

The company, the scoring method and the reserved decisions are fixed. The data map, the records of processing, the impact assessment screening, the legitimate interests tests and the transfer assessment are written. The CV ranking assessment lists its risks and possible measures, and waits for the ratings and the recommendation, which are reserved for a person. No risk, vendor or gap has been rated yet.

Numbers from the records, generated from the data files:

<!-- counts:start -->
| What | Number |
|---|---|
| Activities with a record | 13 |
| of these: controller / processor / role open | 7 / 4 / 2 |
| Data map entries | 20 |
| Data map entries that no activity covers | 0 |
| Activities where the facts show no GDPR basis for all or part of the processing, or in one branch | 6 |
| The same for a DPDP ground, which is needed from 13 May 2027 (L-27) | 6 |
| Activities with no retention period, or none recorded | 7 |
| Transfers out of the EU: no safeguard shown / open / facts only | 1 / 2 / 2 |
| Record needed under today's Art. 30(5): yes / depends / no / GDPR does not cover the activity | 10 / 1 / 0 / 2 |
| Record needed from 18 January 2027 under the new Art. 30(5): yes / depends / no / GDPR does not cover the activity | 6 / 1 / 4 / 2 |
| Impact assessment: needed / was needed before the activity started / not needed / no duty | 6 / 1 / 4 / 2 |

<!-- counts:end -->

| File | What it holds |
|---|---|
| [`data/profile.yml`](data/profile.yml) | The company: facts, systems, vendors, data flows, working roles and open questions |
| [`docs/data-map.md`](docs/data-map.md) | Which personal data sits where, generated from [`data/data_map.yml`](data/data_map.yml) |
| [`docs/records.md`](docs/records.md) | Records of processing, with legal basis, retention, transfers and what is missing, generated from [`data/records.yml`](data/records.yml) |
| [`docs/vendors.md`](docs/vendors.md) | Facts about each vendor, generated from the profile, without ratings |
| [`docs/screening.md`](docs/screening.md) | Which activities need an impact assessment and whose duty it is, generated from [`data/screening.yml`](data/screening.yml) |
| [`docs/dpia-cv-ranking.md`](docs/dpia-cv-ranking.md) | Impact assessment of CV ranking, without ratings. The risk list is generated from [`data/cv_ranking.yml`](data/cv_ranking.yml) |
| [`docs/legitimate-interests.md`](docs/legitimate-interests.md) | Four tests of legitimate interests |
| [`docs/transfers.md`](docs/transfers.md) | Access from India assessed in six steps, and the rules and facts for two US vendors |
| [`docs/method.md`](docs/method.md) | How risks, vendors and gaps will be rated, fixed before any rating |
| [`docs/runbook.md`](docs/runbook.md) | Six decisions kept blank until they are made by a person |
| [`data/sources.yml`](data/sources.yml) | The legal points relied on, each with its article or section, sources and a status (verified, unverified or open), plus similar public projects |

Check the files with `py -3.10 -m pip install -r requirements.txt` and `py -3.10 build/validate.py`. After changing a data file, run `py -3.10 build/generate.py` first: the check fails if a generated page is out of date.

The DPDP groundwork comes from [iso27001-dpdp-assessment](https://github.com/dragonday3/iso27001-dpdp-assessment), pinned to a commit in the source list.

## AI assistance

An AI assistant (Claude) did the work so far: it searched for the sources, read the cited passages, invented the company profile, and wrote the method, the data map, the records, the assessments, the scripts and this page. A brief given to it set the type of product, the size, the location, the Indian client, the lack of an EU office, the sick-leave data and the CV ranking feature with its history. "Verified" in the source list means the assistant read the text in an official source, on the check date in the file unless the note says otherwise. No person has independently checked those readings yet.

The decisions in the runbook are not for the assistant to make. This section will be updated as the work goes on.

## License

Code: MIT ([`LICENSE`](LICENSE)). Written content and data: CC BY 4.0 ([`LICENSE-CONTENT`](LICENSE-CONTENT)).
