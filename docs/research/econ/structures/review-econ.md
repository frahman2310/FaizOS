# Review of the econ and business track, before anything is built

Written 2026-09-24 as an adversarial check of the four econ structures and the econ curriculum map against
`../../postmortem.md`, `../../structures/INTEGRATED.md`, `../verification-2026-09-24.md`,
`../adaptation-econ.md`, `../cognitive-development.md`, his record (`docs/learning-evidence.md`, A to E) and
the database (read only). Format follows `../../structures/review.md`. Only faults and fixes are listed.

Short names: **ER** `econ-reasoning.md`, **BN** `business-numbers.md`, **RE** `reading-evidence.md`, **CJ**
`business-judgement.md` (this folder); **MAP** `../curriculum-map-econ.md`; **INT**
`../../structures/INTEGRATED.md`; **DB** `Econ_Commercial_Intelligence_DB`. "§" is a section of the named file.

---

## 1. Time and load

### 1a. What the five files ask for each week, on top of INT's 7 to 8 hours

| File | Stated weekly dose | Minutes a week | Source |
|---|---|---|---|
| ER | none stated; one unit assumed (MAP §3.3 lists one ER unit type) | 22 (26 with teaching) | ER §2 |
| BN | 2 units, AI-off set, project (60 to 90 a month), 2 min a day in the queue | 50 + 15 + 15 to 23 + 14 = **94 to 102** | BN §8 |
| RE | none stated; one unit assumed, plus rapid round | 25 + 8 = **33**, plus a monthly "judge" read, untimed | RE §2, §3 |
| CJ | Decision case, "15-minute Study case", forecast log, monthly as-of test (90) | 40 + 15 + 5 + about 23 = **83** (98 if the Study case takes the 30 minutes CJ §2a gives it) | CJ §2d, §9 q1 |
| MAP | 3 min daily recall plus an estimation item; weekly forecasts; Spine A memo with cold call and revision; Damodaran weekly challenge; a monthly tool-free session | 21+, the rest untimed | MAP §3.3 |
| **Sum** | | **about 253 to 276 min (4.2 to 4.6 h)** plus untimed memo, challenge, judge read | |

With the AI track that is **about 11 to 13 hours a week plus untimed work**. Hours are not the objection
(C46). These are:

| Clash | Where |
|---|---|
| Recall is built **five** ways: INT's 10-minute queue, MAP's extra 3-minute slot, BN's "2 minutes a day", and in-unit recall in BN (step 1), RE (step 1) and CJ ("Warm-up"). `review.md` §2c removed in-unit recall from the AI units for this reason | MAP §3.3; BN §2, §8; RE §2; CJ §2b |
| Four monthly whole tasks with no clock between them (BN project final, CJ as-of test, RE judge read, MAP tool-free session), on top of INT's Saturday rotation: one week can hold five | BN §2, CJ §2d, RE §3, MAP §3.3 |
| Three prediction logs (ER ledger, CJ forecast log, MAP Phase 0 log) and three AI-off rules (ER, BN, cognitive-development §6d) | ER §2, CJ §2d, MAP §2.2, BN §2 |

### 1b. Where more time adds learning, and where it stops

| Skill | More of what | Helps? | Where it stops |
|---|---|---|---|
| CJ | more cases | **yes, the clearest case** (comparison of cases, Loewenstein, Thompson and Gentner, CJ §1) | preparation: the DB holds 0 case studies, no base rates, no dated expert reasoning; CJ §4d needs about 36 cases for C1 to C6 |
| RE | more batches and rapid rounds | yes, until the pool runs out | RE §4a calls the 12 MINOR QC verdicts "the best items", and RE §4d puts at least 2 problem items in every batch: 12 items fill 6 batches, six weeks at one unit a week. Then he meets repeats and learns items, not cues |
| BN | drills past a cold pass | no | his compute rate is about 88% (B10); overlearning fades (Rohrer and Taylor, `review.md` §1b). Spend it on N6 and the valuation project, where E12 lives |
| ER | more units, more ledger items | little, now | one signed-chain key exists (MONETARY concept note 6); `17_HISTORICAL_ECONOMIC_EVENTS` is empty; predictions resolve months later |
| MAP memos | weekly memo | probably, but blocked | no memo rubric and no expert memos exist (MAP §6.2 item 8) |

### 1c. Econ start order relative to the AI track

The AI track starts code and LLM behaviour in week 1, production in week 3, evaluation in week 4, design in
week 6 (INT §4). Each econ skill is a near-copy of one AI shape, which makes a start cheaper if the frame is
really shared.

| Week | Econ start | AI twin | Why then |
|---|---|---|---|
| 2 | **BN** placement (N1 to N3), then BN units | production | a week with no AI start; his strongest format (B10); most DB material marked full |
| 5 | **RE** | evaluation (week 4) | kappa, codebook and rapid round are taught once there (RE §7) |
| 9 | **ER** | LLM behaviour | after the AI week-8 review; needs 6 to 8 chain keys first |
| 11 | **CJ Study shape** | design "guess the move" (week 6) | the case bank cannot exist earlier |
| 13 | **CJ Decision case** | design session | once 4 Decision cases per class are sourced |

No study tests staggered starts for one adult: **trial**, as INT §4.

---

## 2. Duplication and complexity

### 2a. The same machine built five times

| Machine | ER | BN | RE | CJ | MAP | One thing instead |
|---|---|---|---|---|---|---|
| Recall | queue | step 1 + 2 min/day | step 1 | Warm-up | +3 min/day | INT's one queue, no in-unit recall |
| Prediction log | ledger | project value to "the log" (MAP §5.4) | — | forecast log + journal | Phase 0 log | one log, both tracks, measurement only |
| Confidence | 0 to 100% per call | predicted score per item | predicted count of 6 | probability + predicted cold score | rating before placement | INT's predicted score; sure/unsure per item |
| Confident-error cut | 80% | 80% | 80%, but RE never collects per-item confidence, so the rule cannot fire | undefined | — | "sure" and wrong |
| Two-option fade | 2 cold passes at level 2 | 3 open calls right in a row (never given open calls, so it cannot fire) | 2 sessions + 7-day cold | 7-day cold | 2 passes in a row | one rule (9b) |
| Down rule | 2 below floor or confident error | same, then a fixed 1, 3, 7-day ladder | same | **one** error in a cold review | falling monthly score | INT's |
| Close | 3 lines | 2 | 2 | 8-field journal + 2 | "triad close", 3 more lines after **every** unit (MAP §1.3) | INT's one line + predicted vs actual |
| Keys | inline "(Key: …)" | inline | inline | separate B file | — | CJ's A/B split everywhere |

### 2b. What he would have to learn about the system

| Count | Number |
|---|---|
| Step names | **36** (ER 10, BN 9, RE 8, CJ 9), on top of about 20 in the AI track |
| Session shapes and variants | **16** (ER unit, teach variant, placement; BN unit, worked-example variant, placement, AI-off set, project; RE unit, rapid round, judge read; CJ Study, Decision, Founder, forecast log, as-of test) |
| Map-only machinery | Spines A, B, C; triad close; milestones M1 to M6; two top exams; Phase 0 |
| Numeric thresholds and doses | **about 90** by my count (ER about 14, BN 25, RE 22, CJ 20, MAP 12) |
| Design text | **2,143 lines**, against 1,389 for the AI track and the postmortem's 251-line rulebook (cause 1) |

This is postmortem cause 8 at a larger size than the AI track had.

### 2c. One shared thing across econ and the AI track
1. **One queue**; econ adds item types (fresh-number items, sign items, label items, cue-to-move cards).
2. **One prediction log**, both tracks, Brier scored, gating nothing.
3. **One weekly AI-off set per track**, which is that track's 7-day cold score (BN's set is the model).
4. **One case-file format**: file A (what he sees), file B (key, outcome, expert view).
5. **One evidence-label codebook** shared with AI evaluation (RE §7 already reuses kappa and count trees).
6. **One glossary, one dated fact sheet** with an econ section (INT items 7, 8).
7. **One whole-task slot per track**, rotating, every task staged.
8. **One mastery rule and one fade rule** (section 9).

---

## 3. Cognitive-offloading audit

The design tables say the right things. The sample units, which show what would be sent, break them.

### 3a. Where the AI would in practice do his thinking

| # | Place | What happens | Fix |
|---|---|---|---|
| 1 | BN §6 unit 1 msg 1 q2 | "More orders at the **old** margin: help or hurt?" gives away the split before he builds; BN §1 says the set-up "is where E11 lives" | ask for the total change and "which two states would you compare?" |
| 2 | BN §6 unit 1 msg 2 | table arrives with the "without" column defined and all three subtraction formulas plus the tie check; he only multiplies | empty columns with blank headers; he names them |
| 3 | BN §6 unit 1 msg 3 | pointer "What goes in Q1 FY26 actual?" names the fix, which BN §2 step 5 forbids | "Row 3 does not tie to your rows 1 and 2" (his own numbers, D1) |
| 4 | BN §6 unit 1 msg 4 | the AI supplies the model ("contribution minus adjusted EBITDA is the cost layer") | ask what sits between the two first |
| 5 | BN §6 unit 2 msgs 1, 2 | worked inversion, then a row label that is the formula, and the payout assumption given; BN §2 says no worked example after a passed placement | blank labels; he states the assumption; worked example only per placement or as the comparison (C45) |
| 6 | ER §6 unit 2 msg 3 | "price ↑ → ?; price ↑ → volume → ?; input costs ↑ → ?" hands him every link; ER §2 step 3 forbids supplying a link | "Write the chain from the cost rise to gross margin" |
| 7 | ER §6 both units, msg 4 | "restate your chain" straight after the diff is on screen: copying, not generating | the change-one-fact item is the restatement |
| 8 | ER §6 both units, msg 6 | both "proves / does not prove" keys are "does not prove": he learns the default | balanced keys |
| 9 | RE §6 unit 2 msg 1 | "Open PACRA's report yourself. Find the receivables figures", then the figures, the 86% and the 540 days are given, and 540 days converted | page number and question only |
| 10 | RE §6 unit 2 msg 1 | "Satyam's fake sales also showed up first as receivables" before his list; RE §2 step 6 forbids it | move to the "expert additions" |
| 11 | RE §6 unit 1 | warm-up items 4 and 6 are the batch's items A and B (PKR 387.7bn; Nestlé 110bp): the warm-up key gives the batch labels | no sentence twice in a session |
| 12 | RE §6 unit 1 items B, D, E | stems such as "Does counting receivables this way push…" name the cue (B12) | one fixed stem: "which way does it lean, and why?" |
| 13 | CJ §6 sample 1 msg 1 | gate asks if he knows "what India's competition regulator decided in 2017": leaks option C and decision point 2 | "do you know how Jio's entry played out?" |
| 14 | CJ §6 sample 1 msg 2 | packet gives "4G-only, large fixed costs, low cost per extra user" (INFERENCE, DB authors): the case's main insight | only facts dated before the decision |
| 15 | CJ §2b step 7, both samples | "Dated expert reasoning: none in the DB"; fallback is the DB's own "Lesson": an AI agent as expert (postmortem causes 4, 5) | no sourced expert view, no run (extend CJ §4c) |
| 16 | CJ §2b step 4, both samples | "No sourced base rate; your guess is logged": attempt without comparison (cause 3b) | step off until sourced, as ER does |
| 17 | MAP §3.1 Spine A | tutor cold-calls, he revises, the AI grades on a rubric: his memo absorbs the AI's objections; AI grading is cause 5 | compare with an outside expert memo; no revision round (cognitive-development §6b) |
| 18 | BN §2 step 6 | "AI may state when two inputs move together" is part of the answer | only after his flip point |

### 3b. Where it swings to unstructured open work (C41 to C43)

| Place | Task | Fix |
|---|---|---|
| MAP §5.3, CJ §3 level 4 | 35-question as-of test, 90 min: A11 (51 questions at once) at exam size | four stages (years 1 to 3; forecast; reveal year 4; update; reveal year 5), expert comparison after each |
| MAP §4.2 row 1.4, M1 | "an annual report cold… five flags, 60 minutes" (B7 file hunting) | RE's judge read, staged, with page numbers |
| BN §2 project | four open deliverables on a real company | keep (Damodaran); four weekly stages, each compared with a named valuation |
| ER §6 unit 2 msg 7 | "pick one listed company that has announced a price rise" | the company and data are given |
| CJ §2b step 5 | issue tree, hypothesis, ranking and probability in 9 minutes; the issue tree is never taught | teach it once in a Study case |
| MAP §3.1 Spine C | weekly venture update and customer log | out of scope until MAP decision 5 |

### 3c. Grades

| File | Grade | Reason |
|---|---|---|
| ER | **B** | right design (he builds the signed chain, no diagram first); samples hand him links and let him copy the diff |
| BN | **B−** | best rules on paper (no AI arithmetic before a cold pass); sample unit 1 gives him the set-up that is the skill |
| RE | **B−** | strong frame; sample unit 2 breaks its no-summary and no-early-explanation rules; the warm-up leaks the batch |
| CJ | **B on paper, C as it would run now** | the A/B split is the best guard in the track; with no sourced options, base rates or expert views, the AI fills the gaps |
| MAP | **C** | AI-graded revised memos, a 35-question exam and open reading, outside the structures' guards |

---

## 4. Evidence quality: the three weakest claims per file

| File | Weak claim | Why weak | Verdict |
|---|---|---|---|
| ER | Brandts refutation "beat ordinary teaching in the field (340 vs 272)" (§1) | 340 and 272 are **cohort sizes** (`../econ-reasoning.md` line 125), not results; effect sizes unverified. ER has the corrected citation (*J. Econ. Psychology* 2022); the research file (line 123) still says "JEBO 2021" | trial; fix both files |
| ER | opposite link and deciding condition as gating points (§2, §3) | Jägerskog, qualitative; ER §8 grades it "weak" yet puts it in the fixed bar | scored, not gating |
| ER | CORE 0.26 SD for "open every unit with a dated situation" | a whole-course quasi-experiment turned into a 2-minute unit rule | practice, not measured for this use |
| BN | 100% on a 6-item set (§3) | one arithmetic slip (E10, "not a concept gap") fails the set, the small-sample fault `review.md` §3 found in the eval bar | pool 12 items, bar 11 |
| BN | decomposition "[M]" for rough size first (§1) | online **group** deliberation; its Study 3 found the benefit larger in groups than individuals (`../business-numbers.md` line 100) | trial |
| BN | fade schedule "weeks 1 to 2, 3 to 4" (§5) | invented dates; the same paragraph says "on evidence, not on a date" | fade on his cold set-up score |
| RE | kappa 0.70 over 40 items against the DB key (§3) | RE §4b: the key is AI-written and its usage contradicts its definitions (157 of 160 bridges REPORTED, incl. regulators and ADB). The kappa-of-zero example uses QC verdicts, not the nine labels he assigns | guide only until a key audit |
| RE | 20-second rapid round, retire after 3 (§2) | Kellman; "no finance study exists" (RE §1); retirement rule from a search summary (`review.md` §3) | trial |
| RE | 5-of-6 warm-up gate | borrowed from evaluation, where it is itself a trial | trial |
| CJ | DiBello's triad as the spine (§1; MAP §1.1 "the only source that describes the end state") | [S], read through a blog summary; no validity data for the profiler format that becomes top exam 1 | framing only; as-of test a trial |
| CJ | ShadowBox for 1 / 0.5 / 0 scoring (§2a) | fire and military; and every option must be one someone argued for (§2a), so every non-chosen option scores 0.5: the scale collapses | score the reason against sourced arguments |
| CJ | Green and Armstrong for the outside-view step | 8 conflict situations; the DB has no base rates to compare with | step off until sourced |
| MAP | Rohrer 2015 (74% vs 42%) for rotating four skills across a week (§3.3) | the study interleaves problem types in one set; rotating subjects across days is different | interleave in the queue; week layout trial |
| MAP | Kulik 91 to 100% for a 90% bar (§5.1) | the band starts at 91, and the structures use 100% | one rule (9c) |
| MAP | 100+ resolved forecasts for S9 Judge (§5.3) | at 1 or 2 a week with quarter-long lags, over a year before testable; ER uses 30, CJ 50 | no gate |

**Forecasting.** All four structures follow the verification file (Brier as a measure; no claim that training
makes him more accurate). But ER level 4, CJ level 4 and MAP still use the log as a **gate**. It should gate
nothing.

---

## 5. Conflicting rules

| Rule | Conflict | One rule |
|---|---|---|
| Mastery bar | ER full chain on 2 cases (level 1: 12 of 12); BN 6/6; RE 6/6 + kappa; CJ all required elements; MAP 90% + transfer | INT's rule, one bar per skill (9c) |
| Down | CJ: one cold error drops a level; others: 2 below floor or a confident error | INT's |
| Recall schedule | BN fixed 1, 3, 7 days vs INT's FSRS | FSRS |
| Answer-giving | ER step 6: a wrong twist gets an explanation at once; BN step 5: one pointer, then the full working. His rules C12 ("try again with a small reframe and hints") and C19, resolved in his record as: never reveal unasked; answer after he asks or after the second failed hint | INT's stuck order. Dolar is about retrying the same graded item; a hint is not that. Keep "no retry-until-right", drop "no hint" |
| Session length | ER 16 to 26; BN 25; RE 25 + 8; CJ 30 or 40 (+90 monthly); MAP "20 to 25" | 20 to 40 by skill, as INT |
| Step names | ER "Call, Chain, Check" uses Check for INT's Compare; CJ's "Commit" is step 5, after commits in steps 3 and 4 | INT's frame, plain middles (9d) |
| Close | INT one line; ER three; CJ eight fields; MAP a triad close on every unit | one line + predicted vs actual; triad question inside CJ's Pair step only |
| Labels | RE nine; MAP §3.3 four | nine |
| Forecast bar | 30 / 50 / 100+ | none |
| Placement | BN 5 of 6; ER 3 of 3; MAP "twice right with reason" | 5 of 6 first-step items, then the DB L3 task |
| Worked examples | BN, MAP: only after failed placement; his C45 (09-24): worked examples "are a good reference point" | before practice after a failed placement, and after every attempt as the comparison |

---

## 6. Fit with his record

### 6a. Repeats of reported failures

| Risk | Where | Record | Fix |
|---|---|---|---|
| Too many new things per part | ER unit 1 msg 1 (policy rate, CPI, fiscal year, IMF arrangements, net spread, despatches, assembler, 4 targets with confidence); CJ sample 1 msg 5 (predatory pricing, relevant market, base stations, 2300 MHz, dominance) | about 8 new things: 0 answered twice (A11, B5) | one new term per part; split ER msg 1 |
| Jargon in names | "Call, Chain, Check", flip point, bend, codebook, lateral source, premortem, B case, reference class, issue tree, leg, triad, kill criterion, Spine A/B/C | C1 ×5, C33 | plain names (9d), glossary first |
| Untaught term tested | ER unit 2 msg 2: "what is the word for how strongly sales respond to price?" before elasticity is taught | E7, C17 | give the word in the worked example |
| Cold why | CJ sample 1 msg 6 "what, if not the complaint, explains that?" with no 2017 to 2025 data; RE unit 1 msg 1 "what mistake do you expect most?" before the codebook | 0 of 4 (B10) | data first, or two options |
| Telegraphing | 3a rows 1, 3, 11, 12, 13; ER unit 1 msg 5 keeps the key inside the template | B12, C11, C18 | keys in file B only |
| File hunting | RE "Find the receivables figures" with no page; MAP M1; as-of test | B7, C29 | page number and question |
| Deciding without the data | CJ sample 1: Airtel's own share, revenue and debt are [CHECK] and absent, yet he must choose Airtel's move | C34, C39 | CJ §4c already bars this; the sample breaks it |
| Options without numbers | CJ options state no effect on a target number | B14, C32 | each option states its effect on the deciding number |
| Repetition | RE warm-up reuses batch sentences; Jio is famous (CJ §9 q3) | C22, C27 | new surfaces; disguise famous cases |

### 6b. What worked and is dropped or weakened
- **Worked examples as a reference** (C45): reserved for failed placements; restore them as the comparison.
- **Short-question rhythm** (A9): CJ's Decision case has 9 long written steps, the fault `review.md` §5c found
  in the design crit. Add short checks after steps 3, 5 and 7.
- **Session summary** (C8, "NON NEGOTIATABLE"): absent from all econ files. A factual system log (done, scores,
  due) fits the governing rule; his Close line stays his.
- Kept well: his own earlier answer as rung 1 (D1, 15 of 17) in all four.

---

## 7. Fact check against the database

✓ = matches the record named; arithmetic recomputed.

| # | Claim (file) | Record | Result |
|---|---|---|---|
| 1 | 22% effective 27 June 2023, held to 10 June 2024; CPI 29.2% FY23, peak 38% May 2023; 26 IMF arrangements since 1958 (ER) | MONETARY Case 1; INFLATION Case 2; INTL Case 1 | ✓ all |
| 2 | Rupee 204.6 → 286.1 (ER) | INFLATION (SBP Statistical Supplement) | ✓; 286.1 / 204.6 − 1 = 39.8% (the record says so), 1 − 204.6 / 286.1 = 28.5% ✓. **But the refutation's evidence, "a 22% rate, and the rupee still fell to 286.1", misstates timing**: the rate was 13.8% at end FY22 and reached 22% three days before FY23 ended (INFLATION line 145). The cited "MONETARY misconception 4" does not contain 286.1 and labels its reading INFERENCE |
| 3 | Outcomes scored for "the record 22% rate" (ER unit 1 msg 4) | three bridges | numbers ✓ (Meezan Rs64.08bn → 76.85bn, +19.9%, profit about +1% to Rs26.36bn; cement −17.59% to 33.6 Mt, March domestic −28.75%; Indus Q2 FY23 profit −72% to Rs1.33bn, gross loss Rs491m vs Rs5.264bn, other income +38% to Rs3.454bn). **All three miss the episode**: cement (July to March FY23) and Indus (Oct to Dec 2022) predate the 22% rate; Meezan compares 9M CY23 with 9M CY24, when rates were held then cut. The cement record blames politics, devaluation and the economy, not rates |
| 4 | 27 April 2026 hike, 100 bp to 11.5% (ER unit 1 msg 7) | MONETARY Case 1 and line 207 (SBP release 27 April 2026) | ✓ traceable (effective 28 April); not re-checked at SBP (no browser). **Not live**: "the two quarters after" is roughly May to October 2026; today is 24 September, and the same record already reports August inflation and the September hold. It fails the hindsight gate CJ uses |
| 5 | Schwab $10.682bn → 9.427bn, $1.255bn (ER) | BRIDGE-CASHSORTING-SCHWAB-001 | ✓ (source is Schwab's own release, yet tier 3) |
| 6 | Unilever +11.3% price, −2.1% volume, +9.0%, −210 bp, €4.3bn; Indus FY23 units −58% to 31,100, revenue −35% to Rs177.71bn, profit −39% to Rs9.66bn, margin 6.7% → 4.5% (ER) | PRICEPOWER-UNILEVER (tier 1); FXPASSTHROUGH-INDUSMOTOR (tier 3) | ✓ all; 2.2 points ✓; tea-stall 67 cups ✓ |
| 7 | Swiggy Q1 FY26 GOV ₹5,655 crore, −4.6%, adjusted EBITDA −15.8%; Q1 FY27 ₹7,907 crore, 0.2%, loss ₹778 crore (BN) | MOD-BIZ-UNITECON (letter; Inc42 tier 3) | ✓, Q1 FY27 rightly [CHECK]. Key ✓: −260.1, −363.7, +15.8; 275.9 = 379.5 − 103.6; cost layer 633.4 → 793.8; break-even 10.0%. Inc42's year-ago loss is ₹896 crore vs the key's 893.5: fix the source first |
| 8 | Forward P/E 9.50 (369 firms); costs of equity 19.87% and 27.21% (BN) | FIN-VALUATION note 14 | ✓; 9.34% and 16.68% ✓. The DB builds both for an "illustrative" beta and calls the 19.87% method "hard to reconcile" with SBP inflation; BN calls both "defensible" |
| 9 | 124.63 / 1,384.78 → 9% (BN) | FOUND-MATH "Discounting" | ✓ |
| 10 | Uber take-rate conflict (BN §4c) | BM-MARKETPLACE-TWO-SIDED-001 vs UNITECON | ✓ conflict real; each record's arithmetic holds; swapping the BM card's labels matches the Q4 pattern, so the BM card is the likely error. Confirm in Uber's filing |
| 11 | QC: 223 claims; 210 / 12 / 1 / 0 (RE) | six QC results files (42 + 42 + 28 + 28 + 41 + 42) | ✓ exactly; 94% ✓ |
| 12 | Registry 409 (164 / 109 / 135 / 1); bridges 160, 157 REPORTED, 39 tier 4 all `draft_needs_primary_source`, 65 tier 1, 56 tier 3, 35 PK, 51 IN (RE, ER, MAP) | registry; bridges | ✓ all |
| 13 | Apple $69,860m vs $39,777m + $5,718m (+ $33,180m = $78,675m); PKR 387.7bn vs 259.2bn (+49.6%); SECP Rs253bn / 2.5m ≈ Rs101,200; cement Rs330 → 425 (+28.8%); Hubco PKR 65,972m, 86%, 540 days; Beneish tree 5 of 76 (RE) | FIN-STATEMENTS; industry profiles; bridges | ✓ all |
| 14 | "Ammonia: 160 Mt produced in 2025e" (RE warm-up 3) | INDUSTRY-CHEMICALS-FERTILISERS-001 | **Wrong as written.** The record says "160 Mt of contained nitrogen" after QC phase3_qc_A #14. RE strips it and reintroduces the "wrong measure" error its own codebook lists |
| 15 | "expected FX reserves of USD 21.4bn" is a FORECAST (RE warm-up 2) | FIN-VALUATION (QC phase2_qc_B #1) | ✓ there, but **MONETARY Case 1 still states "reserves of $21.4 billion" as a level**. The DB contradicts itself, and ER draws on that module |
| 16 | Jio 16m in 26 days; 6.4%, no circle above 7%; 72m 4G users; 66% of base stations; TRAI shares 2025, 2026; Airtel India EBITDA 60.1%; ARPU ₹264 vs ₹215.6 (CJ) | MICRO-PRICING, MICRO-GAMETHEORY Case 1, INDUSTRY-TELECOM-001 | ✓ all. But "Airtel ended with the highest margin" sets Airtel India's one quarter against nothing for Jio; the DB gives Jio 51.9% for full-year FY26 at group level: a period and scope mismatch (E3) inside the lesson |
| 17 | "India had 10 or more operators before Jio" (CJ packet, "REPORTED") | not found | **Untraceable.** The DB says "several established operators" (GAMETHEORY line 148) |
| 18 | Airlift $85m at $275m, eight cities, rent PKR 1.7m and power PKR 1m a month (CJ) | BIZ-MODELS Case 3; UNITECON | ✓, but city count and costs come from July 2022 reports: hindsight sources in an August 2021 packet |
| 19 | "117 misconceptions in 19 modules" (ER §4.1) | modules | **Untraceable as stated**: my count is 28 modules with the section, about 174 items |
| 20 | "196 gap seeds" (MAP §2.10) | `gap_seeds.csv` | 195 rows (196 lines with header); CJ's 195 is right |

Of about 60 numbers checked, all but five match their records (rows 14, 15, 17, 19, 20). The larger problem
is **use**: ER unit 1 scores a question against outcomes from the wrong period, its "live" prediction is five
months old, and CJ compares margins across periods and scopes. A "check every number" pass would not catch
these. Prep needs a second question: does this record answer the question as dated?

---

## 8. Content readiness

### 8a. Before econ week 1 (BN, AI week 2), in order
1. The shared-layer changes in INT (9b), so BN does not build its own queue, log and key format again.
2. Placement sets for N1 to N3: six first-step items each, keys by script from DB exercises with answer guides.
3. Two weeks of items from re-opened sources: replace Swiggy Q1 FY27 with Swiggy's letter; resolve Uber; check
   every BM benchmark against its tier-1 source (all 30 BM records are `draft`).
4. Glossary entries for every term in those items (GOV, contribution margin, crore, lakh, basis point, take
   rate, adjusted EBITDA).
5. BN sample unit 1 rewritten (3a rows 1 to 4).
6. Econ section of the fact sheet, reserves labelled as SBP's expectation.

### 8b. Later starts
- **RE (week 5):** his codebook decisions (RE §9 q1, q2); key re-audit of the first 4 batches; fix the ammonia
  and reserves items; add problem items beyond the 12 MINOR verdicts (Satyam, Wirecard, Luckin figures in
  FIN-STATEMENTS, regulator findings as keys).
- **ER (week 9):** 6 to 8 signed-chain keys from named sources; unit 1 rebuilt with in-episode outcomes and a
  truly unresolved ledger item; step 4 off until the event library exists.
- **CJ (weeks 11, 13):** 2 Study and 4 Decision cases for C1 and C2, each with sourced options, dated expert
  views on two sides and a hindsight check of file A.

### 8c. Minimum viable first two weeks of econ

| Econ week | What runs | Minutes |
|---|---|---|
| 1 | BN placement N1 to N3 (18 first-step items, AI off); one BN unit on the weakest class; econ items enter the shared queue | about 27 + 25 |
| 2 | two BN units; first econ AI-off set (4 items), the first 7-day cold score | 50 + 15 |

Nothing else. MAP §2.2 opens the forecast log in week one; that buys earlier data for one more log before any
teaching, with a disputed training value. It opens with ER in week 9.

---

## 9. Verdicts and the integrated econ specification

### 9a. Verdicts

| File | Verdict | Required changes |
|---|---|---|
| ER | **keep with changes** | fix unit 1's dates and "live" item; no link skeletons; no restating the visible diff; balanced keys; opposite link and condition not gating; hints before explanation; start week 9 |
| BN | **keep with changes** | blank table headers; pointer against his own rows, never the fix; fade on cold set-up score; pooled bar; one unit a week after placement; project staged; no in-unit recall |
| RE | **keep with changes** | no repeated sentences; fixed stems; never supply figures from a page he is set to read; kappa a guide until key audit; codebook decided by him; fix ammonia; start week 5 |
| CJ | **keep with changes; not runnable yet** | gate without the leak; packets without the insight; score reasons, not picks; step 4 and expert reveal off until sourced; teach the issue tree; as-of test staged; one error no longer drops a level |
| MAP | **keep §2 (order) and §6 (build plan); redesign §3.3, §5, Spine A** | remove the 3-minute slot, triad close on every unit, four-label list, 90% bar, AI-graded revised memo; stage the top exams |
| Cross-skill layer | **redesign** | one of each (below) |

### 9b. Shared layer additions (to INT §2)
1. **Queue**: econ item types; no recall inside units; no second daily slot.
2. **Prediction log**: one for both tracks, Brier scored, gates nothing.
3. **AI-off set**: one a week per track; it is the 7-day cold score.
4. **Case files**: A (he sees) and B (key, outcome, expert view) for every skill; no key in a template; each
   record checked for "does it answer the question as dated?".
5. **Codebook**: one, shared with AI evaluation.
6. **Whole-task slot**: one per track per week, rotating, staged, outside comparison after each stage.
7. **Confidence**: predicted score before each check; sure/unsure per item; probabilities only in the log.
8. **Fade**: two named options until the bar is met cold at 7 days with them; then open; back after 2 open
   sessions below the floor (RE's rule, everywhere).
9. **Hints**: INT's stuck order (it encodes C12 and C19); no retry-until-right on a graded item.

### 9c. One mastery rule, econ bars
Mastered = the bar on 2 sessions in a row, then the same bar cold at 7 days on a new company. Down one level
after 2 sessions below the floor (bar minus 20 points) or a "sure" answer that is wrong.

| Skill | Fixed bar | Trial (reviewed after 8 weeks of data) |
|---|---|---|
| ER | every sign and the end direction right with a one-line reason, on 2 different cases | opposite link and condition as gating; level-1 12 of 12 |
| BN | 11 of 12 pooled over 2 sets, units and "per what" right, no set-up error | 90-second placement; project rubric 70 |
| RE | 11 of 12 fully correct (label, lean, proves) over 2 batches, no fact/guess swap | kappa 0.70 over 40; 5-of-6 gate; rapid round |
| CJ | every required element (CJ §3 list) present, checked against file B | guess-the-move 60%; as-of test; Brier against a base rate |

### 9d. Plain step names (inside Commit, Check, Compare, Close)

| Skill | Steps |
|---|---|
| ER | The situation, Your call, Your chain, Check, Change one fact, What it proves, Close |
| BN | The story, Direction and size, Build both columns, Check, Break-even, What it shows, Compare, Close |
| RE | Who wrote it, Warm-up labels, Label the batch, Check, One odd number, What's missing, Close |
| CJ | The job, Read the packet, Your call, What could go wrong, Reveal, Change one fact, Pair, Close |

"Flip point" becomes Break-even; "bend" becomes "which way it leans"; "premortem" becomes What could go wrong.

### 9e. The week, from about week 13 (INT §5 unchanged, econ added)

| Day | Econ session (minutes) |
|---|---|
| Daily | nothing extra: econ items sit in the one queue |
| Mon | BN unit 25 |
| Tue | RE unit 25 (the slot the AI LLM unit frees after week 8) |
| Wed | ER unit 22 |
| Fri | RE rapid round 8, beside the AI rapid round |
| Sun | econ AI-off set 15; then, alternating weeks, a CJ case 40 or one stage of an econ whole task 60 to 90 (project, as-of test, judge read) |
| **Total** | **about 135 to 185 min (2.3 to 3.1 h)**; with INT about 9.3 to 11 h |

Less than the structures' 4.2 to 4.6 hours because duplicates are gone and BN runs one unit a week once
placement shows the basics. Extra time, if wanted, goes first to CJ cases (as prepared), then RE batches (as the
pool allows), then a second BN unit while a class is below its bar; never to more drills past a cold pass or
more ledger items.

### 9f. Trial vs fixed
**Fixed** (8-week freeze, INT item 9): the shared layer; the four step lists; the mastery rule; A/B case files;
"no AI arithmetic before a cold pass" (BN); "he builds the chain, no diagram first" (ER); "no summary of a
source he is set to read" (RE); "hide the outcome until he commits" (CJ).
**Trial**: start order and dose; every threshold in 9c's trial column; the rapid round; the refutation step
(Brandts sizes unverified); the prediction log's value; the as-of test as a top exam; DiBello's triad as the
spine; Pakistani vs other cases.
**Change rule**: as INT: only trial items change, and only on the 7-day cold score.
