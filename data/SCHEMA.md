# Data files and columns

Every `.jsonl` file holds one record per line.
Each record is one reference from a section of law (the *citing* section) to another section (the *target*) that is gone.
All rows were checked on 2026-12-09.

## `verified.jsonl`: confirmed references

| Column | Meaning |
| --- | --- |
| `jurisdiction` | `US` for federal law, otherwise the two-letter state code (`DC` for Washington, DC). |
| `family` | Which kind of law points where. `usc`: US Code to US Code. `cfr`: federal regulation to federal regulation. `cfr_to_usc`: federal regulation to US Code. `state_statute`: state code to the same state's code. `state_to_usc`: state code to US Code. |
| `citing_id` | A stable identifier for the citing section. |
| `citing_citation` | The citing section, as a citation. |
| `target_citation` | The target, as the citing text names it. |
| `label` | What happened to the target. `repealed`: the official source says it was repealed. `moved`: it was transferred or renumbered, and `destination` says where. `absent`: the official source does not have it, while other sections of the same chapter load. `removed_reserved`: federal regulations only, the section is shown as [Reserved] after removal. |
| `destination` | Where a moved target went. Empty for other labels. |
| `evidence_quote` | Short official wording that shows the status, where the source has any. Often empty for `absent` rows, because there is nothing to quote. |
| `official_url` | The official page or file that shows the problem. |
| `verification` | How the official source was used. `official_page`: the target's official page. `official_index`: the official chapter or title index, which does not list the target. `official_bulk_file`: the official download (for the US Code, the Office of the Law Revision Counsel release at Public Law 119-154). `official_session_law`: the enacted act that repealed the target, used for Georgia, Tennessee, Arkansas and Mississippi, whose official code site needs a CAPTCHA. `official_page_archived`: an archived copy of the official page (Wayback Machine), used for Connecticut and Illinois, whose sites would not load. |
| `checked_on` | Date of the check. |
| `recheck` | `blind_confirmed`: a second reviewer, not told our answer, confirmed it on the official source. `single_pass`: checked once. |
| `citing_ref_kind` | US Code rows only. `href`: the official file links the reference. `text`: the reference is only in the words. |
| `target_official_url`, `target_verification` | `state_to_usc` rows only: where the US Code target's status was checked. `official_url` is then the state page. |
| `state_cite_context` | `state_to_usc` rows only: the words around the citation in the state law. |
| `citing_text_source` | `corpus` where the citing words were read from our own copy of the code, because the official code site needs a CAPTCHA. |

## `cfr_structural.jsonl`: federal regulations, checked against the official structure

The same columns as `verified.jsonl`, with `verification` always `official_index`.
Each target is missing from, or marked removed in, the official eCFR structure for its title.
These rows were not opened one by one. A sample of 145 found 128 correct, so treat the count as an estimate.

## `census_CA.jsonl` and `census_NJ.jsonl`: full counts of two state codes

Every dead reference found when every reference in the official code was checked.
Same columns as `verified.jsonl`, plus `citing_snippet`, the words around the reference.

- California: all `absent`, because the official files list only current sections. Source: the official California code download.
- New Jersey: `repealed` or `absent`. Source: the official New Jersey statutes download and its table of contents.

Totals and sample accuracy are in `census_CA_NJ_summary.json`.

## `census_IN.jsonl` and `census_CO.jsonl`: full counts of two state codes

| Column | Meaning |
| --- | --- |
| `jurisdiction`, `citing_id`, `citing_citation`, `target_citation`, `official_url` | As above. |
| `label` | `repealed`, `absent`, `chapter_repealed` or `chapter_gone` (the whole chapter is repealed or gone), `title_repealed`. Indiana also lists `expired`, `chapter_expired` and `bulk_list`, which are **not** counted as dead. Colorado's one `unknown_title` row is not counted either. |
| `evidence` | Official wording, where there is any. |
| `context` | The words around the reference. |

Counted as dead: Indiana 53 of 81 rows, Colorado 126 of 127 rows.
Totals and sample accuracy are in `census_IN_CO_summary.json`.

## `removed.jsonl`: looked dead at first, removed on the second check

| Column | Meaning |
| --- | --- |
| `jurisdiction`, `family`, `citing_citation`, `target_citation` | As in `verified.jsonl`. |
| `first_label` | What the first check said. |
| `why_removed` | Why the second reviewer did not confirm it. |
| `official_url` | The official page the second reviewer used, where recorded. |

## `summary.json`

Counts by family, label, verification type, re-check status and jurisdiction.
