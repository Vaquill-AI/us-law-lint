"""Build the browsable pages from the data files.

Run from the repo root after every data change:

    python3 tools/make_pages.py

Writes:
  states/README.md           index of all 50 states, DC and federal law
  states/<xx>.md             one page per state: every confirmed reference with its official link
  states/full/<xx>.md        the full-count list for California, New Jersey, Colorado and Indiana
  states/csv/<xx>.csv        the same rows as a spreadsheet
  federal/us-code.md, federal/regulations.md, federal/regulations-structural/title-<n>.md
and refreshes the state table between the state-table markers in README.md.
Standard library only.
"""

import csv
import html
import io
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

NAMES = {
    "AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DC": "District of Columbia", "DE": "Delaware",
    "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho",
    "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
    "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota",
    "MO": "Missouri", "MS": "Mississippi", "MT": "Montana", "NC": "North Carolina",
    "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey",
    "NM": "New Mexico", "NV": "Nevada", "NY": "New York", "OH": "Ohio", "OK": "Oklahoma",
    "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia",
    "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming",
}

HOW = {
    "official_page": "the target's page on the official site",
    "official_index": "the official chapter or title index, which does not list the target",
    "official_bulk_file": "the official download of the code",
    "official_session_law": "the enacted act that repealed the target (the official code site needs a CAPTCHA)",
    "official_page_archived": "an archived copy of the official page (the live site would not load)",
}

CENSUS_DEAD = {
    "IN": {"repealed", "absent", "chapter_repealed", "chapter_gone", "title_repealed"},
    "CO": {"repealed", "absent", "chapter_gone"},
    "CA": {"absent"},
    "NJ": {"repealed", "absent"},
}
CENSUS_LABEL = {
    "repealed": "Repealed", "absent": "Not in the official code", "chapter_repealed": "Whole chapter repealed",
    "chapter_gone": "Whole chapter gone", "title_repealed": "Whole title repealed",
}


def read(name):
    p = DATA / name
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []


def esc(s):
    s = html.unescape(html.unescape(str(s or "")))
    s = re.sub(r"\bConn\. Gen\. Stat\. (?=\d)", "Conn. Gen. Stat. § ", s)
    s = s.replace("K.S.A. § ", "K.S.A. ")
    return re.sub(r"\s+", " ", s.replace("|", "\\|")).strip()


def short(s, n=140):
    s = esc(s)
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0].rstrip(" ,;:(")
    return cut + "..."


CHROME = re.compile(r"\b(?:TITLE|CHAPTER|SUBTITLE|ARTICLE|PART)\s+[A-Z0-9][A-Z0-9 ,.\-&']{12,}")


def clean_quote(q):
    """Trim source-path prefixes, page headings and shouting from an official quote."""
    q = esc(str(q or "").replace("Â§", "§").replace("Â", " "))
    q = re.sub(r"^OLRC release \S+ XML \S+:\s*", "", q)
    q = re.sub(r"^/us/usc/\S+:\s*", "", q)
    q = re.sub(r"^(?:\d+ )?U\.S\.C\. [0-9A-Za-z\-.]+:\s*", "", q)
    m = CHROME.search(q)
    if m and m.start() > 15:
        q = q[: m.start()]
    elif m or re.match(r"(?:[A-Z0-9][A-Z0-9,.\-]*\s+){3,}", q):
        cap = re.search(r"\b(Repealed|Renumbered|Transferred|Omitted|Reserved)\b", q)
        if cap:
            q = q[cap.start():]
    q = re.sub(r"\s+(?:Montana Code Annotated \d{4}\s*)?TITLE \d+\.?$", "", q)
    q = re.sub(r"^(\S+) \1\b", r"\1", q)
    letters = [c for c in q if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.8:
        q = q.lower()
        q = re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), q)
        q = re.sub(r"\b(act|january|february|march|april|may|june|july|august|september|october|november|december)\b",
                   lambda m: m.group(1).capitalize(), q)
    clipped = not re.search(r"[.;:)\]]$", q.strip())
    q = q.strip(" .;,")
    if not q:
        return ""
    if q[0].islower() and " " in q:
        q = "..." + q.split(" ", 1)[1]
    q += "..." if clipped else "."
    first = re.match(r"(.{40,}?[.;])\s", q)
    if first and len(q) > 200:
        q = first.group(1)
    return q


def usc_url(cite, quote=None):
    rng = re.match(r"/us/usc/t(\d+)/s([0-9A-Za-z\-]+)\.\.\.", str(quote or ""))
    if rng:
        return f"https://uscode.house.gov/us/usc/t{rng.group(1)}/s{rng.group(2)}"
    m = re.search(r"(\d+)\s+U\.?S\.?C\.?\s*(?:§+\s*)?([0-9A-Za-z\-\.]+)", cite or "")
    if not m:
        return None
    t, s = m.group(1), m.group(2).rstrip(".")
    return f"https://uscode.house.gov/us/usc/t{t}/s{s}"


def cfr_url(cite):
    app = re.search(r"(\d+)\s+CFR\s+Appendix\b.*?\bPart\s+([0-9A-Za-z]+)", cite or "", re.I)
    if app:
        return f"https://www.ecfr.gov/current/title-{app.group(1)}/part-{app.group(2)}"
    m = re.search(r"(\d+)\s+CFR\s+(?:part\s+)?([0-9A-Za-z\-\.]+)", cite or "")
    if not m:
        return None
    t, s = m.group(1), m.group(2).rstrip(".")
    kind = "section" if "." in s else "part"
    return f"https://www.ecfr.gov/current/title-{t}/{kind}-{s}"


def link(text, url):
    if url:
        url = str(url).split()[0]
    return f"[{esc(text)}]({url})" if url else esc(text)


def dest_citation(r):
    """Turn 'section 5304 of this title' or 'section 20310 of Title 52, ...' into a US Code citation."""
    d = (r.get("destination") or "").strip()
    m = re.fullmatch(r"section (\S+) of Title (\d+)\b.*", d)
    if m:
        return f"{m.group(2)} U.S.C. {m.group(1)}"
    m = re.fullmatch(r"section (\S+) of this title", d)
    t = re.match(r"(\d+) U\.S\.C\.", r["target_citation"])
    if m and t:
        return f"{t.group(1)} U.S.C. {m.group(1)}"
    return d


def what_happened(r):
    lab = r["label"]
    if lab == "repealed":
        s = "**Repealed**"
    elif lab == "moved":
        d = dest_citation(r)
        s = f"**Moved** to {link(d, usc_url(d) or cfr_url(d))}"
    elif lab == "removed_reserved":
        s = "**Removed** (shown as [Reserved])"
    else:
        s = "**Not in the official code**"
    q = clean_quote(r.get("evidence_quote"))
    if q:
        s += f"<br>*{short(q, 220)}*"
    return s


def citing_cell(r):
    c = r["citing_citation"]
    if r["family"] in ("usc",):
        return link(c, usc_url(c))
    if r["family"] in ("cfr", "cfr_to_usc"):
        return link(c, cfr_url(c))
    if r["family"] == "state_to_usc":
        return link(c, r.get("official_url"))
    return esc(c)


# Targets with no official page of their own: the proof is the official file or the part page.
NO_PAGE = {"22 U.S.C. 1201", "40 CFR 1508.25"}


def target_cell(r):
    t = r["target_citation"]
    if r["label"] == "absent" or t in NO_PAGE:
        return esc(t)
    if "U.S.C" in t:
        return link(t, usc_url(t, r.get("evidence_quote")))
    if "CFR" in t:
        return link(t, cfr_url(t))
    return esc(t)


def proof_cell(r):
    if r["family"] == "state_to_usc":
        return link("US Code status", usc_url(r["target_citation"], r.get("evidence_quote")) or r.get("target_official_url"))
    url = r.get("official_url")
    if r["family"] == "usc":
        nb = re.search(r"neighbouring sections (\S+) and", r.get("evidence_quote") or "")
        if r["label"] == "absent" and nb:
            t = re.match(r"(\d+)", r["target_citation"]).group(1)
            return link("official chapter (no such section)", f"https://uscode.house.gov/us/usc/t{t}/s{nb.group(1)}")
        if r["target_citation"] not in NO_PAGE:
            url = usc_url(r["target_citation"], r.get("evidence_quote")) or url
    if r["label"] == "absent":
        return link("official source (no such section)", url)
    return link("official source", url)


def confirmed_table(rows):
    out = ["| # | Section that points | Points at | What happened | Proof |",
           "| ---: | --- | --- | --- | --- |"]
    for i, r in enumerate(rows, 1):
        out.append(f"| {i} | {citing_cell(r)} | {target_cell(r)} | {what_happened(r)} | {proof_cell(r)} |")
    return "\n".join(out)


def counts(rows):
    c = Counter(r["label"] for r in rows)
    return c["repealed"], c["moved"], c["absent"] + c["removed_reserved"]


def write_csv(path, rows, cols):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k) for k in cols})
    path.write_text(buf.getvalue())


CSV_COLS = ["jurisdiction", "family", "citing_citation", "target_citation", "label", "destination",
            "evidence_quote", "official_url", "verification", "recheck", "checked_on"]


def census(st):
    f = {"CA": "census_CA.jsonl", "NJ": "census_NJ.jsonl", "IN": "census_IN.jsonl", "CO": "census_CO.jsonl"}.get(st)
    if not f:
        return []
    seen, out = set(), []
    for r in read(f):
        k = (r["citing_citation"], r["target_citation"], r["label"])
        if r["label"] in CENSUS_DEAD[st] and k not in seen:
            seen.add(k)
            out.append(r)
    return out


def census_dead(st):
    """Dead references counted per occurrence, the same unit as the reference total."""
    f = {"CA": "census_CA.jsonl", "NJ": "census_NJ.jsonl", "IN": "census_IN.jsonl", "CO": "census_CO.jsonl"}[st]
    return sum(1 for r in read(f) if r["label"] in CENSUS_DEAD[st])


def census_totals(st):
    if st in ("CA", "NJ"):
        s = json.loads((DATA / "census_CA_NJ_summary.json").read_text())[st]
        return s["refs"], s["sample_precision"]
    if st in ("IN", "CO"):
        s = json.loads((DATA / "census_IN_CO_summary.json").read_text())[st]
        return s["refs"], s["sample_precision"]
    return None, None


def full_page(st, rows):
    refs, prec = census_totals(st)
    name = NAMES[st]
    lines = [f"# {name}: every dead reference in the official code", "",
             f"[Back to {name}](../{st.lower()}.md) · [All states](../README.md)", "",
             f"We checked **all {refs:,} references** from one section of {name}'s official code to another.",
             f"**{census_dead(st):,}** point at a section that is gone. A random sample of 30 was checked one by one: {prec} correct.",
             *([f"Some sections cite the same gone target more than once, so the table lists {len(rows):,} distinct pairs."]
               if len(rows) != census_dead(st) else []), "",
             "Each row gives the citing section, the target, what the official files show, and the words around the reference.", "",
             "| # | Section that points | Points at | Official files show | Words around the reference | Source |",
             "| ---: | --- | --- | --- | --- | --- |"]
    for i, r in enumerate(sorted(rows, key=lambda r: (r["citing_citation"], r["target_citation"])), 1):
        ctx = r.get("citing_snippet") or r.get("context") or ""
        lines.append(f"| {i} | {esc(r['citing_citation'])} | {esc(r['target_citation'])} | "
                     f"{CENSUS_LABEL.get(r['label'], esc(r['label']))} | {short(ctx, 160)} | {link('official file', r.get('official_url'))} |")
    return "\n".join(lines) + "\n"


def state_page(st, rows, full_rows):
    name = NAMES[st]
    rep, mov, gone = counts(rows)
    inside = [r for r in rows if r["family"] == "state_statute"]
    to_usc = [r for r in rows if r["family"] == "state_to_usc"]
    hows = Counter(r["verification"] for r in rows)
    L = [f"# {name}", "", "[All states](README.md) · [Project home](../README.md)", ""]
    L.append(f"**{len(rows)} confirmed references** in {name}'s law point at a section that is gone: "
             f"{rep} repealed, {mov} moved, {gone} not in the official code.")
    L.append("")
    if full_rows:
        refs, prec = census_totals(st)
        L += [f"> **Counted in full.** We also checked every reference in {name}'s official code: "
              f"**{census_dead(st):,} of {refs:,}** point at a section that is gone (sample accuracy {prec}). "
              f"[See every one](full/{st.lower()}.md).", ""]
    L.append("**How each row was checked:** " + "; ".join(f"{n} against {HOW[h]}" for h, n in hows.most_common()) + ".")
    L += ["", f"Download: [{st.lower()}.csv](csv/{st.lower()}.csv) (opens in any spreadsheet).", ""]
    if inside:
        L += [f"## References inside {name}'s code ({len(inside)})", "", confirmed_table(inside), ""]
    if to_usc:
        L += [f"## References from {name}'s code to the US Code ({len(to_usc)})", "",
              "The section link opens the state's official page; the proof link opens the US Code section, which shows it was repealed or moved.", "",
              confirmed_table(to_usc), ""]
    return "\n".join(L) + "\n"


def federal_pages(rows):
    fed = ROOT / "federal"
    fed.mkdir(exist_ok=True)
    usc = [r for r in rows if r["family"] == "usc"]
    by_title = defaultdict(list)
    for r in usc:
        by_title[int(re.match(r"(\d+)", r["citing_citation"]).group(1))].append(r)
    rep, mov, gone = counts(usc)
    L = ["# US Code", "", "[All jurisdictions](../states/README.md) · [Project home](../README.md)", "",
         f"**{len(usc)} references** from one US Code section to another point at a section that is gone: "
         f"{rep} repealed, {mov} moved, {gone} not in the official code.",
         "Every row was checked against the official US Code release (Public Law 119-154). "
         "Section links open the official US Code site.", "",
         "Titles: " + " · ".join(f"[{t}](#title-{t})" for t in sorted(by_title)), ""]
    for t in sorted(by_title):
        rs = sorted(by_title[t], key=lambda r: (r["citing_citation"], r["target_citation"]))
        L += [f"## Title {t}", "", confirmed_table(rs), ""]
    (fed / "us-code.md").write_text("\n".join(L) + "\n")

    cfr = [r for r in rows if r["family"] == "cfr"]
    c2u = [r for r in rows if r["family"] == "cfr_to_usc"]
    struct = read("cfr_structural.jsonl")
    L = ["# Federal regulations (CFR)", "", "[All jurisdictions](../states/README.md) · [Project home](../README.md)", "",
         f"**{len(cfr)} references** between regulations were opened one by one on the official eCFR site, "
         f"and **{len(c2u)}** regulations cite a US Code section that is gone.",
         f"A further **{len(struct):,}** were checked against the official eCFR structure only "
         "([listed by title](regulations-structural/README.md)); an earlier sample of 145 found 128 correct, so treat that count as an estimate.", "",
         f"## Regulation to regulation ({len(cfr)})", "", confirmed_table(cfr), "",
         f"## Regulation to US Code ({len(c2u)})", "", confirmed_table(c2u), ""]
    (fed / "regulations.md").write_text("\n".join(L) + "\n")

    sd = fed / "regulations-structural"
    sd.mkdir(exist_ok=True)
    bt = defaultdict(list)
    for r in struct:
        bt[int(re.match(r"(\d+)", r["citing_citation"]).group(1))].append(r)
    idx = ["# Federal regulations: checked against the official structure", "",
           "[Back](../regulations.md)", "",
           "Each target is missing from, or marked removed in, the official eCFR structure for its title. "
           "These were not opened one by one; an earlier sample of 145 found 128 correct.", "",
           "| Title | References |", "| ---: | ---: |"]
    for t in sorted(bt):
        idx.append(f"| [Title {t}](title-{t}.md) | {len(bt[t])} |")
        rs = sorted(bt[t], key=lambda r: (r["citing_citation"], r["target_citation"]))
        page = [f"# CFR Title {t}: references to sections that are gone", "", "[All titles](README.md)", "",
                confirmed_table(rs)]
        (sd / f"title-{t}.md").write_text("\n".join(page) + "\n")
    (sd / "README.md").write_text("\n".join(idx) + "\n")
    return len(usc), len(cfr) + len(c2u)


def main():
    rows = read("verified.jsonl")
    by_st = defaultdict(list)
    for r in rows:
        by_st[r["jurisdiction"]].append(r)

    sdir = ROOT / "states"
    (sdir / "csv").mkdir(parents=True, exist_ok=True)
    (sdir / "full").mkdir(exist_ok=True)
    table = []
    for st in sorted(NAMES, key=lambda s: NAMES[s]):
        rs = sorted(by_st.get(st, []), key=lambda r: (r["family"] != "state_statute", r["citing_citation"], r["target_citation"]))
        full_rows = census(st)
        (sdir / f"{st.lower()}.md").write_text(state_page(st, rs, full_rows))
        write_csv(sdir / "csv" / f"{st.lower()}.csv", rs, CSV_COLS)
        if full_rows:
            (sdir / "full" / f"{st.lower()}.md").write_text(full_page(st, full_rows))
        rep, mov, gone = counts(rs)
        full = f"[{census_dead(st):,} of {census_totals(st)[0]:,}](states/full/{st.lower()}.md)" if full_rows else ""
        table.append((st, len(rs), rep, mov, gone, full))

    n_usc, n_cfr = federal_pages(by_st.get("US", []))
    write_csv(ROOT / "federal" / "us-code.csv", [r for r in by_st["US"] if r["family"] == "usc"], CSV_COLS)
    write_csv(ROOT / "federal" / "regulations.csv", [r for r in by_st["US"] if r["family"] != "usc"], CSV_COLS)

    def md_table(prefix):
        out = ["| State | Dead references | Repealed | Moved | Not in the code | Whole code counted |",
               "| --- | ---: | ---: | ---: | ---: | --- |"]
        for st, n, rep, mov, gone, full in table:
            f = full.replace("](states/", f"]({prefix}") if full else ""
            out.append(f"| [{NAMES[st]}]({prefix}{st.lower()}.md) | {n} | {rep} | {mov} | {gone} | {f} |")
        return "\n".join(out)

    idx = ["# Every jurisdiction", "", "[Project home](../README.md)", "",
           "Click a name to see every reference, the section it points at, and the official page that proves the target is gone.", "",
           "## Federal law", "",
           f"- [US Code](../federal/us-code.md): {n_usc} confirmed references",
           f"- [Federal regulations](../federal/regulations.md): {n_cfr} opened one by one, plus about 3,600 checked against the official structure", "",
           "## States and Washington, DC", "", md_table(""), ""]
    (sdir / "README.md").write_text("\n".join(idx) + "\n")

    readme = ROOT / "README.md"
    text = readme.read_text()
    start, end = "<!-- state-table:start -->", "<!-- state-table:end -->"
    if start in text and end in text:
        head, rest = text.split(start, 1)
        _, tail = rest.split(end, 1)
        readme.write_text(f"{head}{start}\n\n{md_table('states/')}\n\n{end}{tail}")
    print("states", len(table), "rows", sum(t[1] for t in table))


if __name__ == "__main__":
    main()
