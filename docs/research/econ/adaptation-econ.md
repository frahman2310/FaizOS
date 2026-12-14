# Adapting to Faiz: what his record predicts for the econ and business track

Written 2026-09-24, before any econ teaching. Every claim about him cites his record in
`docs/learning-evidence.md` (A = formats, B = message features, C = his rules, D = what recovers him,
E = weak spots) or `docs/research/postmortem.md`. Everything else is marked **INFERENCE**: a prediction
from that record to a new subject, not yet tested on econ material. The record comes from AI-engineering
lessons only; the econ track is where these predictions get tested.

Goal he set for this track (2026-09-24): "comprehensive, unmatchable business acumen".

---

## 1. What carries over directly (strong: measured on him several times)

| Finding | His record | What it means for econ |
|---|---|---|
| The template beats everything else | Same day, same lesson, same message length: 80% with the template (problem, fix, tiny generic example, picture, paths, about 5 questions) vs 27% without it (A12 vs A13) | Every econ explanation uses the same template. "The problem" is a real business puzzle, e.g. "Pakistani banks made record profits in 2023 while the economy shrank. Why?" |
| Tiny generic example first | Strongest single predictor (B1): 78 to 80% with it, 27% and 0 answered without | A lemonade stand, a shop or a single loan comes **before** HBL, Jio or Unilever. The real company comes second, as the thing the generic example explains |
| One new thing per part | ~8 new things per part: 0 answered twice (A11); 1 new thing: 80% (B5) | Finance is dense with jargon (NIM, CASA, WACC, repricing gap). One new term per part, explained in the sentence it appears in (C1, C5, C21, C33). The glossary check that already runs on AI lessons is extended to econ terms |
| Spell out every path | H rebuilt with paths 3/5; same lines without paths: not answered (B3) | Causal chains are paths. "If deposits reprice slower than loans, margin widens; if faster, it shrinks": both branches stated, never one left implicit |
| Cold "why" questions fail | 0/4 cold why-questions (B10); direction questions 0/3 open, 3/3 once given two named options per link (E12) | **Biggest risk for this track.** Economic reasoning is mostly "why" and "which way". Every why-question comes after a worked chain, and each link is first asked as two named options |
| Compute and classify questions work | Compute ~88%, classify 88% (B10) | Business-numbers drills and evidence labelling (REPORTED vs ESTIMATE vs INFERENCE) are formats he already handles; lean on them early |
| What recovers him | Own earlier answer 15/17 (D1), one everyday picture 8/10 (D2), two-option question 5/7 (D4), more prose 0/5 (D6) | Same stuck order as the AI spec: his earlier answer, two options, one picture, then the answer with the reason. Never a longer explanation |
| Giving the answer does not stick | Ends the stall 6/6, retained 1/3 (D7) | A revealed answer goes straight into the recall queue with a new-surface version due within days |
| No telegraphing | Flagged 4 times (B12, C11, C18) | Questions never contain the number to plug in or confirm half the answer |
| One part per message, 700 to 2,100 characters | B8, C25 | The database modules are 5,000 to 8,600 word reference pages. They are **source material, never handed to him**; each is cut into parts |

## 2. His weak spots that are core finance skills (medium: measured, but on AI material)

| Weak spot | Record | Where it shows up in econ and finance | Plan |
|---|---|---|---|
| E11: a saving or difference taken from one side only | L4 0/2 first try | Operating leverage, margin change, incremental return on capital, price-volume splits, "how much did the rate cut save" | A named drill family: every difference question asks for "before", "after", then "before minus after", until he passes it cold at 7 days |
| E12: which way a wrong number bends a decision; what a number proves | L6 R2 0/3 open, 3/3 with two options | Survivorship in fund returns, management guidance bias, "organic growth" definitions, adjusted EBITDA, a fund's best year | The core of the Reading-evidence skill. Starts with two-option direction questions and fades to open ones |
| E9: inverse relationships | rate vs duration, exp/ln (v1) | Bond price vs yield, discount rate vs present value, currency quotes (PKR per USD rising = rupee falling), P/E vs earnings yield | Taught with a picture and a two-row table before any question; flagged as a known trap in the recall queue |
| E3: counting per call vs per try | 3 in two parts on 09-14 | Per unit vs per customer vs per order (unit economics), per share vs total, annual vs quarterly | Every business number is stated with its unit ("per order, per month"); questions ask for the unit as well as the value |
| E10: arithmetic slips | 3 cases | Percent vs percentage points, basis points, crores and lakhs vs millions | A units line in every worked example; basis points and lakh/crore conversions put in the recall queue |

## 3. Warnings from the failed pilots (strong: his words, repeated)

- **Open investigation failed twice** (C40 to C43: "What am I supposed to do here", "seems unstructured and
  pointless", "i don't understand this at all"). HBS-style open cases carry the same risk. Every case starts
  with a clear job description (C41) and fixed stages with the evidence laid out (C42). The first cases are
  "guess the CEO's move" with two to four named options, before any open-ended case.
- **He wants his own thinking engaged** (C40: "my brain works much better than the AI"). Every unit opens
  with his commitment (a prediction, a pick, a first design) before any teaching, as in the AI spec's
  Commit, Check, Compare, Close frame. Explanation that he only reads is the failure mode.
- **Decisions must be real** (C35: "decisions cannot be this obvious"; C39: "harder, more like actual
  engineering decisions and more realistic"). Business decisions use real companies at real decision
  points, with every option one a sensible executive actually argued for.
- **Full context first** (C34): a decision point comes with the numbers the decision-maker had, dated,
  and without the outcome.
- **No format changes mid-stream** (C28, postmortem cause 1): the econ structures inherit the AI spec's
  8-week freeze.

## 4. What is different about this subject (INFERENCE, to test)

1. **Prior knowledge may be higher.** He is a finance student; the AI record started from zero Python.
   Worked examples help novices and can hurt learners who already know the material (expertise reversal,
   `curricula/skill-methods.md` A2). Each econ skill therefore starts with a short placement check (the
   rapid "first step" test, Kalyuga and Sweller), not at level 1 by default.
2. **The content can be anchored to outside sources.** Postmortem cause 1 was that one AI invented the
   curriculum, examples and numbers. The econ database already labels every claim (OBSERVED, REPORTED,
   ESTIMATE...), with a source URL and a verification date, and its QC passes found 0 wrong claims in 139
   samples (Phases 2 to 3). Teaching numbers come from these records, never from the tutor's memory.
   Records marked Tier 4 (Wikipedia) or `draft_needs_primary_source` are not used as teaching facts until
   replaced with a filing.
3. **There is an outside judge for most judgement calls: what actually happened.** A company's decision
   point from 2016 has a known outcome by 2026. System design has no such judge; business cases do,
   although an outcome also rewards luck (Mauboussin), so the comparison is with the reasoning of the
   best analysts at the time, not only with the result.
4. **Pakistan and India are his home ground.** 86 of the 160 business bridges are Pakistani or Indian.
   Cases from SBP, PSX companies, Jio, UPI and HDFC are likely more engaging and better remembered than
   US-only cases. To test: first-try rates on Pakistan/India cases vs US cases.
5. **Overlap with the AI Production skill.** Unit economics, cost per request and margins appear in both
   tracks. One shared recall queue (AI spec, shared layer item 1) lets one item serve both; the dated fact
   sheet gains an econ section (policy rates, CPI, FX, dated).

## 5. The governing rule: his thinking does the work (his requirement, 2026-09-24)

His words: "I need this to support and develop my cognitive use and development, not outsource it to AI."
This repeats C40 and C44. The postmortem shows FaizOS broke it in both directions, so the rule has two
halves and neither may be dropped.

| FaizOS mistake (postmortem) | What it looked like | Rule for the econ track |
|---|---|---|
| Cause 3a: reasoning designed out | He answered questions whose answers the AI already held; decisions were multiple choice with the AI's key (C35) | He produces the reasoning first in every unit: the prediction, the chain, the estimate, the decision and its reason, the memo. The AI does not explain before his attempt, except to give context and data (C34) |
| Cause 3b: attempt without comparison | Open investigation with no frame, no worked example, no expert answer; failed in six moves (C41 to C43) | Every attempt is followed by comparison with an **outside** expert answer or the real outcome, step by step (Kapur; Loibl, Roll and Rummel). Structure comes from the stages, not from AI hints |
| Cause 4: the AI wrote everything, including the numbers | Invented rates in "modelled worlds"; two givens contradicted each other; citation errors | The AI does not author content. Numbers come from dated, sourced database records or filings; expert answers come from named experts (analysts, case authors, CFA solutions, what the company actually did). The AI cuts, sequences and checks |
| Cause 5: measured what was easy | First-try accuracy on the AI's own questions; skills "banked" after one check | Progress counts only unaided work: the 7-day cold recheck, transfer to a new company he has not seen, and his own score prediction. High in-session scores with low cold scores is an alarm, not progress |
| Cause 8: machinery crowded out learning | 39 MCP tools, 220 commits mostly about the teacher | Econ adds no new machinery beyond the shared layer the AI spec already needs |

**What the AI may do:** set the problem and the job description, supply sourced context and data,
question him (examiner, opponent, devil's advocate), check his work against the key or the outcome, hold
the record and the schedule.
**What the AI may not do:** summarise a source he is meant to read, draft his reasoning or memo, give the
answer before his attempt (C11, C18), or decide what he should conclude. When he asks for the answer after
two hints (C19), it is given with the reason and re-tested cold on a new surface.

Detailed evidence for this section is being collected in `cognitive-development.md`.

## 6. Open questions only he can answer

- Start date relative to the AI plan (the AI spec starts one new track at a time; econ adds more).
- Relative priority of the four skills if time is short.
- Whether cases should lean to Pakistan/India first, or follow the expert order regardless of country.
