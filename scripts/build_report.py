#!/usr/bin/env python3
"""Generate docs/report/early_phase_soas.md from its structured source.

WHY THIS EXISTS
    The report used to be typed by hand. Every figure in it was a hand-maintained
    number, and they drifted — the protocol count said 26 while the protocol list
    said 27, the same footnote was quoted two different ways in two files, and an
    issue marked "traced" cited no rule id. None of that is a writing problem; it
    is what happens when prose and data live in the same hand-edited file.

    So the prose and the verdicts live in `docs/report_source.yaml`, the protocol
    set is read from `docs/project_protocols.md`, and this script assembles the
    markdown. **Do not hand-edit `docs/report/early_phase_soas.md` — it is
    overwritten.** Edit the YAML.

WHAT IT ENFORCES
    This script cannot judge prose, but it can refuse to let the report claim more
    than the source supports.

    THREE conditions fail the build (exit non-zero, nothing written):

    1. An issue with no `analysis`, or an empty one.
    2. An evidence `protocol` that is not in the chosen set.
    3. A malformed protocol table in `docs/project_protocols.md`.

    One thing is reported rather than enforced, because it is a finding about the
    work and not an error in it: evidence carrying `verified: false` prints an
    "Unverified" callout beneath the quotation, in the report itself. A provenance
    warning that lives only in an internal document warns nobody.

    Counts - the protocol total and the grounded tally - are computed here, never
    typed.

HOW TO RUN
    python3 scripts/build_report.py              # markdown + themed HTML
    python3 scripts/build_report.py --no-html    # markdown only
    python3 scripts/build_report.py --check      # validate, write nothing

    Dependencies are in requirements.txt: pyyaml here, markdown for the HTML step.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "docs" / "report_source.yaml"
PROTOCOLS = ROOT / "docs" / "project_protocols.md"
OUT_MD = ROOT / "docs" / "report" / "early_phase_soas.md"



class BuildError(Exception):
    pass


# --------------------------------------------------------------------------- data


def read_protocol_set(path: Path) -> list[dict]:
    """Parse the Chosen table out of project_protocols.md.

    That table is the source of truth for the set; parsing it rather than
    duplicating it in the YAML is the whole point — two copies of a list are two
    lists, and they diverge.
    """
    text = path.read_text(encoding="utf-8")
    try:
        section = text[text.index("## Chosen"): text.index("## Rejected")]
    except ValueError as exc:
        raise BuildError(f"{path.name}: expected '## Chosen' and '## Rejected' headings") from exc

    rows = []
    for line in section.splitlines():
        if not re.match(r"\| NCT\d{8} \|", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6:
            raise BuildError(f"{path.name}: row has {len(cells)} columns, expected 6:\n  {line}")
        rows.append(dict(zip(("nct", "sponsor", "indication", "what", "soa", "anchor"), cells)))

    if not rows:
        raise BuildError(f"{path.name}: no protocol rows found under '## Chosen'")
    seen = {r["nct"] for r in rows}
    if len(seen) != len(rows):
        raise BuildError(f"{path.name}: duplicate NCT ids in the chosen table")
    return rows


FIGURES = ROOT / "docs" / "report" / "figures"


def figure_html(fig: dict) -> str:
    """One figure, embedded as a data URI so the HTML stays self-contained.

    `fig` is {file, caption, source}. `file` is relative to docs/report/figures/;
    a missing file fails the build rather than printing a broken image.
    """
    import base64
    import html as _html
    import mimetypes

    path = FIGURES / fig["file"]
    if not path.exists():
        raise BuildError(f"figure {fig['file']!r} not found in {FIGURES.relative_to(ROOT)}/")
    mime = mimetypes.guess_type(path.name)[0] or "image/png"
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    cap = _html.escape(fig.get("caption", "").strip())
    src = _html.escape(fig.get("source", "").strip())
    capline = f"<strong>{src}</strong> — {cap}" if src else cap
    return (
        f'<figure><img src="data:{mime};base64,{data}" alt="{_html.escape(fig["file"])}">'
        f'<figcaption style="font-size:0.85em;text-align:left;margin-top:6px">{capline}</figcaption></figure>'
    )


# ---------------------------------------------------------------------- validation


def validate(src: dict, rows: list[dict]) -> list[dict]:
    """Hard failures raise. Otherwise return one status row per issue.

    The row is the grounded test, so the build prints the state of
    the work rather than a list of complaints.
    """
    rowstats: list[dict] = []
    ids = {r["nct"] for r in rows}

    for issue in src["issues"]:
        num = issue["number"]
        if not str(issue.get("analysis") or "").strip():
            raise BuildError(f"issue {num}: no analysis. Every issue needs one.")

        evidence = issue.get("evidence") or []
        for ev in evidence:
            nct = ev.get("protocol")
            if nct and nct not in ids:
                raise BuildError(
                    f"issue {num} cites {nct}, which is not in the chosen set.\n"
                    f"  Add it to docs/project_protocols.md or stop citing it."
                )

        rowstats.append({
            "number": num,
            "title": issue["title"],
            # aims test 1 is "evidenced in a named protocol's actual SoA". An issue
            # with no evidence at all is not grounded, so require evidence to exist
            # AND none of it to be flagged unverified.
            "grounded": bool(evidence) and not any(ev.get("verified") is False for ev in evidence),
        })
    return rowstats


def print_status(rowstats: list[dict], n_protocols: int) -> None:
    """One table, not a list of complaints.

    grounded = evidence read from the protocol, not transcribed.
    """
    print(f"\n{n_protocols} protocols, {len(rowstats)} issues.\n")
    print("        grounded   issue")
    for r in rowstats:
        print(f"  {r['number']}   {'  yes  ' if r['grounded'] else '  NO   '}    {r['title'][:52]}")
    done = sum(1 for r in rowstats if r["grounded"])
    print(f"\n  {done} of {len(rowstats)} issues grounded.")
    if done < len(rowstats):
        print("  grounded NO = no evidence, or evidence flagged verified: false")
    print()


# ----------------------------------------------------------------------- rendering


def render(src: dict, rows: list[dict]) -> str:
    meta = src["meta"]
    out: list[str] = []
    w = out.append

    w("---")
    w(f"title: {meta['title_long']}")
    w(f"kicker: {meta['kicker']}")
    w(f"footer: {meta['footer']}")
    w("---")
    w("")
    w('<div class="report-title">')
    w(f"  <h1>{meta['title']}</h1>")
    w(f'  <p class="subtitle">{meta["subtitle"]}</p>')
    w(f'  <p class="docmeta">Version: {meta["version"]} · {meta["date"]}</p>')
    w("</div>")
    w("")
    w("<!-- GENERATED by scripts/build_report.py from docs/report_source.yaml. Do not hand-edit. -->")
    w("")

    w("## Summary")
    w("")
    w(src["summary"].strip())
    w("")

    w("## Part 1 · What these studies are")
    w("")
    w(src["part1"].strip())
    w("")

    w("## Part 2 · The protocol set")
    w("")
    w(f"The set is **{len(rows)} protocols** from ClinicalTrials.gov — real posted protocol documents")
    w("only. In shape it splits into:")
    w("")
    for cat in src["part2"]["categories"]:
        w(f"- **{cat['name']}** — {cat['note']}")
    w("")
    if src["part2"].get("note"):
        w(src["part2"]["note"].strip())
        w("")
    # The set itself, printed from docs/project_protocols.md so a reader without the
    # repo can see it. Read from the one source, never copied into report_source.yaml.
    w("| NCT | Sponsor | Indication | What it is | SoA form | Timing anchor |")
    w("|---|---|---|---|---|---|")
    for r in rows:
        link = f"[{r['nct']}](https://clinicaltrials.gov/study/{r['nct']})"
        w(f"| {link} | {r['sponsor']} | {r['indication']} | {r['what']} | {r['soa']} | {r['anchor']} |")
    w("")

    w("## Part 3 · SoA representation issues and USDM impact")
    w("")
    w(src["part3_intro"].strip())
    w("")
    for fig in src.get("part3_figures") or []:
        w(figure_html(fig))
        w("")

    for issue in src["issues"]:
        w(f"### Issue {issue['number']} — {issue['title']}")
        w("")
        for ev in issue.get("evidence") or []:
            if ev.get("lead"):
                w(f"**What the SoA shows.** {ev['lead'].strip()}")
                w("")
            if ev.get("quote"):
                for line in ev["quote"].strip().splitlines():
                    w(f"> {line}")
                w("")
            for fig in ev.get("figures") or []:
                w(figure_html(fig))
                w("")
            if ev.get("verified") is False:
                w(f"> **Unverified.** {ev.get('caveat', 'Not checked against the protocol.').strip()}")
                w("")
        w(f"**What it demands.** {issue['demands'].strip()}")
        w("")
        w(f"**Analysis:** {issue['analysis'].strip()}")
        w("")

    w("### Where this leaves USDM")
    w("")
    w(src["conclusion"].strip())
    w("")

    w("## References")
    w("")
    for ref in src["references"]:
        w(f"- {ref}")
    w("")

    return "\n".join(out)


# ---------------------------------------------------------------------------- main


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--no-html", action="store_true", help="write the markdown only")
    ap.add_argument("--check", action="store_true", help="validate and report, write nothing")
    args = ap.parse_args(argv)

    try:
        src = yaml.safe_load(SOURCE.read_text(encoding="utf-8"))
        rows = read_protocol_set(PROTOCOLS)
        rowstats = validate(src, rows)
    except BuildError as exc:
        print(f"BUILD FAILED\n{exc}", file=sys.stderr)
        return 1

    print_status(rowstats, len(rows))

    if args.check:
        print("check only — nothing written")
        return 0

    OUT_MD.write_text(render(src, rows) + "\n", encoding="utf-8")
    print(f"wrote {OUT_MD.relative_to(ROOT)}")

    if not args.no_html:
        # The markdown is already on disk and is the deliverable this script owns.
        # A failure in the HTML step is a separate, recoverable problem — usually a
        # missing `markdown` package — so report it and exit non-zero without a
        # traceback, which says nothing the message above it did not.
        result = subprocess.run(
            [sys.executable, str(ROOT / "report_theme" / "build.py"), str(OUT_MD)],
            cwd=ROOT,
        )
        if result.returncode != 0:
            print(
                f"\nHTML step failed (exit {result.returncode}). The markdown was written.\n"
                f"  If the message above names a missing package, install it into this venv:\n"
                f"    pip install -r requirements.txt\n"
                f"  Then re-run, or build the HTML alone:\n"
                f"    python3 report_theme/build.py {OUT_MD.relative_to(ROOT)}",
                file=sys.stderr,
            )
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
