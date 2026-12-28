# GDPR and DPDP privacy programme

The privacy programme of one **fictional** HR software company in Ahmedabad that serves clients in the Netherlands, Ireland and India, under the GDPR and India's Digital Personal Data Protection Act 2023. The plan is to write the programme and then test it on a synthetic database.

The company does not exist. Nothing here is legal advice, and nothing here is a finding that anyone is compliant.

## Status

The company, the scoring method and the reserved decisions are fixed. No assessment has been made yet.

| File | What it holds |
|---|---|
| [`data/profile.yml`](data/profile.yml) | The company: facts, systems, vendors, data flows, working roles and open questions |
| [`docs/method.md`](docs/method.md) | How risks, vendors and gaps will be rated, fixed before any rating |
| [`docs/runbook.md`](docs/runbook.md) | Six decisions kept blank until they are made by a person |
| [`data/sources.yml`](data/sources.yml) | The legal points relied on, each with its article or section, sources and a status (verified, unverified or open), plus similar public projects |

Check the files with `py -3.10 -m pip install -r requirements.txt` and `py -3.10 build/validate.py`.

The DPDP groundwork comes from [iso27001-dpdp-assessment](https://github.com/dragonday3/iso27001-dpdp-assessment), pinned to a commit in the source list.

## AI assistance

An AI assistant (Claude) did the work so far: it searched for the sources, read the cited passages, invented the company profile, and wrote the method, the check script and this page. A brief given to it set the type of product, the size, the location, the Indian client, the lack of an EU office, the sick-leave data and the CV ranking feature with its history. "Verified" in the source list means the assistant read the text in an official source, on the check date in the file unless the note says otherwise. No person has independently checked those readings yet.

The decisions in the runbook are not for the assistant to make. This section will be updated as the work goes on.

## License

Code: MIT ([`LICENSE`](LICENSE)). Written content and data: CC BY 4.0 ([`LICENSE-CONTENT`](LICENSE-CONTENT)).
