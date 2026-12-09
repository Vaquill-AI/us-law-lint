# Laws that point at laws that are gone

*A dataset of dead cross-references in US law: federal statutes, federal regulations and all 50 state codes plus Washington, DC.*

US laws refer to each other all the time.
One section says *"see section 2399a"*, and a regulation says *"as required by 38 CFR 1.499"*.

Laws also get repealed, renumbered and removed.
When that happens, **the sections that pointed at them are usually left as they were.**
Nothing marks them.
You only find out when you go and look.

We went and looked, at scale.

## At a glance

| Where | References checked | Dead references found | How exact |
| --- | ---: | ---: | --- |
| **[US Code](federal/us-code.md)** (federal statutes) | about 81,000 | **655** | Full count, checked against the official US Code file |
| **[Federal regulations](federal/regulations.md)** (CFR) | about 319,000 | **about 4,200** | *Estimate.* A hand check of 145 found 128 correct |
| **[California](states/full/ca.md)** | 103,397 | **1,269** | Full count of the official code |
| **[New Jersey](states/full/nj.md)** | 25,406 | **579** | Full count of the official code |
| **[Colorado](states/full/co.md)** | 38,793 | **126** | Full count of the official code |
| **[Indiana](states/full/in.md)** | 23,365 | **53** | Full count of the official code |
| **[All 50 states and DC](states/README.md)** | | **858 examples** | At least one confirmed example in every state |

Every row in the data has a link to the official page that shows the problem, **so you do not have to take our word for it.**

**Browse the findings:** [every state](states/README.md) · [US Code](federal/us-code.md) · [federal regulations](federal/regulations.md). Each page lists every reference, what happened to the target, and the official link.

## How common is it?

Where we counted every reference in a code, between about **1 in 440** and **1 in 44** references point at something that is gone.

<p align="center">
  <img src="figures/dead_rate.svg" alt="Bar chart of dead references per 10,000 references: New Jersey 228, California 123, US Code 81, Colorado 32, Indiana 23." width="760">
</p>

<details>
<summary><b>Same numbers as a table</b></summary>

| Code | Dead | Checked | Per 10,000 |
| --- | ---: | ---: | ---: |
| New Jersey | 579 | 25,406 | 228 |
| California | 1,269 | 103,397 | 123 |
| US Code | 655 | 80,914 | 81 |
| Colorado | 126 | 38,793 | 32 |
| Indiana | 53 | 23,365 | 23 |

The codes are not counted in exactly the same way, so read the gaps between them as rough.
For example, California's count covers only targets that are missing from the code, because the official California files do not keep repealed sections.

</details>

### What happened to the targets in the US Code

| What happened | References | Share |
| --- | ---: | ---: |
| **Repealed** | 610 | 93% |
| **Moved** to a new number | 33 | 5% |
| **Not there** at all | 12 | 2% |
| **Total** | **655** | |

## Every state, with its findings

<p align="center">
  <img src="figures/state_map.svg" alt="Tile map of the 50 states and DC, each showing its number of confirmed examples. Every state has at least one." width="720">
</p>

> [!IMPORTANT]
> **A darker tile means we checked that state more, not that its law is worse.**
> Only the four states marked with a star were counted in full. Their tiles show the examples we opened one by one; their full counts (New Jersey 579, for example) are in the chart above.
> Arkansas shows 2 and Georgia 3 because those official sites were the hardest to check.

**Click a state** to see every confirmed reference with the official page that proves it, and the references we checked and removed, with the reason.

<!-- state-table:start -->

| State | Confirmed | Repealed | Moved | Not there | Removed on second check | Counted in full |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Alabama](states/al.md) | 14 | 14 | 0 | 0 | 2 |  |
| [Alaska](states/ak.md) | 7 | 3 | 1 | 3 | 2 |  |
| [Arizona](states/az.md) | 22 | 0 | 0 | 22 | 1 |  |
| [Arkansas](states/ar.md) | 2 | 2 | 0 | 0 | 0 |  |
| [California](states/ca.md) | 25 | 0 | 0 | 25 | 0 | [1,269 of 103,397](states/full/ca.md) |
| [Colorado](states/co.md) | 17 | 14 | 0 | 3 | 4 | [126 of 38,793](states/full/co.md) |
| [Connecticut](states/ct.md) | 44 | 44 | 0 | 0 | 6 |  |
| [Delaware](states/de.md) | 20 | 18 | 1 | 1 | 3 |  |
| [District of Columbia](states/dc.md) | 11 | 6 | 1 | 4 | 0 |  |
| [Florida](states/fl.md) | 12 | 0 | 0 | 12 | 0 |  |
| [Georgia](states/ga.md) | 3 | 3 | 0 | 0 | 1 |  |
| [Hawaii](states/hi.md) | 14 | 14 | 0 | 0 | 4 |  |
| [Idaho](states/id.md) | 21 | 0 | 1 | 20 | 2 |  |
| [Illinois](states/il.md) | 32 | 28 | 4 | 0 | 2 |  |
| [Indiana](states/in.md) | 11 | 11 | 0 | 0 | 1 | [53 of 23,365](states/full/in.md) |
| [Iowa](states/ia.md) | 15 | 15 | 0 | 0 | 5 |  |
| [Kansas](states/ks.md) | 27 | 27 | 0 | 0 | 1 |  |
| [Kentucky](states/ky.md) | 22 | 20 | 2 | 0 | 4 |  |
| [Louisiana](states/la.md) | 18 | 16 | 2 | 0 | 1 |  |
| [Maine](states/me.md) | 13 | 11 | 0 | 2 | 7 |  |
| [Maryland](states/md.md) | 7 | 1 | 0 | 6 | 0 |  |
| [Massachusetts](states/ma.md) | 9 | 9 | 0 | 0 | 6 |  |
| [Michigan](states/mi.md) | 19 | 18 | 1 | 0 | 4 |  |
| [Minnesota](states/mn.md) | 9 | 9 | 0 | 0 | 8 |  |
| [Mississippi](states/ms.md) | 12 | 12 | 0 | 0 | 0 |  |
| [Missouri](states/mo.md) | 16 | 4 | 12 | 0 | 7 |  |
| [Montana](states/mt.md) | 8 | 6 | 1 | 1 | 7 |  |
| [Nebraska](states/ne.md) | 15 | 13 | 1 | 1 | 11 |  |
| [Nevada](states/nv.md) | 4 | 1 | 1 | 2 | 12 |  |
| [New Hampshire](states/nh.md) | 20 | 20 | 0 | 0 | 3 |  |
| [New Jersey](states/nj.md) | 3 | 3 | 0 | 0 | 6 | [579 of 25,406](states/full/nj.md) |
| [New Mexico](states/nm.md) | 18 | 16 | 2 | 0 | 0 |  |
| [New York](states/ny.md) | 38 | 0 | 0 | 38 | 0 |  |
| [North Carolina](states/nc.md) | 27 | 20 | 7 | 0 | 0 |  |
| [North Dakota](states/nd.md) | 16 | 15 | 0 | 1 | 3 |  |
| [Ohio](states/oh.md) | 22 | 1 | 1 | 20 | 0 |  |
| [Oklahoma](states/ok.md) | 22 | 17 | 4 | 1 | 1 |  |
| [Oregon](states/or.md) | 20 | 14 | 2 | 4 | 5 |  |
| [Pennsylvania](states/pa.md) | 10 | 10 | 0 | 0 | 9 |  |
| [Rhode Island](states/ri.md) | 18 | 17 | 1 | 0 | 2 |  |
| [South Carolina](states/sc.md) | 15 | 15 | 0 | 0 | 1 |  |
| [South Dakota](states/sd.md) | 21 | 21 | 0 | 0 | 1 |  |
| [Tennessee](states/tn.md) | 6 | 6 | 0 | 0 | 0 |  |
| [Texas](states/tx.md) | 21 | 0 | 0 | 21 | 3 |  |
| [Utah](states/ut.md) | 19 | 0 | 0 | 19 | 1 |  |
| [Vermont](states/vt.md) | 17 | 16 | 0 | 1 | 2 |  |
| [Virginia](states/va.md) | 18 | 17 | 1 | 0 | 7 |  |
| [Washington](states/wa.md) | 19 | 16 | 3 | 0 | 0 |  |
| [West Virginia](states/wv.md) | 22 | 21 | 1 | 0 | 2 |  |
| [Wisconsin](states/wi.md) | 17 | 3 | 1 | 13 | 3 |  |
| [Wyoming](states/wy.md) | 20 | 16 | 2 | 2 | 2 |  |

<!-- state-table:end -->

*Confirmed* includes references from a state law to a US Code section that was repealed or moved. *Removed on second check* are references that looked dead at first and are not counted.

## One pattern shows up everywhere

> **The Voting Rights Act moved, and many state laws never followed it.**
>
> In 2014 the voting rights sections of the US Code, such as **42 U.S.C. 1973** and **1973gg**, were moved to a new part of the Code (Title 52).
> State election laws across the country still cite the old numbers.

## Two examples

```mermaid
flowchart LR
    A["A US Code section<br/>on foreign aid"] -- "refers to" --> B["22 U.S.C. 2399a"]
    B -. "official US Code" .-> C["Repealed in 1968"]
    D["25 sections of the<br/>federal regulations"] -- "refer to" --> E["38 CFR 1.499"]
    E -. "official eCFR" .-> F["Nothing there"]
```

- A section of the US Code on foreign aid refers to **22 U.S.C. 2399a**. The official US Code says that section was *repealed in 1968*. The reference is still there.
- **25** other sections of the federal regulations refer to **38 CFR 1.499**. Open that section on the official eCFR site and there is *nothing to read*.

## Does this mean the law is wrong?

> [!NOTE]
> **No, and we want to be careful about that.**
> A reference to a repealed section is not automatically a mistake.
> Sometimes it sits in a history note, or in a rule that deliberately refers to an old version of the law.
> Often it is harmless.

It can matter when someone, or an AI system, follows the reference and trusts what they find.
That is why we are publishing this.
We are saying *"this target is gone, and here is the official page that shows it"*, not *"this law is broken"*.

## How sure are we

We checked in three ways.

**1. Against the official files.**
Every US Code row was compared with the official US Code download (release point 119-154).
Every CFR row was compared with the official eCFR structure.

**2. Random samples, checked one by one.**

| Sample | Right | Checked | |
| --- | ---: | ---: | --- |
| US Code | 98 | 100 | 98% |
| Florida | 12 | 12 | 100% |
| New York | 38 | 40 | 95% |
| New Jersey | 29 | 30 | 97% |
| Colorado | 29 | 30 | 97% |
| California | 27 | 30 | 90% |
| Indiana | 27 | 30 | 90% |
| Federal regulations | 128 | 145 | 88% |

**3. A second, blind pass.**
We gave 1,130 confirmed examples to new reviewers without telling them what we had found.
**952 held up.**
The other 178 were removed, mostly because our reading of the citing text was wrong: a federal citation read as a state one, a letter dropped from a section number, a range of sections read as one, or a reference to a law *"as it existed"* on some past date.
The rest have had one check so far: 612 US Code rows matched against the official US Code file, and the 59 newest state rows.

Where an official website would not let us in, we say so and do not count that item.
Where we could not tell, we left the reference out and did not guess.
For example, about 2,600 US Code references were left uncounted because we could not be confident either way.

## What we did not find, and what we did not check

- **Most states were not counted in full.** For 47 states and DC the numbers are examples we confirmed, not totals. A state with few examples is not a state with clean law.
- **Some things looked wrong and are not.** 178 references that first looked dead were removed on the second check. Each one is listed, with the reason, on its state page and in [`data/removed.jsonl`](data/removed.jsonl).
- **We only ask whether a cited section still exists.** We did not look for rules that conflict, wording slips, offices that no longer exist, or laws held unconstitutional.
- **Not covered:** state regulations, court rules, city and county law, and the citing text of federal statutes outside the US Code.
- **Left uncounted:** about 2,600 US Code references we could not classify with confidence, and federal regulation references not opened one by one (the estimate above).

## Why not a theorem prover?

Checking whether a cited section still exists does not need a proof system.
It needs the official list of sections and someone who opens the page.
A proof can only confirm what the source was read to say; the hard part is reading the source correctly, and that is where our blind second pass found most of its errors.
So every row here carries **the official link that shows the problem**, which anyone can check in a browser.

## What is in this project

| File | What it holds |
| --- | --- |
| [`data/verified.jsonl`](data/verified.jsonl) | **The confirmed references.** Each row names the section that points, the section it points at, what happened to it (repealed, moved or not there), and the link to the official page. |
| [`states/`](states/README.md) and [`federal/`](federal/us-code.md) | **The same data as pages you can read**, one per state plus federal law, each row linked to its official source, with a spreadsheet (CSV) per state. |
| [`data/removed.jsonl`](data/removed.jsonl) | References that looked dead at first and were removed on the second check, with the reason. |
| [`data/cfr_structural.jsonl`](data/cfr_structural.jsonl) | CFR references confirmed against the official eCFR structure but not opened one by one. |
| [`data/census_CA.jsonl`](data/census_CA.jsonl), [`census_NJ`](data/census_NJ.jsonl), [`census_CO`](data/census_CO.jsonl), [`census_IN`](data/census_IN.jsonl) | Every dead reference in those four state codes, from the full count. |
| [`data/SCHEMA.md`](data/SCHEMA.md) | What each column means. |
| [`METHOD.md`](METHOD.md) | How we decided what counts. |
| [`figures/make_figures.py`](figures/make_figures.py), [`tools/make_pages.py`](tools/make_pages.py) | Rebuild the charts and the pages from the data files. |

The files are plain text, one record per line.
You can open them in a spreadsheet program or any programming language.

## Limits

- **A snapshot** taken in early December 2026. Laws change.
- **Some state websites block automated access.** For Connecticut and Illinois we used archived copies of the official pages. For Georgia, Tennessee, Arkansas and Mississippi, whose official code is only on a site that needs a CAPTCHA, we used the official act that repealed the target.
- **Some states have only a few examples** (Arkansas 2, Georgia 3). That reflects how far we got checking them, not how clean their law is.
- **We check whether a target exists** in the official source. We do not give legal advice.
- **If you find a row that is wrong**, tell us and we will fix it and say so here.

## Who we are

**Vaquill is a legal data lab for AI.**
We turn US law into clean data, statutes and regulations first, and case law after that.
This project came out of keeping that data accurate.
