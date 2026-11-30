# Protocol Phase 0 — Project Guide

Mount `/Users/daveih/Documents/github/protocol_phase_0` first (project rule). Canonical protocol data (PDFs, ctgov.json, registry) lives in the sibling repo `../protocol_corpus`; the SoA patterns live in `../protocol_soa_patterns` — a working catalogue that changes as we learn, not a fixed reference. Mount those when a task touches them.

## What this project is

Take one under-represented family of trials — **early-phase experimental medicine**: clin-pharm PK/DDI, PET occupancy, challenge studies, and (since 2026-09-21) **SAD / MAD dose escalation** — find enough real examples from ClinicalTrials.gov (posted protocol PDFs only), and identify the specific issues their Schedules of Activities raise for USDM. Where it finds a SoA shape the patterns in `protocol_soa_patterns` miss, it raises it in the report; changing the patterns is not this project's job.

**The aim and what counts as done are in `docs/aims.md`; the scope boundary is in `docs/phase0_definition_and_terms.md`. Read both first.**

## Session protocol — run every session, on any machine

Project state is kept in these committed files **under `docs/`** so it travels with the repo:

- **`docs/aims.md`** — what the project is for and when it is finished. A few lines. **Rate of change: yearly. Nothing dated belongs in it.** Change it only when the destination changes.
- **`docs/next_steps.md`** — the current plan. The single source of truth for "what now". **Rewritten whole, never appended to** — stacking plans is what made it unreadable by 2026-07.
- **`docs/lessons_learned.md`** — decisions and knowledge we don't want to lose. Append when a decision is made or a fact is established; annotate a reversed decision in place rather than deleting it. Only remove an entry if it turns out wrong.
- **`docs/phase0_definition_and_terms.md`** — what these studies are, the terminology, and the seven SoA representation issues the project exists to answer. Background plus the issue inventory; changes when an issue is added, killed or promoted.
- **`docs/chosen_set.txt`** — the 38 chosen NCT ids, one per line, for
  `protocol_corpus/scripts/corpus.py --ids-from`. A convenience copy;
  `docs/project_protocols.md` is the source of truth and this file is regenerated from it.
- **`docs/project_protocols.md`** — the project corpus: the definitive list of protocols used for the analysis — chosen, candidates, rejected. Changes rarely. Add any new protocol here when it's brought into the project.

**At session start:** read this file plus the state files above before assuming anything.
**At session end:** update whichever of them changed.

`docs/status.md` (the dated action log) was **deleted 2026-09-21** — the log restated what the other files already carried, and drifted from them. History is in git.

`memory.md` is a one-line redirect here, kept so the generic "read the project's memory.md"
convention lands in the right place. It deliberately lists nothing — a second copy of the file
list is a second thing to keep in step, and it had already drifted once.

## Standing rules

- **No USDM claim without its reasoning.** Every statement about what USDM can or cannot carry is reasoned in the issue's analysis, or marked a guess in the text. The SoA patterns are context, not a standard to trace against — they change as we learn.
- **The report stands alone.** No bare pattern ids or references a reader needs another document open to follow.
- **Read the protocol, not the summary table.** The descriptor tables in `docs/project_protocols.md` are a reading aid, not evidence.
- **This project never writes to `protocol_corpus`.** Corpus defects become rows in `protocol_corpus/docs/issues.md`, not local fixes. What changed there since 2026-07 is recorded in `docs/lessons_learned.md`.
- **Analyse, suggest, ask.** No change without approval. Never run git write operations.

## Tooling

Executable code lives in `scripts/`, as in the sibling repos. Documentation of what a
script does lives in its module docstring — read the top of the file before running it.

- **`scripts/search.py`** — **the candidate finder.** Queries ClinicalTrials.gov API v2
  with a keyword scope plus `aggFilters=phase:N,funderType:...,docs:prot`, pages the whole
  result set via `nextPageToken`, recomputes "has a real protocol PDF" per study from
  `documentSection.largeDocumentModule.largeDocs` (the `docs:prot` filter alone is noisy),
  and writes a CSV. `python3 scripts/search.py [condition]`. Needs `requests`.
  **Change `DEFAULT_KEYWORDS` for a new hunt rather than writing a second script**, and
  quote multi-word phrases or the result set explodes. Its docstring carries the full
  rationale for each filter; `docs/lessons_learned.md` § *CTG search recipe* has the
  API gotchas.

**This repo finds protocols; it does not onboard them.** PDF, `ctgov.json`, registry entry
and ground truth are all `protocol_corpus/scripts/corpus.py`. Nothing here writes to the
corpus.

- **`report_theme/build.py`** — builds the report (see below).

## Report

Single deliverable: `docs/report/early_phase_soas.md` → themed self-contained
`early_phase_soas.html`.

**The markdown is GENERATED. Do not hand-edit it — it is overwritten on every build.**

```
python3 scripts/build_report.py
```

- **`docs/report_source.yaml`** — the report's prose, evidence and each issue's analysis.
  Edit here. The protocol set is *not* in it: that is read from `docs/project_protocols.md`, so
  the set exists once.
- **`scripts/build_report.py`** — assembles the markdown, then chains to `report_theme/build.py`
  for the HTML. `--check` validates and writes nothing; `--no-html` stops at the markdown.
- **`report_theme/build.py`** — markdown → themed HTML. Knows nothing about the project; it
  inlines `theme.css` into `template.html`.
- **`requirements.txt`** — `pyyaml`, `markdown`, `requests`. Install into the repo venv with
  `pip install -r requirements.txt`. If the HTML step fails, this is almost always why; the
  markdown will already have been written.

**What the build enforces.** It exists because the hand-typed report drifted: the
protocol count said 26 while the list said 27, the same footnote was quoted two ways in two
files, and issues were marked "traced" citing no rule id.

- An issue with no `analysis`, or an empty one, **fails the build**.
- Evidence marked `verified: false` prints an **Unverified** callout in the report itself. A
  provenance warning buried in an internal document warns nobody.
- Citing a protocol that is not in the chosen set fails the build.
- Every count — protocol total, grounded — is computed, never typed.
- **Figures** are PNG/JPEG crops in `docs/report/figures/`, attached to evidence entries (or
  `part3_figures`) in `report_source.yaml` as `{file, source, caption}`. The build embeds each as
  a data URI so the HTML stays self-contained — which also makes the generated markdown large.
  A missing figure file fails the build. Crops of posted protocols give the PDF page; screenshots
  of unposted studies say so in `source`.

There is no PDF. One existed as a Cmd-P print of the HTML and Dave deleted it on 2026-09-21. If
one is made again it will not update with the build — reprint it, or it goes stale silently.
