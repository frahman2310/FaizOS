# The integrated econ and business track: four structures on the shared layer

Written 2026-09-24. The final specification for the econ track before anything is built. It combines the four
structures in this folder (`econ-reasoning.md`, `business-numbers.md`, `reading-evidence.md`,
`business-judgement.md`), the curriculum map (`../curriculum-map-econ.md`) and the independent review
(`review-econ.md`), which kept all four with changes and redesigned the layer between them. Where this file
disagrees with any of them, this file wins. Where it is silent, `../../structures/INTEGRATED.md` (the AI-track
spec) applies: the econ track joins that system; it does not build a second one.

**Goal (his words):** "comprehensive, unmatchable business acumen".
**Governing rule (his words):** "I need this to support and develop my cognitive use and development, not
outsource it to AI."

---

## 1. What business acumen is here, and why four structures

The integrating model is DiBello's finding on repeat-success executives (`../curriculum-design.md`): experts
hold **market, operations and money** as one model and see how a change in one moves the other two. Every
unit connects back to it (as a two-option question until he meets the bar cold, per §3 item 8).

Each skill is a different kind of learning, so each has its own session shape, drawn from its own experts:

| Skill | Kind of learning | Its steps, in plain words | Minutes | Borrowed from | AI-track twin |
|---|---|---|---|---|---|
| **Business numbers** (BN) | applied maths plus what a number means | The story, Direction and size, Build both columns, Check, Break-even, What it shows, Compare, Close | 25 | accounting worked-example studies, CFA "interpret" items, Damodaran (narrative before numbers, no-laptop quizzes, draft reviewed not graded), Mauboussin reverse DCF | production |
| **Reading evidence** (RE) | seeing and labelling to a standard | Who wrote it, Warm-up labels, Label the batch, Check, One odd number, What's missing, Close (+ 8-min rapid round) | 25 | rater and audit training (Plumlee: list explanations, then rule them out), lateral reading, natural frequencies (Gigerenzer), Schilit | evaluation |
| **Economic reasoning** (ER) | fixing wrong mental models, then predicting with them | The situation, Your call, Your chain, Check, Change one fact, What it proves, Close | 22 | refutation texts in economics (Brandts et al., J. Econ. Psych. 2022), self-built signed chains, predict-observe-explain | LLM behaviour |
| **Company and industry judgement** (CJ) | judgement with many valid answers | The job, Read the packet, Your call, What could go wrong, Reveal, Change one fact, Pair, Close | 40 (first cases: "guess the CEO's move", 30) | HBS/Darden/Ivey case preparation, chess "guess the move", structured analogies, Camuffo's scientific approach for founders (RCT, replicated on 759 firms) | system design |

**Facts to keep** (policy rates, market shares, lakh/crore, basis points, key dated figures) are not a
skill: they live only in the shared recall queue.

## 2. The governing rule, made enforceable

The review found the design tables right and the drafted sample units wrong in 18 places: a table handed over
with formulas filled in, chain links supplied, figures given that he was meant to find, an opening question
that leaked the answer. That is postmortem cause 3 and 4 returning through prepared material, so the rule is
enforced on the material, not only stated.

**He produces, before the AI responds, in every unit:** the direction and size, the table's set-up, the chain
with its signs, the label and which way it leans, the decision with its reason, the memo.
**The AI may:** set the job, supply sourced and dated context and data, question him (examiner, opponent,
devil's advocate), check against file B, point to *which* of his own rows or links is wrong, hold the record.
**The AI may not:** summarise a source he is set to read; fill in any part of his set-up, chain or memo;
name the fix; give the answer before his attempt (C11, C18); do arithmetic for a skill he has not passed cold.
Answer on request after two hints (C19), with the reason, then re-tested cold on a new surface (D7: revealed
answers are retained 1 time in 3).

**Enforcement: A and B files, then two checks, both already used on the AI track.** Every unit is two
files. File A is what he sees; file B holds the key, the outcome, the expert view and the sources. Nothing
from B appears in A. Before a unit is used:
1. `learn/check_unit.py` passes it (steps in order, every number traced to a verified source, jargon
   explained where first used), with the econ step lists added;
2. an independent adversarial audit, in the form of `docs/research/audit-units.md`, reads file A against one
   added checklist: does A contain any link, sign, formula, figure or conclusion he is meant to produce? does
   each record answer the question as dated? is every figure sourced, dated and not Tier 4?
The AI-track audit of the first 8 units found 2 blockers and 22 major faults that the checker could not see,
so the audit is not optional here either.

**Measure of the rule:** only unaided work counts (§4). High in-session scores with low 7-day cold scores is
the alarm that the AI is doing the work.

## 3. The shared layer (the AI track's layer, extended; one of each across both tracks)

1. **One recall queue.** Econ item types added. No recall step inside units, no second daily slot.
2. **One confidence measure.** Predicted score before each check; "sure / unsure" per item.
3. **One frame.** Commit, Check, Compare, Close, as in INTEGRATED.md; the step lists in §1 sit inside it.
4. **One stuck order.** His earlier answer, two options, one everyday picture, then the answer with the reason.
   The next hint only after he has written something at the current step. No retry-until-right on a graded
   item (the Aplia result: homework up, exams down).
5. **One mastery rule** (§4).
6. **One dashboard**, per skill: main score, 7-day cold score, prediction gap.
7. **One dated fact sheet**, with an econ section (SBP policy rate, CPI, PKR/USD, reserves; each line dated
   and labelled as observed or as a forecast).
8. **One fade rule.** Direction and "which way it leans" questions start as two named options; they open up
   after the bar is met cold at 7 days with options; they go back after 2 open sessions below the floor.
9. **One prediction log** for both tracks, Brier-scored, gating nothing. Forecasts measure calibration; the
   claim that forecasting training raises accuracy is disputed (Psychological Science 2025 reanalysis) and is
   not relied on.
10. **One weekly AI-off set per track.** It is the 7-day cold score.
11. **One whole-task slot per track per week**, rotating, staged, with an outside comparison after each stage.
12. **One codebook**, shared with AI evaluation.
13. **A and B files** for every unit in every skill (§2).
14. **One delivery rule and one change rule** as INTEGRATED.md (one step per message, plain words, the part
    template; no format change for 8 weeks, then only trial items, only on the cold score).

## 4. Mastery

**Mastered** = the bar on 2 sessions in a row, then the same bar cold at 7 days on a new company or source.
**Down one level** after 2 sessions below the floor (bar minus 20 points) or a "sure" answer that is wrong.

| Skill | Fixed bar | Trial (reviewed after 8 weeks of data) |
|---|---|---|
| BN | 11 of 12 pooled over 2 sets; units and "per what" right; no set-up error | 90-second placement items; project rubric 70 |
| RE | 11 of 12 fully correct (label, which way it leans, what it proves) over 2 batches; no fact/guess swap | agreement (kappa) 0.70 over 40 items, a guide until the key is re-audited; 5-of-6 warm-up gate; rapid round |
| ER | every sign and the end direction right, with a one-line reason, on 2 different cases | opposite link and deciding condition as gating |
| CJ | every required element present (base rate before the story, reason, what could go wrong, change-one-fact direction), checked against file B; the pick itself is tracked, not required (luck) | guess-the-move 60%; the as-of company test; Brier against a base rate |

Levels in every skill: aware, explain, apply, judge, each with an unaided test (see each structure, §3).
Placement before any worked example: he is a finance student, and worked examples stop helping learners who
already know the topic (Halabi 2005, verified).

## 5. Start order and the week

Each econ skill starts after its AI twin, when the shared layer is already running.

| Week | Econ start | Why then | Blocked until |
|---|---|---|---|
| 2 | **BN**: placement, then one unit a week | a week with no AI start; his strongest format (compute ~88%, B10) | placement sets, 2 weeks of re-sourced items, glossary |
| 5 | **RE** | after AI evaluation (week 4) teaches agreement and the codebook | his codebook decisions; key re-audit; problem items beyond the 12 |
| 9 | **ER** | after the AI week-8 review | 6 to 8 signed-chain keys from named sources; event library |
| 11 | **CJ** "guess the CEO's move" | after AI design's guess-the-move | 2 study cases per class, sourced |
| 13 | **CJ** decision cases | | 4 decision cases per class with sourced options and dated expert views on two sides |

The week from about week 13 (the AI week in INTEGRATED.md §5 unchanged):

| Day | Econ (minutes) |
|---|---|
| Daily | nothing extra (econ items are in the one queue) |
| Mon | BN unit 25 |
| Tue | RE unit 25 |
| Wed | ER unit 22 |
| Fri | RE rapid round 8 |
| Sun | econ AI-off set 15; alternate weeks a CJ case 40, or one stage of an econ whole task 60 to 90 |
| **Total** | about 2.3 to 3.1 hours; with the AI track about 9.3 to 11 hours |

Workload is not a constraint (C46). Extra time goes, in order, to CJ cases (as they are prepared), RE batches
(as the pool allows), a second BN unit while a class is below its bar. Never to drills past a cold pass.

## 6. What is taught, in what order

`../curriculum-map-econ.md` §2 (kept by the review): 11 phases, about 50 units, in the order nine expert
programmes agree on (accounting, quantitative skills and time value first; micro and finance/valuation; the
business functions alongside; strategy after micro; macro; integration last), with the 42-concept
prerequisite graph. Damodaran's valuation course is the backbone spine from the first BN weeks; the case
spine runs with CJ; the founder spine (YC, Camuffo) starts once phases 1 to 3 reach Apply.

**Top exams, both unaided and staged, with an outside comparison after each stage:**
- the 35-question company test on a company as of a past date, with three dated probability forecasts scored
  against what happened;
- a Damodaran-style valuation of four companies (one loss-making, one high-growth, one Pakistani or Indian in
  its local listing, one service firm; at least one AI company), narrative first, draft reviewed but not graded.

## 7. Content: what must exist first (the database is the source, and it is not ready)

The quality rule: a record becomes a teaching fact only if it has a source, a date and an evidence label, and
is not Tier 4 or `draft_needs_primary_source`. Checks found:

| Problem | Where | Consequence |
|---|---|---|
| All 30 business-model records and all 160 bridges still `draft`; 39 bridges on Wikipedia | 07_BUSINESS_MODELS, 19_COMMERCIAL_ANALYSIS_FRAMEWORK | re-open the source before any figure is used |
| Uber take rates conflict between two records | business models | resolve against the 10-K |
| QC key has no "wrong" verdicts (210 / 12 / 1 / 0 of 223) | 25_CHANGELOG/qc_results | a mark-everything-supported strategy scores 94%; add flawed items from regulator findings and known frauds |
| Evidence-label definitions contradict their use (REPORTED used for regulator figures; two ESTIMATE definitions) | 00_MASTER_INDEX/README.md vs records | he decides the codebook; the key is re-audited |
| Unit dating: a rate-rise outcome scored against data from outside the episode; a "live" prediction already five months old; the reserves figure stated as a level in one record and a forecast in another | ER sample unit 1; records | the pre-use audit asks "does this record answer the question as dated?" |
| Empty: case studies, failure cases, historical events, competitive advantage; no base rates or dated expert reasoning; 0 of 200 company profiles | 12, 13, 17, 18; phase 4 | CJ and both top exams are blocked until built |
| Missing topics: sales and go-to-market, management accounting, negotiation, operations, people, memo writing, estimation, forecasting | curriculum map §2 | cannot be taught until sourced |

**Build order:** shared-layer additions; BN placement sets and two weeks of re-sourced items; glossary; the
econ fact-sheet section; then RE's codebook and key audit; ER's chain keys and event library; CJ's case bank
(about 36 cases across six classes); company profiles for the top exams; missing-topic modules.

**Minimum viable first two econ weeks:** week 1 BN placement (18 first-step items, AI off) and one BN unit;
week 2 two BN units and the first econ AI-off set. Nothing else.

## 8. Fixed and trial

**Fixed** for 8 weeks: the shared layer; the four step lists; the mastery rule; A and B files with the
pre-use audit; no AI arithmetic before a cold pass (BN); he builds the chain, no diagram first (ER); no summary
of a source he is set to read (RE); the outcome hidden until he commits (CJ).
**Trial:** the start order and dose; every threshold in §4's trial column; the rapid round; the refutation step
(effect sizes unverified); the prediction log's value; the as-of test as a top exam; DiBello's model as the
spine; Pakistani versus other cases.

## 9. How we know it is working

INTEGRATED.md §7 applies unchanged, per econ skill: the 7-day cold score near the bar; the prediction gap
10 points or less after 4 weeks; outside tasks at the bar (a new company's filing, an unseen as-of case, the
valuation project). Specific to his requirement: his share of each unit's written reasoning (set-up, chain,
reasons) stays whole, and any unit where he stalled and was handed the answer shows up again cold within a
week.

## 10. How it plugs into what is already built (no new system)

The AI track's shared layer exists as `learn/` (commit "Build v2", 2026-09-24): `engine.py` (one FSRS recall
queue, results, dashboard, daily plan, predicted score, cold checks, outside tasks), `check_unit.py` (step
order, number sources, jargon), `facts.md` (the dated fact sheet), `units/<skill>/`. The econ track adds to
these files only:

| File | Addition |
|---|---|
| `learn/engine.py` | four skills (`numbers`, `evidence`, `reasoning`, `judgement`) in `SKILLS`, their start weeks (as §5, relative to day 1), their `passes()` rules and `BAR` values from §4 |
| `learn/check_unit.py` | the four step lists from §1 in `STEPS`; database record IDs accepted as sources for numbers only when the record is sourced, dated, not Tier 4 and re-opened (§7) |
| `learn/facts.md` | an econ section: policy rate, CPI, PKR/USD, reserves, each dated and labelled observed or forecast |
| `learn/units/{numbers,evidence,reasoning,judgement}/` | unit files A; keys (file B) kept where `check_unit.py` expects keys, never shown before his answer |
| `docs/research/` | an econ audit file per batch of units, in the `audit-units.md` form |

Econ items join the one recall queue and the one dashboard; there is no second engine, command set or
database. These edits wait for his approval of this spec, and for the session currently building `learn/`
to be finished, so the two do not collide.

## 11. Decisions only he can make

1. Approve this design, or change it, before anything is built.
2. The econ start week relative to the AI plan (proposed: week 2).
3. Valuation depth for a founder: Apply (founder target) or Judge (expert target).
4. The codebook: how REPORTED, OBSERVED and ESTIMATE are defined.
5. Pakistan/India-first cases or the expert order regardless of country.
6. Whether there is a real venture for the founder spine.
7. Paid material (case packs, CFA practice items) and an outside human grader for memos.
8. Which skill comes first if time runs short.

## 12. Decisions recorded

- **2026-12-13: approved by Faiz as written.** Defaults taken from this spec: econ starts in week 2 of the
  AI plan (§5); valuation depth for a founder is Apply (curriculum-map-econ.md); Pakistan/India cases are
  mixed with the expert order rather than placed first; no paid material yet.
- **2026-12-13: evidence-label codebook** (decided by Claude at Faiz's request, from
  `Econ_Commercial_Intelligence_DB/_staging/evidence-items/CODEBOOK_ISSUES.md`): the rule is *who is speaking,
  about whom*. OBSERVED = measured by an official statistics agency; REPORTED = an entity's statement about
  itself (including its own unaudited estimates); RULING (new) = a regulator, court, auditor or rating agency's
  finding about another party; ESTIMATE = a named third party's estimate (unnamed ones become not verified);
  FORECAST, ASSUMPTION, CALCULATED, INFERENCE, HYPOTHESIS, OPINION unchanged. One label per claim, no compounds. An authority's allegation that is not yet decided (a complaint, charge sheet or show-cause notice) is OPINION, with the word "allegation" in the note; it becomes RULING only once decided.
- **2026-12-14: codebook branches** (coordinator ruling on the evidence-units audit): a statistics agency's figure for a year still running is FORECAST, once the year has ended it is OBSERVED; the word "estimated" never decides the label, who speaks and when does. Figures quoted in a ministry's Economic Survey are labelled by the agency that measured them (PBS and SBP statistics OBSERVED); the ministry's own policy claims are REPORTED. A document relaying another party's finding is labelled by whose statement the reader relies on (HDFC relaying RBI's assessment of HDFC is REPORTED).
