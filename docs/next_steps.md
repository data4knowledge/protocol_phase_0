# Next Steps — Protocol Phase 0

The current plan. **Rewritten whole, never appended to.** If a line here is stale, replace it.
Where the project is going: `docs/aims.md`. What we decided and why: `docs/lessons_learned.md`.

*Rewritten 2026-09-28, report v0.2.0.*

## Where this stands

Seven issues, each with a proposed reading from Dave (2026-09-28). Against the completion tests
in `aims.md` (the build prints this table from `docs/report_source.yaml`):

| Issue | Grounded | Mapped to atlas | Traced | Reading |
|---|---|---|---|---|
| 1 — dosing profiles, intervals | yes | no | no | profile on a secondary timeline |
| 2 — extended-hour timing | yes | no | no | same as 1; crossover restart |
| 3 — "P" predose anchor | yes | no | no | specify P exactly as a timing |
| 4 — ordering, relative timing | yes | no | no | logic within a timeline |
| 5 — parallel pre-dose timeline | yes | no | no | parallel profile; synchronisation |
| 6 — dose-escalation cohorts | yes | no | no | needs thinking; to SoA Patterns |
| 7 — footnote windows, repeats, conditionals | **no** | no | no | window / mini profile / conditional timeline |

The provenance question is settled: the scoping document's urine and footnote screenshots are
unposted Lilly studies, and NCT04014361 / NCT02759107 were onboarded as posted equivalents.

## The one thing to do next

**Mark each issue against the atlas.** Dave has the readings; the report needs them named in
the atlas vocabulary. For each issue, in `docs/report_source.yaml`: `atlas.patterns`,
`atlas.footnotes`, and `trace.refs` (mechanisms A–K) with `trace.status: traced`. The build
rejects any name not in the vocabulary. The images per issue are in the session output
`soa_issue_images.html` (not in the repo).

## Then, in order

2. **Settle the open points inside the readings.**
   - Issue 1: how an interval with a tolerance on its *end* (NCT04014361, ±30 min of 36 h) sits
     in a profile of points; a second anchor inside one profile (NCT06085482, IV dose at 6 h).
   - Issue 3: which P value to record where the protocol states none.
   - Issue 5: a profile whose zero is a clock time on a baseline day (8 am Day -1), not a dose.
   - Issue 7: posted evidence for (b) the window and (d) the conditional repeat, or accept the
     screenshots — see Open decisions.

3. **Extend the worked example.** NCT06085482 `_I` shows issues 1–3. It does not yet show issue 4
   (the ordering note is still COND 8). Adding the sub-timepoints would make it one protocol
   showing both mechanisms.

4. **Take issue 6 to `protocol_soa_patterns`.** Write the cohort axis up there as a pattern.
   Start from NCT04014361 PDF p30 (interleaved cohorts, safety-review gate), then NCT04586920
   (6 timelines) and NCT04178733 (2). Read the SoA, not the summary.

5. **Make the closure pass.** `aims.md`: the issue list is closed only when a pass over the SoA
   of every protocol in the chosen list (38) turns up no timing or repetition pattern not
   already on it. Protocols with no SoA are recorded as "no SoA", not skipped.

6. **Next report version** after step 1: bump `meta.version`, then
   `python3 scripts/build_report.py`.

## Open decisions

- **Issue 7's evidence.** It rests on screenshots of an unposted protocol; `aims.md` says the
  corpus is the only source. Either find posted equivalents for (b) and (d), or change the aims
  boundary to admit named unposted sponsor protocols as evidence. Until then the build shows
  issue 7 as not grounded.
- **Pre-dose urine bins** (issue 1). The scoping document shows them; no posted protocol in the
  set does. SGLT2 and natriuresis studies are the likely place to look.
- **NCT04805983** (Yale, BMS-984923) — rejected in 2026-07 as "SAD-like", no longer a reason.
  Not in `protocol_corpus`. Onboard it, or leave it rejected on another ground.
- **The 17-protocol pharma Phase 1 set** (2026-06-29) — never folded in or ruled out, and its ids
  exist nowhere in this repo. Re-run the search and name them, or close the decision.

## Corpus register rows to raise (in `protocol_corpus/docs/issues.md`, not here)

1. `corpus.py` fetch stage does not download the protocol PDF or register the protocol; its
   docstring says it does. Seen onboarding NCT04014361 / NCT02759107.
2. SoA extraction drops comment-column timing: NCT04014361 PDF p14, "finishes within ±30 minutes
   of the 36-hour time point", absent from `ground_truth.yaml`.
3. NCT05469126 `unvalidated.pages.soa` = 11–19 overruns; the SoA ends on PDF p13. Its PDF has no
   text layer on those pages.
4. NCT06390098 — no `validated.pages.soa`; its drafted SoA is near-empty off pages 44–53.
