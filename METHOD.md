# Method

## Labels

- `repealed`: the target section's own status, or the citing section's References in Text note, says it was repealed. Omitted, reserved and expired sections are not called repealed.
- `moved`: the target was transferred or renumbered and the destination is known. A moved label without a destination is not used.
- `absent`: the target is not in the official release or the official index, and a control section from the same chapter did load. For state codes this means "the official source does not show it".
- `cannot-tell`: anything else. Never counted as dead.

## Extraction rules (what is NOT a citation)

- Footnote markers glued to a number.
- Ranges: only the endpoints are cited, the interior is not.
- Notes under a section ("set out as a note under section X").
- Former-law wording: "as it existed", "day before", "prior to".
- Historical Act descriptions and Statutes at Large cites.
- Citing text that itself speaks of repeal or amendment.
- Federal cites inside a state code, and other states' codes.
- Bare numbers such as phone numbers, percentages and paragraph markers.

## Verification

- A seeded random sample of the dead pairs is drawn, and every item is opened on the official site at one request per second.
- A control section from the same chapter must return live text, otherwise the route is not trusted.
- A section page that says "not found" is not proof of absence on its own. We also read the chapter or article index.
- A site we cannot reach is recorded as unverifiable.

## Known limits

- Counts are as of 2026-12-09; the US Code is checked against release point 119-154.
- Some states have gaps in our own copy. We do not call a section dead because we lack it.

## Lessons from the blind second pass (2026-12-09)

Reviewers who were not told our labels re-checked all 568 confirmed rows; 81 failed.
A second round re-checked 562 newer rows; 93 failed, mostly references to a law "as it existed" on a past date, citing text that does not contain the target, and digits or decimals dropped from a section number.
The failures were extraction errors, now listed as exclusions:

- A federal citation inside a state rule read as a state section (a Seed Act regulation read as Minnesota law).
- "Section N of this chapter" assigned to a different title.
- A letter suffix dropped from the target (5219-AAA read as 5219, 23I read as 23).
- A section number matching the prefix of its own number or a longer one (22.1-253.1 inside 22.1-253.13:6, 750.520 inside 750.520a).
- A target cited only as the end of a "sections X to Y" range.
- A target that appears only in a note already recording the move.
- A historical cite to an old compilation (1919 to 1943 statutes).
- Wrong title inherited across a sentence in the CFR ("16 CFR 164.528" for 45 CFR 164.528) and state rules read as CFR.

Rules adopted after the pass:

- Range endpoints are not rows.
- For states, a reserved target is not a row. For the CFR, a target eCFR shows as [Reserved] after removal is a row with label `removed_reserved`, kept apart from `repealed`.
- For states whose only official code site needs a CAPTCHA (GA, TN, AR, MS), the repeal is proven by the enacted act, downloaded and read; the citing text comes from our own copy of the code and is marked so.
- Evidence seen only in a search snippet is never enough.
