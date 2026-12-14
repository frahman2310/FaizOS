# Learning structure: economic reasoning

Written 2026-09-24. One skill: following a change (a rate hike, a tax, a currency fall, a price rise)
through a chain of cause and effect to incentives, behaviour, demand, industries and companies, with the
direction (the **sign**, + or −) of every link stated. Example: what did Pakistan's record 22% policy rate
do to Meezan Bank, cement makers, Indus Motor and the rupee?

Builds on `../econ-reasoning.md` (the research), `../adaptation-econ.md` (section 5 is the governing
rule), `../cognitive-development.md` (section 6), `../verification-2026-09-24.md` (overrides the research
where they disagree), `../teaching-structure-and-craft.md`, `../../postmortem.md` and
`../../structures/INTEGRATED.md` (wins on anything in the shared layer). Format follows
`../../structures/llm-behaviour.md`.

**Tags.** [M] measured in a study; [S] stated by an expert, course or institution; [R] self-report.
"His record" means `docs/learning-evidence.md` (codes A to E). Database records are quoted by ID; the
database is `Econ_Commercial_Intelligence_DB` (called "the DB" below).

---

## 1. What kind of learning this is, and what the econ experts add

**Kind.** Fixing wrong mental models, then predicting with the corrected ones. It is the same kind as the
AI track's LLM-behaviour skill (conceptual change, `llm-behaviour.md` section 1), with two differences.
First, the thing to be predicted is a **chain of several links**, not one behaviour, so a learner can be
right about the end and wrong about the middle. Second, the judge is **what actually happened** in a real
economy, which is noisier than a code run: an outcome can be right for the wrong reason.

His gap: he computes links well (about 88%, B10) but misses the sign of a link, which of two opposing
links wins, and what a number proves (E12: 0/3 open, 3/3 as two named options).

| Expert, finding | Tag | Source | What it changes here |
|---|---|---|---|
| Walstad and Allgood; TUCE norms: a full principles course moves students about 3 to 4 questions out of 30 | [M] | Goffe, cook.rfe.org/Misconceptions.pdf (via `../econ-reasoning.md` 1) | Explaining the right model is the approach that barely works. Every unit must make his model produce a prediction that can fail |
| Goffe: students' wrong beliefs are specific (median student thinks profit margins are about 30%) and "simply pointing them out is unlikely to eradicate them" | [M] survey n = 255; [S] | same | Wrong options in every two-option question are named misconceptions from the DB, not random wrong answers |
| Brandts et al., refutation text on rent control: beat ordinary teaching in the field (340 vs 272); tied a plain text in the lab; small slide back at 3 weeks; discussion helped it stick | [M] | *Journal of Economic Psychology* 2022, doi 10.1016/j.joep.2021.102461. **Effect sizes not re-verified** (`../verification-2026-09-24.md`) | A 4-line refutation of the misconception he actually picked, then he restates the chain; the item returns in the recall queue because it decays |
| Pavlov, Smirnova and Smirnova 2025: handed a finished causal diagram, correct answers fell from 12/15 to 10/15; building it themselves, 64% of +/− signs right first build, 83% later | [M] n = 15, very small | arxiv.org/pdf/2501.12639 | **He builds the chain and writes every sign himself. The AI never shows a diagram before his is written.** Their example (price raises revenue per unit, lowers volume) is sample unit 2 |
| Jägerskog et al.: students treat causation as one straight line, A causes B | [M] qualitative | ERIC EJ1231804, via Pavlov | Every chain must name **one link that pushes the other way** and **the condition** that decides which side wins |
| Maier and Simkins: ConcepTests with known errors as options; problems with extra data | [S], physics evidence | arxiv.org/pdf/0807.3534 | One irrelevant number per situation card |
| Crouch, Fagen, Callan and Mazur 2004: predicting first lifted correct outcomes (61% to 77%) but correct explanations only 22% to 30% | [M] | via `../../structures/llm-behaviour.md` | Direction and reason are scored separately; a right direction with a wrong chain is not a pass |
| ECB transmission chart; the DB's 100 bp chain (MOD-MACRO-MONETARY concept note 6) | [S] | ecb.europa.eu/mopo/intro/transmission; DB | These are the expert chains he is compared with, link by link, **after** he has built his |
| Marks, second-level thinking: a change moves prices only as far as it was not already expected | [S] | via `../econ-reasoning.md` 4 | One question at the judge level: "what was already expected?" |
| Mellers et al. 2014: forecaster training improved accuracy; a 2025 reanalysis says the effects largely disappear once other variables are controlled | [M], **disputed** | `../verification-2026-09-24.md` | Brier score (a standard measure of how good probability forecasts are: lower is better) is kept as a **measure**; no claim that a training module makes him more accurate |
| Walstad and Wagner: "negative learning" (right before, wrong after) is common and gain scores hide it | [M] | eric.ed.gov EJ1097337 | Every misconception is tracked item by item across sessions, not as one average |
| Dolar 2018: retry-until-right homework raised homework scores 4.2 points and cut exam scores about 2 points | [M] n = 504 | via `../teaching-structure-and-craft.md` 1.8 | No retrying the same question. A wrong answer earns a short explanation, then a **different** question |
| CORE: starting from a real puzzle and data gave 0.26 SD higher later marks | [M] quasi-experiment, n = 4,608 | via `../teaching-structure-and-craft.md` | Every unit opens with a dated real situation, not a definition |

**The gap this structure fills.** None of the courses reviewed (CORE, MRU, Khan, MIT 14.01, the CFA
macro module, FRED lessons) has the learner commit a **multi-link, signed** prediction and then score it,
link by link, against what really happened (`../econ-reasoning.md` 3). The prediction ledger in step 8
does this. It is new, so it is also untested (section 8).

---

## 2. The session: "Call, Chain, Check" (22 minutes)

One unit is one mechanism (a policy rate rise; a price rise against demand; a currency fall on an
importer). It fits the shared frame: steps 1 to 4 are **Commit**, step 5 is **Check**, steps 5 and 6 are
**Compare**, step 8 is **Close**. One step per message, 700 to 2,100 characters (B8, C25).

⚑ marks a step where his thinking could slip to the AI; the guard is in the last column.

| # | Min | Step | He produces, unaided, before the AI responds | The AI may | The AI may not | Source | ⚑ Guard |
|---|---|---|---|---|---|---|---|
| 0 | 0 | **Placement** (first unit of a mechanism only) | Answers 3 two-option sign questions on the mechanism, cold | Score them | Teach first | Kalyuga first-step test; he is a finance student (`../adaptation-econ.md` 4.1) | 3 of 3 with right reasons: skip the teaching step |
| 1 | 2 | **The situation** | Nothing; he reads | Give the dated, sourced numbers the decision-maker had, every term explained in its sentence, one irrelevant number, and one sentence on whose money changes | Use causal words ("this will squeeze…"), hint at a direction, or state an outcome | CORE puzzle-first; Maier and Simkins; C34 | ⚑ Card is checked before the session for causal words |
| 2 | 3 | **Your call** | For 3 or 4 targets: a direction from two named options, a confidence 0 to 100%, and one line of reason for the target he is least sure of | Log it and say nothing about it | React, rephrase, confirm half (B12, C11, C18) | ConcepTests; E12 (two options 3/3 vs open 0/3) | ⚑ AI's reply to step 2 is only the next step |
| — | +4 | **Teach, only if the mechanism is new** | Nothing until the last line, which he does | One worked example in the part template (problem, fix, tiny generic example, picture, both paths, questions), toy numbers labelled "illustrative"; stop one step short | Teach before step 2; use real company numbers in the toy | A12 80% vs A13 27%; B1; cognitive-development 6b step 1 | ⚑ The last calculation or sign is left for him |
| 3 | 5 | **Build the chain** | Arrows from the change to each target, a + or − on every link, **one link that pushes the other way**, and **the condition** that decides which side wins ("if deposits reprice slower than loans…") | Give data he asks for; ask only "what is the sign of that arrow?" or "what pushes the other way?"; the first time a direction step appears, offer two named options (E12) | Supply a link, a sign, a diagram, or the opposite channel | Pavlov (handed diagram hurt); Jägerskog; B3 paths | ⚑ **Highest-risk step.** No diagram exists in the AI's messages until his chain is written. A "just tell me" gets the stuck ladder, rung 1 first |
| 4 | 2 | **What happened last time** | A guess of the base rate (what usually followed similar past moves), with a number | Then show the history from prepared records | Show history before his guess | CHAMPS "C" (measure only, see verification) | Skipped when no prepared history exists (section 4 gap) |
| 5 | 4 | **Check and compare** | Nothing until the diff is shown; then he restates the corrected chain in his own words, one or two lines | Show the real outcome for each target, then the expert chain **as a diff against his**: which links matched, which sign was wrong, which channel he missed. If he picked a named misconception: 4-line refutation (the wrong idea; why it tempts; why it fails; the real number as evidence) | Present the expert chain as a fresh explanation; blur his chain into the expert's; accept "makes sense" as a restatement | Brandts; Loibl consolidation; Crouch 2004 | ⚑ Diff format is fixed; his restatement is required before step 6 |
| 6 | 3 | **Change one condition** | New direction (two options), then one line of reason, on the same mechanism with one fact changed (a new company or country) | Mark right or wrong with the reason; if wrong, a 2-line explanation, then a **different** twist | Let him retry the same twist | Salemi repeated application; Dolar | — |
| 7 | 2 | **What does this number prove?** | For one reported number from step 5: pick "proves X" or "does not prove X", then name the other cause that could explain it | Show the DB record's counterpoint after his answer | Show the counterpoint first | E12; bridge `counterpoint` field | Fades from two options to open once E12 passes cold |
| 8 | 1 | **Close** | The weakest link in today's chain; "next time I see X, I do Y"; and, once a week, one **live prediction**: a signed chain with probabilities on a real event not yet resolved | File the Close line into the recall queue; write the prediction to the ledger with its resolve date and data source | Write any of it | INTEGRATED Close; cognitive-development 6b step 7 | ⚑ Ledger rows are his words, unedited |

**Timing.** 22 minutes, or 26 when the teaching step runs. Placement out (step 0 at 3/3) makes it about
16 minutes.

**Scoring a chain** (steps 3 and 6, and every cold check). Each link scores 1 for the right sign. Plus 1
for a valid opposite link, plus 1 for the right deciding condition. A "fully correct" chain has every
sign right, the opposite link and the condition. Direction of the end target and the chain are reported
as two numbers, because they can differ (Crouch 2004).

**Stuck order** (unchanged from INTEGRATED item 4, with cognitive-development's rule that a rung is
served only after he has written something at the previous rung): his own earlier chain or numbers (D1,
15/17); two named options (D4, E12); one everyday picture (D2); then the answer with a reason per link,
followed by his one-line explain-back and a new-surface item due within days (D7: retained 1/3 without
it). Never a longer explanation (D6, 0/5). Pictures are checked against the mechanism: "the bank's current
accounts are a free loan from customers" is allowed; "money flows like water" is not, because it hides
the sign.

**AI-off.** Once a week, steps 2 and 3 of one unit are done with the AI off until both are written (6d).

---

## 3. Levels and the mastery bar

Levels follow the four-level ladder in `../curriculum-design.md` 3.2, sub-skill S7 (macro to company),
with the micro chains (price, cost, demand) added.

| Level | He can | Unaided observable test |
|---|---|---|
| **1 Aware** | State the first link and its sign for the core shocks: policy rate up, home currency down, oil up, a tax, a price rise, a wage rise | 12 two-option items, cold; each needs a one-line reason. Includes 6 DB misconceptions as distractors |
| **2 Explain** | Write the full chain from a change to a named company, with a sign on every link, one opposite link and the deciding condition | Given a new change and company, writes the chain on paper (S7 level 2: "the chain from a 100 bp rate hike to a named company's FCF, with a sign on each link") |
| **3 Apply** | Do the same when the concept is not named and directions are open (no options), and pick the company-specific fact that decides it | A new case with extra data: rank three companies by effect (for example, a 20% rupee fall across an importer, an exporter and a bank), with the deciding fact per company (S7 level 3) |
| **4 Judge** | Commit signed chains with probabilities to unresolved events, name the weakest link, say what was already expected, and be scored against what happened | Rank five companies under a scenario, then score against realised results (S7 level 4, e.g. FY23 Pakistan); ledger Brier score against a naive base-rate benchmark over at least 30 resolved items (trial threshold) |

**Mastery bar** (Khan-style, inside INTEGRATED's one mastery rule):
- **The bar:** a fully correct chain (every sign, the opposite link, the condition) on 2 different cases,
  in 2 sessions in a row. At level 1, 12 of 12 with reasons.
- **Cold recheck:** the same bar at 7 days on a new case, AI off.
- **Drop:** down one level after 2 sessions below the floor (bar minus 20 points) or after any wrong sign
  given with confidence 80% or more (the confident-error rule).
- **Per misconception:** each named misconception he has picked is tracked as its own item. It counts as
  fixed only when he rejects it on a new surface at the 7-day recheck and again at about 30 days, because
  refutation effects decay (Brandts) and negative learning happens (Walstad and Wagner).
- **Level 4** has no fixed bar yet (trial): there is no norm for how often an analyst gets a signed
  multi-link chain right.

---

## 4. Where the material comes from

### 4.1 Records per step

| Step | DB records and fields | Notes |
|---|---|---|
| 1 Situation | Modules' `Cases` sections, field "Setup" (MOD-MACRO-MONETARY, -INFLATION, -CYCLES, -INTL, -FISCAL, MOD-MICRO-CONSUMER, -PRODUCER, -PRICING, -MARKETS, MOD-FOUND-THINKING); `business_bridges.csv` fields `evidence`, `last_verified`; SBP Monetary Policy Statements linked in MOD-MACRO-MONETARY "Sources used" | "What happened" fields are **hidden** until step 5 |
| 2 Call (distractors) | `Common misconceptions` in 19 modules: **117 items**, each with a correction and evidence link | Each distractor quotes the misconception it stands for |
| Teach | MOD-FOUND-THINKING; `ECONOMIC_THINKING_TOOLKIT.md` (25 frameworks, each with formula and company examples) | Toy numbers only, labelled |
| 3 Chain (answer key) | MOD-MACRO-MONETARY concept note 6 (six links, each with a quantity and an assumption); `08_INDUSTRIES/MACRO_SENSITIVITY_MATRIX.md` (sign and strength per industry per macro variable) | The matrix is labelled INFERENCE by its author. It is shown as "one analyst's signs", and at level 3 he critiques it |
| 4 Base rate | `17_HISTORICAL_ECONOMIC_EVENTS` would be the source. **It is empty.** Until filled, only episodes already in module cases can be used | See 4.3 |
| 5 Check | Module cases "What happened"; bridges `evidence` (REPORTED figures); datasets DATASET-SBP-EASYDATA-001, DATASET-SBP-ECODATA-001, DATASET-PSX-DPS-001, DATASET-PBS-CPI-001, DATASET-SBP-BOP-001 | Outcomes pulled and dated before the session |
| 6 Twist | Bridges on the same `concept` in another company or country (e.g. rate rises: Meezan PK, JPMorgan US, Schwab US, SBI and Union Bank IN) | The 160 bridges include 35 Pakistani and 51 Indian |
| 7 Proves | Bridges `counterpoint` field (every record has one) | This field is the ready-made source for E12 drills |
| 8 Ledger | Resolve data from the datasets above | Resolve date and dataset written at logging time |

### 4.2 How numbers stay sourced and dated

- **No AI-invented numbers.** Every figure in a message is (a) quoted from a DB record with its ID, (b)
  CALCULATED from quoted figures with the arithmetic shown, or (c) a toy number labelled "illustrative".
  Postmortem cause 4.
- **Excluded as teaching facts:** the 39 bridges with `source_tier` 4 (Wikipedia) and status
  `draft_needs_primary_source`, until each is replaced with a filing (`../adaptation-econ.md` 4.2). Note
  that **all 160 bridges carry status `draft`** or `draft_needs_primary_source`; none has been promoted.
  So the working rule is: tier 1 (filing, regulator, central bank) usable directly; tier 3 (press, 56
  records) usable only after the source link has been reopened and the number matched, and replaced by the
  company's own filing when one exists.
- **Dated.** Every number carries its "as of" date. Current values (policy rate, CPI, reserves, PKR per
  USD) come from the shared dated fact sheet's econ section, not from memory.

### 4.3 Prepared and checked before each session

1. Situation card written from the records; checked for causal words and for the answer hidden in the
   question (B12).
2. Each source link in the card reopened; each number matched; tier and date noted.
3. The outcome for every target in step 2 pulled from a record or dataset. **A target with no sourced
   outcome is dropped from step 2**, never guessed.
4. The expert chain written out as a list of signed links, with its source, so step 5 can be a diff.
5. The misconception refutation drafted from the module's correction and evidence fields.
6. The twist and its answer taken from a second record.
7. CALCULATED figures computed by running a short script, not in the tutor's head (INTEGRATED item 8).

### 4.4 Missing in the DB

| Missing | Effect | Fix |
|---|---|---|
| `17_HISTORICAL_ECONOMIC_EVENTS` is empty | Step 4 has no base-rate library (e.g. what bank shares, cement despatches and PKR did after each SBP hike of 100 bp or more) | Build event records for SBP decisions since 2015 from SBP statements, PSX DPS and APCMA; until then step 4 runs only where a module case covers the episode |
| No cement despatch dataset in `15_DATASETS` (APCMA appears only through tier-3 press bridges) | Cement outcomes rest on press reports | Add APCMA monthly data as a dataset record |
| No outcome records for the 27 April 2026 SBP hike (only SBP's own statements up to 14 September 2026) | The newest Pakistani episode cannot yet be scored | Pull policy-period data for banks, cement, KSE-100 and PKR before it is used |
| `11_PAKISTAN_ECONOMY` empty; four micro modules have no `Cases` | Fewer Pakistani micro situations | Use their CCP bridges (tier 1) |
| No signed-chain answer keys except MONETARY concept note 6 | Each unit's key must be written and checked before use | Write keys once, store with the unit, reuse |
| No economics concept inventory | No before/after gain measure | Build the level-1 12-item check from the 117 misconceptions, then rewrite distractors from his wrong answers (Adams and Wieman, as in llm-behaviour) |

---

## 5. His weak spots and stuck patterns in this skill

| Code | Where it bites here | Handling |
|---|---|---|
| **E12** which way a number bends a decision; what a number proves | The heart of the skill: every link sign, and every "profit rose, so the policy worked" claim | Two named options for every sign until 2 cold passes at level 2, then open. Step 7 every unit, from bridge counterpoints |
| **E9** inverse relationships | PKR per USD rising means the rupee is falling; bond price vs yield; discount rate vs present value (P = D1/(r − g)) | Before any question: a two-row table (before, after) and one picture. Rate and currency items flagged as known traps in the recall queue, always with new numbers |
| **E11** difference from one side only | "How much did the spread gain?", margin change, the rupee's percentage fall | Every difference question asks for before, after, then before minus after (sample unit 1, message 5) |
| **E10, E3** slips and "per what" | Percent vs percentage points, basis points (1 bp = 0.01 point), lakh and crore; per quarter vs per year, 9 months vs full year | A units line in every worked example; every number carries unit and period |
| **E7**, cold why 0/4 (B10) | "Why" on a mechanism not yet taught | Placement check; teaching step first; the why comes only as one line attached to a direction he picked |
| Open investigation failed (C41 to C43) | "Analyse the effect of the hike" | Never asked. Every task has fixed targets, fixed options, fixed minutes and a sourced answer |

---

## 6. Two sample units, as he would see them

Figures come from the DB records named; CALCULATED ones were computed from them; toy numbers are labelled.

### Unit 1: the record 22% rate (Pakistan, 2022 to 2024)

**Message 1: the situation, then your call**

> **The situation.** The State Bank of Pakistan (SBP) sets the policy rate: the rate at which banks borrow
> from it overnight, which steers most other rates in the country. After a series of rises, the rate
> reached a record **22%**, effective 27 June 2023, and SBP held it there until 10 June 2024
> (MOD-MACRO-MONETARY, Case 1).
>
> Other facts at the time:
> - CPI inflation (how fast consumer prices rise) averaged **29.2%** in FY23 (July 2022 to June 2023) and
>   peaked at **38%** in May 2023 (MOD-MACRO-INFLATION, Case 2).
> - The rupee stood at **204.6 per US dollar** at the end of FY22 (same record).
> - Pakistan has had **26** IMF lending arrangements since 1958 (MOD-MACRO-INTL, Case 1).
>
> Whose money: bank shareholders, car and cement buyers, and anyone holding rupees.
>
> **Your call.** For each, pick one option and give a confidence from 0 to 100%:
> 1. Meezan Bank's net spread (what it earns on financing and investments minus what it pays depositors):
>    **up** or **down**?
> 2. Cement despatches (tonnes shipped by Pakistani cement makers): **up** or **down**?
> 3. Indus Motor (Toyota's Pakistani assembler), profit after tax: **up** or **down**?
> 4. The rupee against the dollar by end FY23: **stronger** or **weaker**?
>
> Then one line of reason for the one you are least sure of.

**Message 2: build the chain**

> Now the chain, for each target. Write it as arrows, and put + or − on every arrow. Example of the
> format only: *rate ↑ → (+) X → (−) Y*.
>
> For each chain, also write:
> - **one arrow that pushes the other way** (something that works against your answer);
> - **the condition** that decides which side wins, in the form "this holds if…".
>
> You can ask me for any number you want before you answer. I will not tell you whether an arrow is right
> until all four chains are written.

*(Tutor replies only with record data or "what is the sign of that arrow?")*

**Message 4: check and compare**

> What happened, target by target:
>
> | Target | Your call | Outcome | Record |
> |---|---|---|---|
> | Meezan net spread | (his) | **Up**: Rs64.08bn (9 months of 2023) to Rs76.85bn (9 months of 2024), +19.9% (CALCULATED). Net profit rose only about 1%, to Rs26.36bn | BRIDGE-POLICYRATE-MEEZAN-001 (press, tier 3) |
> | Cement despatches | (his) | **Down**: July to March FY23 −17.59% to 33.6m tonnes; March 2023 domestic −28.75% | BRIDGE-CONSTRUCTIONSLUMP-PKCEMENT-001 (tier 3) |
> | Indus Motor profit | (his) | **Down**: Oct to Dec 2022 quarter profit after tax −72% to Rs1.33bn; a gross loss of Rs491m against a Rs5.264bn gross profit a year earlier; but other income **+38%** to Rs3.454bn, from interest on its cash | BRIDGE-CASHYIELD-INDUSMOTOR-001 (tier 3) |
> | Rupee | (his) | **Weaker**: 204.6 to 286.1 per dollar by end FY23 | MOD-MACRO-INFLATION, Case 2 (SBP) |
>
> **Your chains against the expert chain** (MOD-MACRO-MONETARY concept note 6, links 2 and 4; the
> industry matrix gives banking +1, cement −2, autos −2 to higher rates, labelled INFERENCE):
> - Bank: rate ↑ → (+) loan and investment yields; rate ↑ → (+) deposit costs, but **less and later**
>   → spread ↑. *[Diff against his chain inserted here, link by link.]*
> - Indus Motor: the opposite arrow is rate ↑ → (+) interest earned on cash. Did you have it?
>
> **If you picked "stronger" for the rupee:**
> - *Wrong idea:* a higher policy rate always strengthens the currency.
> - *Why it tempts:* higher rates attract money into rupee assets (link 4 of the expert chain).
> - *Why it fails:* that holds only if investors' fear of the country is unchanged. In 2023 reserves
>   and financing were the story, so the risk premium swamped the rate.
> - *Evidence:* a 22% rate, and the rupee still fell to 286.1 (MOD-MACRO-MONETARY misconception 4).
>
> Now restate your rupee chain in one or two lines, with the arrow you were missing.

**Message 5: change one condition**

> Same kind of change, different bank. In 2022 and 2023 the US central bank raised rates sharply. Charles
> Schwab's clients moved their cash out of low-paying accounts into higher-yield products.
>
> 1. Schwab's net interest revenue in 2023: **up** or **down**? One line of reason.
> 2. It went from $10.682bn in 2022 to $9.427bn in 2023. Write **before**, **after**, then **before minus
>    after**.
>
> (Record: BRIDGE-CASHSORTING-SCHWAB-001, tier 3. Answer after you reply: down; 10.682 − 9.427 = $1.255bn.)

*(The bracketed answer line is the tutor's key, not shown to him.)*

**Message 6: what does this number prove?**

> Meezan's net spread rose about 20%, but its net profit rose about 1%.
>
> Pick one: this **proves** / **does not prove** that high rates did little for Meezan.
> Then name one other thing that could sit between the spread and the profit.
>
> Second item. The rupee went from 204.6 to 286.1 per dollar. Pick one: the rupee lost **39.8%** or
> **28.5%** of its value in dollars? Show the two-line working.

*(Key: does not prove; the record's counterpoint says higher taxes absorbed the spread gain and balance-sheet
growth drove part of it (INFERENCE in the record). Rupee: dollars per rupee fell by 1 − 204.6/286.1 = 28.5%;
39.8% is the rise in rupees per dollar (CALCULATED). This is the E9 trap.)*

**Message 7: close**

> Three lines:
> 1. The weakest link in your chains today.
> 2. "Next time I see ___, I do ___."
> 3. Live prediction for the ledger: on 27 April 2026 SBP raised the rate by 100 bp to 11.5% (SBP press
>    release, 27 April 2026, via MOD-MACRO-MONETARY Case 1). Write your signed chain for one Pakistani bank's
>    net spread and for cement despatches over the two quarters after, each with a probability. I will log
>    it with the data source and the date it resolves.

*(Resolution data for the April 2026 hike is not yet in the DB: [CHECK], to be pulled from bank filings
and APCMA before scoring.)*

### Unit 2: a price rise that cuts profit

**Message 1: the situation, then your call**

> **The situation (illustrative numbers).** A tea stall sells 100 cups a day at Rs50. Each cup costs Rs30
> in milk, tea and sugar. Rent and wages cost Rs1,000 a day whether it sells 1 cup or 200. The owner
> raises the price to Rs60. Customers can walk to the next stall.
>
> **Your call:** does the owner's daily profit go **up** or **down**? Confidence 0 to 100%. No reason
> needed yet.

**Message 2: the worked example** *(teaching step: first unit on this mechanism)*

> **The problem.** A higher price earns more per cup, but some customers leave. Which wins?
>
> **Before** (illustrative): 100 cups × (Rs50 − Rs30) = Rs2,000, minus Rs1,000 fixed = **Rs1,000** profit.
> **After**, if sales fall to 60 cups: 60 × (Rs60 − Rs30) = Rs1,800, minus Rs1,000 = **Rs800**.
>
> **Picture:** a seesaw. On one side, the extra Rs10 on every cup still sold. On the other, the Rs20
> margin lost on every cup no longer sold.
>
> **Both paths:**
> - If few customers leave, the extra Rs10 per cup wins and profit rises.
> - If many leave, the lost margin wins and profit falls.
>
> **Your last step:** at the new price, how many cups must it sell to earn exactly the old Rs1,000?
> And what is the word for how strongly sales respond to price?

*(Key: (Rs1,000 fixed + Rs1,000 target) / Rs30 margin per cup = 66.7, so about 67 cups; the word is
elasticity, given in the feedback as "the percentage change in sales divided by the percentage change in
price". Keys are computed by script before the session, section 4.3 item 7.)*

**Message 3: the real case, your chain**

> **Unilever, 2022.** Unilever (Dove, Knorr, Lipton) raised prices across its range after its own costs
> of materials, packaging and energy jumped. Underlying price growth was **+11.3%**, volume **−2.1%**, and
> underlying sales growth **+9.0%** (BRIDGE-PRICEPOWER-UNILEVER-001, from its SEC annual report, tier 1).
>
> 1. Gross margin (sales minus the direct cost of making the goods, as a share of sales): **up** or
>    **down**? Confidence 0 to 100%.
> 2. Your chain with signs: price ↑ → ?; price ↑ → volume → ?; input costs ↑ → ?
> 3. The condition that decides the margin, as "margin rises if…".

**Message 4: check and compare**

> **Outcome:** gross margin fell **210 bp** (2.1 percentage points), because net material inflation of
> **€4.3bn** was only partly covered by the price rises (same record).
>
> The expert chain (the record's business implication): cost ↑ → (+) price; price ↑ → (−) volume;
> margin falls if the cost rise per unit is larger than the price rise per unit. The seesaw now has a third
> weight: the cost that caused the price rise.
>
> **If you picked "up":**
> - *Wrong idea:* a firm that raises prices protects its profit.
> - *Why it tempts:* sales grew 9%.
> - *Why it fails:* sales are price × volume; margin is price minus cost. A price rise that trails the
>   cost rise still shrinks the margin, and the lost volume cuts it again.
> - *Evidence:* +11.3% price, −210 bp gross margin. The DB's MOD-MICRO-MARKETS misconception 1 makes the
>   same point from the other side: even a monopolist does not charge the highest price it can, because
>   past a point lost volume costs more than the higher margin earns.
>
> Restate your margin chain in one or two lines.

**Message 5: change one condition**

> Indus Motor, FY23 (July 2022 to June 2023). Car prices rose with the weaker rupee. Unit sales fell
> **58%** to 31,100, revenue fell **35%** to Rs177.71bn, profit fell **39%** to Rs9.66bn, and gross margin
> fell from **6.7%** to **4.5%** (BRIDGE-FXPASSTHROUGH-INDUSMOTOR-001, tier 3).
>
> Which link in your Unilever chain was much stronger here: the **price → volume** link or the
> **cost → margin** link? One line of reason.

**Message 6: what does this number prove?**

> Indus Motor's gross margin fell 2.2 percentage points (6.7% − 4.5%, CALCULATED).
>
> Pick one: this **proves** / **does not prove** that the weaker rupee cut Indus Motor's margin.
> Name the other cause inside the same numbers.

*(Key: does not prove. Counterpoint in the record: the margin fall mixes currency pass-through with the
loss of spreading fixed costs over far fewer cars (operating leverage), so the currency effect alone
cannot be separated from these figures. The volume link is the one from message 2's seesaw.)*

**Message 7: close**

> 1. Weakest link today.
> 2. "Next time I see a firm raise prices, I check ___ before calling its margin."
> 3. Ledger (weekly): pick one listed company that has announced a price rise; write price → volume and
>    cost → margin with signs and a probability for next quarter's gross margin direction.

---

## 7. What this structure does not do, and links

| Not done | Why |
|---|---|
| Hand him a causal diagram, a "transmission chart" or the sensitivity matrix before his chain | Pavlov: a handed-over diagram lowered scores; the governing rule (adaptation 5) |
| Open "analyse the effect of X" tasks | C41 to C43; every unit has fixed targets and a sourced answer |
| Classroom-style market games | No peers; the evidence is mixed and weaker learners lose when the debrief is squeezed (Eisenkopf and Sulser) |
| Retry until right | Dolar 2018 |
| Claim forecasting training improves him | Disputed (verification); only the scoring is used |
| Use an outcome as proof the reasoning was good | Outcomes also reward luck; step 5 compares with the expert chain as well as the result |

**Links.** Business numbers supplies the arithmetic (margin, before minus after, basis points); once he
passes it cold there, the AI may do it here. Reading evidence owns E12 in depth; step 7 is its short daily
dose. Business judgement uses these chains inside "guess the CEO's move" cases. With the AI track it shares
the one recall queue, confidence measure, stuck order, dashboard and 8-week freeze; the dated fact sheet
gains an econ section (policy rate, CPI, reserves, PKR per USD, each dated).

---

## 8. Evidence grades per step, and trials

| Step or choice | Grade | Basis |
|---|---|---|
| Situation card from real, dated records | Moderate | CORE [M]; C34 |
| Call with two named options and confidence | Strong for him, moderate in general | His E12 record (0/3 vs 3/3) [M]; ConcepTests (physics) [M] |
| Teaching step in the part template | Strong for him | A12 vs A13 [M] |
| He builds the signed chain; no diagram given | Weak to moderate | Pavlov n = 15 [M]; Jägerskog [M, qualitative]; generation effect generally |
| Opposite link and deciding condition required | Weak | Jägerskog's linear-causation finding; expert chains all name offsets [S] |
| Base-rate step | Weak for teaching; measure sound | Mellers disputed (verification) |
| Diff-style compare with refutation | Moderate | Brandts [M, sizes unverified]; refutation meta-analysis via llm-behaviour [M] |
| Change-one-condition twist, no retries | Moderate | Salemi [S]; Dolar [M] |
| "What does it prove" from counterpoints | Weak (no study); his record says needed | E12 [M, his record] |
| Prediction ledger scored against outcomes | Weak (nobody has tested this format) | The gap in section 1 |
| Mastery bar and 7-day cold recheck | Moderate | Khan [S]; mastery with delayed recheck (postmortem cause 5) [M] |

**Trials, reviewed after 8 weeks of data:**
- The 22-minute length and 4 targets per call.
- The opposite-link and condition scoring points.
- The ledger: one live prediction a week; whether scored chains predict his cold scores.
- Level 4 thresholds (Brier against base rate over 30 items).
- The confident-error cut-off of 80%.
- Pakistani vs US cases: first-try rates (`../adaptation-econ.md` 4.4).

---

## 9. Open questions for Faiz

1. The ledger needs outcomes that arrive weeks or months later. Is one live prediction a week about right,
   or do you want more (they are cheap to write, slow to score)?
2. Should the first units be Pakistani cases only (home ground, but mostly tier-3 press sources), or mix
   in US and Indian cases that rest on filings (tier 1)?
3. Building the event library (past SBP decisions and what followed) is the biggest missing piece. Should
   it be done before this skill starts, or should step 4 stay switched off until it exists?
4. At level 3 you critique the industry sensitivity matrix. Would you rather see its signs only after your
   own ranking, never before (the default here)?
