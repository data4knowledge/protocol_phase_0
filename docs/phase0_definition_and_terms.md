# Early Phase SoAs — the Issue, Definition & Terminology

What this project is now about, in one line: **the concrete Schedule-of-Activities (SoA)
representation problems that early-phase / experimental-medicine studies put on USDM** —
the complex cells, the merged cells, the sub-day dose-relative timing, the "P" predose
anchors, and the semantics buried in footnotes.

The study-type definition and terminology (microdose, Phase 0, Early Phase 1, etc.) is
still here as background, further down. But the driving question is no longer "what counts
as Phase 0" — it's "can USDM's SoA carry what these tables actually contain."

## The issue at hand

The starting point is `sources/EMP Study.docx` — Dave's notes plus real SoA screenshots.

> **What that document is, and what it is not.** A **scoping document** (clarified by Dave,
> 2026-09-21): notes plus screenshots, written to frame the problem. It is not protocol evidence.
> The issue it was written to raise is **monitoring timelines that span visits and days** — a
> measurement series running as its own schedule across the study-day columns rather than
> sitting in one cell. That is issues 1 and 5 below, and it is the centre of the question.
>
> **Its screenshots are of more than one study (established 2026-09-28).** Images 2 and 3 are
> **J2A-MC-GZGM / NCT05469126**. Images 1, 4, 5 and 6 are a recent
> **Eli Lilly subcutaneous single-ascending-dose study not on ClinicalTrials.gov** (cGMP,
> aldosterone/PRA, NT-proBNP); image 7 is a further unposted Lilly study, unidentified. Only
> GZGM can be quoted as evidence; the rest are context. Posted equivalents were found and
> onboarded — see `lessons_learned.md`.

**The quotations live in one place: `docs/report_source.yaml`.** This file names each issue and
its analysis; it does not repeat the evidence, because two copies of a quotation drift.

These SoAs are not exotic science — mostly ordinary clin-pharm PK/DDI and ascending-dose
tables — but the *cells* carry timing structure that a plain activity×timepoint grid can't
hold. Seven issues. Each carries an analysis of how USDM would carry it. The worked example for several of them is NCT06085482, whose
handcrafted USDM exists as a **vanilla** copy (timing left in footnote conditions) and an
**improved** copy (`_I`, timing moved into a separate *Dose and Monitor* profile timeline).

### 1. Dosing profiles — precise timing held in a secondary timeline, intervals included

Timing written as a note ("sampling times are relative to the oral dose") with running hours in
the cells, often for several activities at once. Includes **interval** activities — a urine
collection over 0–12 h, 12–24 h, 24–36 h across the day columns, with a tolerance on the
interval's *end* (NCT04014361). The scoping document showed bins that also start *before*
dosing; no posted protocol in the set shows that yet.

*Analysis:* a **profile** — a secondary timeline launched from an activity on the main timeline,
running in parallel with it (as in NCT06085482 `_I`). Open: an interval (start → end, tolerance
on the end) inside a profile of points; a second anchor inside one profile (the IV dose at 6 h).

### 2. Dose-relative timing in extended-hour notation

PK timed in running hours from the dose, past 24, with the calendar day in parentheses —
`24 (D2) … 96 (D5)`, and in a crossover a second series restarting at the Period 2 dose
(`… 120 (D26), 168 (D28), 240 (D31)`). The primary coordinate is elapsed time from dosing; the
"(Dn)" is a rendering. Dave's note: it must accept `24:00 hr, 36:00 hr, 48:00 hr, 72:00 hr …`.

*Analysis:* the **same as issue 1** — the running hours are the profile's timings. Specific here:
the profile launched once per crossover period, restarting its clock.

### 3. "P" — a predose anchor in individual cells

A literal `P` inside cells, per procedure, per period — heading a PK series, marking a
Day-1 assessment. Dave's note: *"need a 'P' for predose option for each cell."* What it means is
often not stated (NCT06085482: "P = predose (oral)", nothing more). Where it is stated it is a
**window** — "within 1 hour prior to dosing" is the commonest form across the corpus — and it
can be a small profile of its own (NCT02759107: predose ECGs "in triplicates every 15 minutes for
1 hour"). A further anchor: later days "at a time matched to predose".

*Analysis:* P is the profile's first timepoint; its timing before the dose should be specified
exactly — five minutes, or several hours — and where the protocol is silent the value is a
modelling choice, recorded as one.

### 4. Ordering of co-timed activities, and timing relative to another activity

One note for the whole table: "if multiple procedures take place at the same time point" do
ECG, then vital signs, then blood samples (NCT05469126, NCT04014361). Its loose form places one
activity relative to another without a gap — vitals and ECGs "before, but as close as possible
to, the PK sample times" (NCT02759107).

*Analysis:* **logic within a timeline** — a single visit becomes several timepoints, and the
timepoints order the activities. A common pattern; sometimes the gap is timed ("ECG 30 minutes
before vital signs"). NCT06085482 `_I` does not do this yet — its ordering note is still a
condition.

### 5. Parallel timelines that start before the dose

A series running as its own timeline, spanning the dose: coproporphyrin from 8 am on Day -1
across the dose (NCT05469126); ambulatory BP from a 24-hour baseline on Day -1 and "initiated
approximately 2 hours prior to dosing" on dosing days (NCT04014361). This is the pre-dose-start
angle of the already-settled continuous-monitoring case (`lessons_learned.md`).

*Analysis:* a **parallel profile running in combination with the main timeline**; the issue is
**synchronisation** between them. NCT06085482 `_I` ties each profile timepoint to its main-
timeline encounter. Open: a profile whose zero is a clock time on a baseline day, not a dose.

### 6. Dose-escalation cohorts — the same schedule, re-run per cohort

*Added 2026-09-21 when SAD and MAD studies were brought into scope.*

A SAD or MAD study prints **one** SoA and runs it **many times**, one cohort per dose level; the
table carries no cohort column. With it come the **cohort axis**, **sentinel dosing** (a pair
dosed first, the rest after a stated interval), **escalation gates** (cohort *n+1* conditional
on the safety review of cohort *n*), and **MAD repeat-dosing days**. NCT04014361's Part A
interleaves two cohorts across three periods, doses alternating between them, with "Safety
review completed after each dose level prior to escalation".

*Analysis:* **a new SoA pattern** — one schedule, run once per cohort, with an escalation gate
between cohorts. The nearest existing pattern is parallel arms running different schedules (here
the schedule is the same each time), the rarest in that scan (1.0%).

### 7. Footnote-encoded windows, repeat counts and conditional repeats

*Split out of issue 4 on 2026-09-28.* The cell shows `Xᵇ` or `Xᶜ`; the rule is in the footnote.
Seen only in the unposted Lilly SC SAD study: (b) a window — "within ± 1.5 hours of the scheduled
time"; (c) a repeat count on borrowed times — "in triplicate at predose and 12h … 96h to match
PK collection timing"; (d) a conditional repeat — injection-site assessment "repeated daily
until resolution" if reactions persist at 72 hours.

*Analysis:* (b) like issue 4, precise timing on a timepoint; (c) a **mini profile** at each
main-timeline timepoint it applies to; (d) a **parallel timeline with a condition** — the same
pattern as a daily diary from informed consent to study end, with different timings: entry
depends on the 72-hour finding, exit is resolution.

### Why these are the target

Each is a demand on how the SoA *model* stores timing and repetition, not on the science. They are exactly
the cases the general SoA patterns (`protocol_soa_patterns`) are thin on, because that
scan is light on short, dosing-anchored, footnote-heavy early-phase tables. Whether USDM
carries each cleanly is analysed in the report (`docs/report/early_phase_soas.md`), with the
reasoning shown, not asserted. Where an issue shows a shape the patterns miss or get wrong,
the patterns change.

---

## Background — the study type

### Definition

A **Phase 0 / exploratory study** gives a *sub-therapeutic* exposure under a reduced
preclinical package, purely to gather early PK, PD, mechanistic or imaging data — not to
assess safety/tolerability or efficacy, and not for therapeutic benefit. In practice the
corpus for this project is broader than strict Phase 0: it is **early-phase experimental
medicine** — intensively-sampled, dosing-anchored studies,
including the conventional Phase 1 clin-pharm PK/DDI studies (the four Lilly/Loxo protocols)
whose SoAs raise the issues above, and — since 2026-09-21 — **first-in-human dose-escalation
studies (SAD and MAD)**.

**The boundary is SoA shape.** The schedule is anchored on an intervention and timed from it
in hours, not on a calendar of visits. Size and duration decide nothing — the set holds
studies in the tens and the hundreds, running a day or running weeks. A schedule reading
"Week 4, Week 8, Week 12" is out however small the study; "predose, 0.5 h, 1 h, 24 h" is in
however large. Three mass-balance studies are kept despite the exclusion below, for their
table structure: NCT04234672, NCT03907540 and NCT04965389.

#### SAD and MAD

- **SAD — Single Ascending Dose.** First-in-human, normally in healthy volunteers. Sequential
  cohorts each receive **one** dose, at a dose level escalated cohort by cohort, with sentinel
  dosing within the cohort and a safety review between cohorts. Intensive PK follows the single
  dose. Often carries an appended food-effect or crossover period.
- **MAD — Multiple Ascending Dose.** The same escalation structure, but each cohort receives
  **repeat** dosing over several days or weeks at its dose level. Intensive PK on the first and
  last dosing days, trough sampling between; steady-state assessment is the point.

Both were **previously excluded** from this project as "conventional Phase 1". That exclusion
is **reversed** — they are in scope, because their SoAs carry a structure the other families do
not: the cohort/dose-level axis of issue 6 above. The reversal and its reasoning are recorded in
`docs/lessons_learned.md`.

The tightest well-defined sub-class is the **microdose study**: below all of ≤ 100 µg total,
≤ 1/100th of the NOAEL, and ≤ 1/100th of the pharmacologically active dose (≤ 30 nmol for
biologics). ICH M3(R2) sets out five example exploratory-trial approaches; the FDA
Exploratory IND guidance (2006) created the US "Phase 0" route; EMA aligns with ICH.

Search fact that still matters: **ClinicalTrials.gov has no "Phase 0" value** — these
register as **Early Phase 1**, and much pharma early-phase work is labelled Phase 1.

### "EMP"

Used informally for these studies; **unconfirmed**. The field is "Experimental Medicine
(EM)", so best guess is "Experimental Medicine Protocol" — not verified.

### Terminology

| Group | Terms |
|---|---|
| Umbrella / regulatory | Phase 0; exploratory clinical trial (ICH M3(R2)); exploratory IND / eIND (FDA); Early Phase 1 (ct.gov label); experimental medicine; first-in-human exploratory |
| Dose class | microdose / microdosing; sub-therapeutic; sub-pharmacological / sub-clinical; tracer dose |
| Methodology / readout | microtracer (¹⁴C); AMS (accelerator mass spectrometry); PET microdosing; LC-MS/MS bioanalysis; optical / fluorescence imaging microdose; radiolabelled microdose / dosimetry |
| Design variant | cassette / cocktail microdosing; Intra-Target Microdosing (ITM); microtracer absolute bioavailability; adaptive Phase 0/1; DDI / clin-pharm crossover |
| Dose escalation | SAD (single ascending dose); MAD (multiple ascending dose); first-in-human (FIH); sentinel dosing; dose-escalation / safety review committee; starting dose; maximum tolerated dose (MTD); cohort |

### Excluded (to keep searches clean)

Psychedelic "microdosing" (recreational); and — as a *study-type* boundary only —
therapeutic-dose mass-balance / ADME and oncology window-of-opportunity studies.

Two former exclusions have been **reversed**, both for the same reason — the boundary is SoA
shape, not study purpose:

- **Conventional clin-pharm DDI / PK** (reversed 2026-07-02) — precisely where the cell-level
  representation issues show up.
- **SAD / MAD dose escalation** (reversed 2026-09-21) — brings the cohort/dose-level axis,
  sentinel dosing and escalation gates, none of which the other families exercise.

Oncology dose escalation stays out. It escalates in *patients* against response, and its
schedule problem is cycle-based repetition — a Phase 2/3 shape, not this one.

### Two layers: corpus vs. project

- **Corpus (`protocol_corpus`)** — general purpose; any study with a real posted protocol
  PDF sourced only from ClinicalTrials.gov. No phase filter.
- **This project (`protocol_phase_0`)** — selects the early-phase subset used for the
  analysis. The chosen/rejected list is `docs/project_protocols.md`.

---
*Sources: `sources/EMP Study.docx` (notes + SoA screenshots, incl. NCT05469126 / J2A-MC-GZGM); ICH M3(R2); FDA Exploratory IND Guidance 2006; EMA M3(R2); Phase-0 Microdosing Network. SoA-shape and USDM-tracing findings: `docs/lessons_learned.md`.*
