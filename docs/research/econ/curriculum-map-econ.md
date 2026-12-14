# The econ and business curriculum map: what is taught, in what order, to what level

Written 2026-09-24. Track goal (Faiz): "comprehensive, unmatchable business acumen". Governing rule (Faiz):
"I need this to support and develop my cognitive use and development, not outsource it to AI."

The econ counterpart of `../curricula/curriculum-map.md`. Postmortem cause 7 says the old curriculum was
invented, not derived, so every ordering choice below names its source:
- **EC**: `expert-curricula.md` (consensus stages 1 to 10, Part 3A; spines, 3C; gaps, 3D).
- **CD**: `curriculum-design.md` (triad §1, levels and unaided tests §3, AI-founder targets §4, the
  42-concept graph §6, DB map §7, build order §8).
- **VER**: `verification-2026-09-24.md`, which overrides the others: forecasting *training* is contested, so
  only the *measurement* is used; Damodaran's project design is confirmed; Halabi 2005 shows worked
  examples help novices only, so placement comes first.
- **AD**: `adaptation-econ.md`, what Faiz's record predicts.
- **DB**: `Econ & Finance Skill Development/Econ_Commercial_Intelligence_DB` v0.5, read and not edited.

No number here is a teaching fact: numbers are counts from these sources or starting bars labelled as such.

---

## 1. The integrating model: the operations–market–capital triad

### 1.1 What it is, and why it is the spine

Lia DiBello's NSF-funded study of repeat-success executives found one shared mental model with three
legs: **market** (demand, customers, pricing), **operations** (supply, costs, delivery, people) and
**capital** (finance, cost of capital, returns). What sets them apart is understanding "how a change in one
leg of the triad affects the other two legs", plus **cognitive agility**: revising their view when the data
change (CD §1.1; DOI 10.1093/oxfordhb/9780198795872.013.35).

It is the spine because it is the only source that describes the **end state** of acumen as one joined-up
model rather than a list of subjects (EC 4.11), and a list is how the old track failed (postmortem cause 7).
CD §1.2 finds the same structure in Charan, Cope and Berman and Knight, and orders it in four layers that
every unit builds toward: **mechanics** (how capital is recorded) → **the three legs** → **interplay and
environment** (a change traced across all legs and out to the macro economy) → **judgement under
uncertainty** (commit with a probability, then revise).

### 1.2 How the four skills feed the triad

| Skill | What it produces | Triad leg it mainly feeds | Sub-skills (CD §1.3) |
|---|---|---|---|
| **Economic reasoning** (ER) | Signed causal chains: change → incentive → behaviour → demand → industry → company | The **links between** legs, and environment → legs | S3, S6, S7, S11 |
| **Business numbers** (BN) | Statements, unit economics, costs, valuation, estimates | **Capital**, and the numbers inside market and operations | S1, S2, S4, S5, S8 |
| **Reading evidence** (RE) | What a number proves, which way a bias bends it, what is missing | Checks the **inputs** to all three legs | S1 (earnings quality), S9 (base rates), S10 |
| **Company and industry judgement** (CJ) | Decisions, forecasts, memos, scored against experts or outcomes | The **whole triad**, at layer 4 | S6, S9, S10, S11 |
| **Recall queue** (RQ) | Definitions, anchor numbers (dated), conversions such as lakh and crore or basis points | Keeps layer 1 fast | S8 anchors; E10 conversions (AD §2) |

### 1.3 The rule every unit follows (triad close)

Every unit ends with lines Faiz writes before any feedback (EC 3B.3): **"What does this do to the market
leg? To operations? To capital?"** At first each is two named options per link (his record: 0 of 3 open,
3 of 3 with two options, E12, AD §1), fading to open after two passes in a row. ER and CJ units add "What
would make me change this view?", the agility habit (CD §2.2).

---

## 2. The ordered map

### 2.1 How the order was derived

- **Phases** follow EC 3A's consensus stages 1 to 10, with stages 4 to 6 **in parallel with** stage 3
  ("That is what the schools do").
- **Inside phases**, the 42-concept graph (CD §6): no unit before its prerequisites.
- **One departure, forced by the graph**: cost of capital (C27) needs interest rates (C39), which needs only
  discounting (C05). So a short rates unit (3.0) moves ahead; the rest of macro stays after micro, as at
  INSEAD, IIM-A and LSE.
- **Targets** (Aware, Explain, Apply, Judge; CD §3) come from the AI-founder column (CD §4). Where EC 3A's
  general targets disagree, it is noted and the founder column wins, except where left to him (decision 3).
- **Status** (CD §6): **F** full module; **S** skeleton ("No concept notes, exercises, misconceptions or
  cases", CD §7.1); **T** toolkit or records; **X** missing. **S** and **X** units wait for §6's sourcing.

### 2.2 Phase 0: placement and the long-feedback logs (first week)

| # | Unit | Skill | Why here |
|---|---|---|---|
| 0.1 | Placement checks for every Phase 1 to 3 unit (§4) | all | Expertise reversal (AD §4.1; VER on Halabi); Stanford GSB places at three depths (EC 1.2); the DB sequence opens with a diagnostic |
| 0.2 | Open the forecast log (write-once, dated) | CJ, RE | "Start the forecast log in week one" (CD §8.1): feedback takes months |
| 0.3 | Seed the recall queue: glossary terms, units, lakh/crore and bps conversions, dated anchor numbers | RQ | AD §2 (E10, E3); the recall queue is shared with the AI track (AD §4.5) |

### 2.3 Phase 1: tools (consensus stage 1)

Order source: accounting and quantitative tools come first in HBS fall, INSEAD P1, LBS pre-term, IIM-A T1
and CFA L1. Damodaran lists accounting, statistics and present value as primers. BIWS teaches M1 to M3
before any model (EC 3A).

| # | Unit | Concepts (depends on) | Skill | Target | DB material (status) |
|---|---|---|---|---|---|
| 1.1 | Opportunity cost, marginal analysis, incentives | C01, C02 (C01), C03 (C01) | ER | Apply | MOD-FOUND-THINKING (F); Toolkit §1–3 (T); 5 bridges tagged FOUND-THINKING (T) |
| 1.2 | Percentages, growth, compounding, time value of money | C04, C05 (C04) | BN | Apply | MOD-FOUND-MATH (F) |
| 1.3 | Accounting equation, accruals, three-statement linkage | C19 (C04), C20 (C19), C21 (C19, C20) | BN, RE | **Judge** (CD §4 S1 = 4) | MOD-FIN-STATEMENTS §1–3, §7 (F); its worked linkage example is labelled ILLUSTRATIVE and may be used only as the generic example, never as a fact |
| 1.4 | Profit versus cash, free cash flow, earnings quality and red flags | C22 (C21), C23 (C21) | BN, RE | **Judge** | FIN-STATEMENTS §9–12, Satyam, Wirecard and Luckin cases, Microsoft FY2026 walk-through (F); FIN-CORPFIN §8 (F); Toolkit §21 (T) |
| 1.5 | Probability, expected value, base rates | C06 (C04) | RE, CJ | Apply (EC 3A: statistics and decisions = apply) | MOD-FOUND-STATS (F) |
| 1.6 | Estimation and number sense | C07 (C04) | BN | **Judge** (S8 = 4) | **X**: "No estimation or Fermi content anywhere" (CD §7.2) |
| 1.7 | Forecasting and calibration | C08 (C06) | CJ, RE | **Judge** (S9 = 4) | **X**: "Brier" is found in 0 files (CD §7.2). VER: teach the measurement, not the claim that training raises accuracy |

### 2.4 Phase 2: managerial microeconomics (consensus stage 2)

Order source: INSEAD P1 "Prices and Markets" comes before strategy, and micro comes before macro in INSEAD,
IIM-A and LSE (EC 3A). Six of nine programmes require it. Inside the phase the graph decides the order.
Pricing (C12) needs market structure (C35), which the DB also declares (MICRO-PRICING after
MICRO-MARKETS).

| # | Unit | Concepts (depends on) | Skill | Target | DB material (status) |
|---|---|---|---|---|---|
| 2.1 | Supply, demand, elasticity | C09 (C02), C10 (C09, C04) | ER | Apply | MOD-MICRO-CONSUMER, MOD-MICRO-MARKETS (F); Toolkit §4–6 (T) |
| 2.2 | Cost structure, operating leverage, scale and learning curves | C14 (C02), C15 (C14), C16 (C14) | BN, ER | Apply (S4 = 3, then 4 once he is hiring) | MOD-MICRO-PRODUCER (F); Toolkit §12, §22 (T); data_lab ex06, operating leverage from SEC data (T) |
| 2.3 | Market structure and concentration | C35 (C09, C14) | ER | Apply | MOD-MICRO-MARKETS (F) |
| 2.4 | Pricing as a management decision | C12 (C10, C35) | ER, CJ | **Judge** (S3 = 4; "AI pricing is usage-based and uncertain", CD §4) | MOD-MICRO-PRICING (F); 11 pricing bridges (T); BM-USAGE-BASED-001 card (T) |
| 2.5 | Game theory and competitor response | C36 (C35) | ER, CJ | Apply | MOD-MICRO-GAMETHEORY (F); 12 bridges (T) |
| 2.6 | Information and incentives: adverse selection, moral hazard, principal–agent | C03, deepened | ER | Apply | MOD-MICRO-INFO (F); Toolkit §9–11 (T) |

### 2.5 Phase 3: finance, valuation and business models (consensus stage 3)

Order source: time value of money before valuation, and valuation before corporate decisions. MIT 15.401
runs its parts in the order A to D; INSEAD puts Financial Markets and Valuation in P1 and Corporate
Financial Policy in P2; BIWS, WSP and CFA follow the same chain (EC 3A, "five sources"). Business models
come after pricing and statements (DB: BIZ-MODELS requires MICRO-PRICING and FIN-STATEMENTS; graph C25
depends on C12 and C21).

| # | Unit | Concepts (depends on) | Skill | Target | DB material (status) |
|---|---|---|---|---|---|
| 3.0 | Interest rates and monetary transmission (a short slice; revisited in 8.1) | C39 (C05) | ER | Apply | MOD-MACRO-MONETARY (F), the 100 bp transmission chain; 11 bridges (T) |
| 3.1 | Business model as equations | C25 (C12, C21) | BN, CJ | **Judge** (S2 = 4) | MOD-BIZ-MODELS (F); 30 BM cards with revenue and cost equations (T) |
| 3.2 | Unit economics: CAC, LTV, payback, cohorts | C26 (C25, C05) | BN | **Judge** | MOD-BIZ-UNITECON (F); SaaS, usage-based, freemium and marketplace cards (T) |
| 3.3 | Margin × turnover (DuPont), return on assets | C24 (C21) | BN | Apply | Partial: FIN-CORPFIN §6 (F); DuPont appears only in FIN-INSTITUTIONS; **X** for a DuPont note (CD §6) |
| 3.4 | Risk, return, cost of capital | C27 (C05, C06, C39) | BN | Apply | FIN-CORPFIN §3–4 (F); Toolkit §20 (T) |
| 3.5 | NPV, IRR, capital budgeting (with-versus-without) | C28 (C05, C22) | BN | Apply | FIN-CORPFIN §5 (F) |
| 3.6 | ROIC versus WACC, economic profit | C29 (C24, C27) | BN, CJ | Apply here; used at Judge in 7.3 and 9.1 | FIN-CORPFIN §6 (F); FIN-VALUATION §11 (F); Toolkit §19 (T) |
| 3.7 | Capital structure, financing, dilution and runway | C32 (C27) | BN, CJ | Apply (S5 = 3: "fund-raising, dilution, runway") | FIN-CORPFIN §1–2 (F); Toolkit §23 (T). Venture financing for a founder (rounds, runway) is only in skeletons and resource lists: **partial** |
| 3.8 | DCF and multiples | C30 (C22, C27, C28), C31 (C30) | BN, CJ | Apply (founder column); the Damodaran project (§5.4) is the one Judge-level use | MOD-FIN-VALUATION §1–6 (F) |
| 3.9 | LBO and deal maths | C33 (C30, C32) | BN | Explain ("LBO and merger models are rarely needed", CD §4) | FIN-VALUATION §7–10 (F) |

**Disagreement on valuation depth**: EC 3A says Judge for Faiz; CD §4 says Apply for an AI founder ("4 is
not needed early"). This map uses Apply, with the Damodaran project as the Judge exercise (decision 3).

### 2.6 Phases 4 to 6: customer, operations and people (consensus stages 4–6, parallel with Phase 3)

Order source: "Stages 4-6 run in parallel with stage 3" (EC 3A), because marketing, operations, OB and
finance run side by side at HBS, LBS, INSEAD and IIM-A and "No school puts one function strictly before
another". Kaufman and YC put the customer first (EC 4.7, 5.1), which is why customer units open this
block. **Most of this block is missing from the DB.** EC Part 3D lists sales, marketing, operations,
negotiation, communication and management accounting as the topics economics-heavy databases miss.

| # | Unit | Concepts (depends on) | Skill | Target | DB material (status) |
|---|---|---|---|---|---|
| 4.1 | Customer, segment, willingness to pay, customer discovery | C11 (C10) | CJ | **Judge** (S3 = 4) | Partial in MOD-CI-MARKET (S); "customer discovery" is found in 0 module files: **X** |
| 4.2 | Market sizing, two ways, reconciled | C13 (C07, C11) | BN, CJ | **Judge** | MOD-CI-MARKET (S); market-size rows in 40 industry profiles (T; several read "not sourced" or ESTIMATE, so they are inputs, not facts) |
| 4.3 | Sales and go-to-market | after 4.1 | CJ | **Judge** (EC 3A: "marketing and sales … judge") | **X**: 0 of 9 programmes have a sales core course (EC 3A); "go-to-market" is found in 0 module files. Sources to use: Personal MBA sales chapter, YC users and growth (EC 4.7, 5.1) |
| 5.1 | Capacity, bottlenecks, inventory | C17 (C14) | BN, CJ | Apply | MOD-BIZ-OPERATIONS (**S, 0 core resources**) |
| 5.2 | Working capital and the cash conversion cycle | C18 (C17, C21) | BN | Apply | FIN-STATEMENTS §7, FIN-CORPFIN §9 (F); BIZ-OPERATIONS (S) |
| 5.3 | Management accounting: budgets, variances, contribution by product, cost-based pricing | after 2.2, 1.3 | BN | Apply | **X**: "management accounting" and "variance analysis" are found in 0 files (CD §7.3). Expert models: INSEAD Managerial Accounting, IIM-A Costing and Control, HBS FRC (EC 3D.7) |
| 6.1 | People and organisation: hiring, incentive design, structure | C03 applied | CJ | Apply, then Judge once he is hiring (CD §4) | **X**: FOUND-THINKING's Wells Fargo case is the only case (CD §7.3) |
| 6.2 | Negotiation | after 2.5 | CJ | Apply (EC 3A) | **X** except in resource lists; expert models: INSEAD OB1, HBSO module (EC 3D.5) |
| 6.3 | Memo and recommendation writing | runs through every CJ unit from here on | CJ, RE | **Judge** (S10 = 4) | **X** for a rubric (CD §7.3). Model: ACCA SBL professional skills (communication, commercial acumen, analysis, scepticism, evaluation; EC 2.3) |

### 2.7 Phase 7: strategy (consensus stage 7)

Order source: strategy comes after micro and the functions (INSEAD) and after governance (ACCA) (EC 3A).
Inside the phase the graph gives C37 → C38 → C41. The DB agrees: BIZ-STRATEGY after MICRO-IO, and BIZ-MOAT
after BIZ-STRATEGY and FIN-CORPFIN.

| # | Unit | Concepts (depends on) | Skill | Target | DB material (status) |
|---|---|---|---|---|---|
| 7.1 | Industry analysis: five forces, value chain, profit pools | C37 (C35) | ER, CJ | **Judge** (S6 = 4) | MOD-BIZ-STRATEGY (**S**); MOD-MICRO-IO (F); 40 industry profiles (T); MOD-RW-INDUSTRIES (S) |
| 7.2 | Platforms, aggregators, network effects | part of C38 (C16, C36) | ER, CJ | **Judge** (the layer EC 4.9 calls "most relevant to an AI founder") | MICRO-IO (F); Toolkit §13–14 (T); BM-AGGREGATOR-001, BM-PLATFORM-ECOSYSTEM-001 cards (T); Stratechery concepts (outside) |
| 7.3 | Moats: scale, network effects, switching costs, brand | C38 (C16, C36, C37, C29) | CJ | **Judge** | MOD-BIZ-MOAT (**S**); Toolkit §13, §14, §25 (T) |
| 7.4 | Strategy diagnosis and the key assumption | C41 (C26, C37, C38) | CJ | **Judge** | BIZ-STRATEGY mastery task (S) |

### 2.8 Phase 8: macro and the environment (consensus stage 8)

Order source: macro comes after micro (INSEAD P3, IIM-A T2, LSE), and IMF FPP Part 1 slots into Spine A's
third period (EC 3C). The DB's own sequence runs monetary → institutions → crises → international (DB map,
step 4).

| # | Unit | Concepts (depends on) | Skill | Target | DB material (status) |
|---|---|---|---|---|---|
| 8.1 | Inflation, FX, macro-to-company translation | C40 (C39) | ER | Apply (S7 = 3) | MOD-MACRO-INFLATION, MOD-MACRO-INTL (F); UNIVERSAL_COMPANY_ANALYSIS Parts 3–4 (T); MACRO_SENSITIVITY_MATRIX (T) |
| 8.2 | Banks and the financial system (how Pakistani banks earn) | after 3.0 | ER, BN | Apply | MOD-FIN-INSTITUTIONS (F); BM-BANK-001 card (T); MOD-MACRO-FINCRISES (F) |
| 8.3 | Pakistan: balance-of-payments cycles, IMF programmes, rates and the rupee | after 8.1 | ER, RE | Apply (EC 3A: "macro for Pakistan: apply") | MOD-RW-PAKISTAN (**S**); `11_PAKISTAN_ECONOMY` is **empty**; MOD-MACRO-DEVELOPMENT (F); IMF FPP Part 1 (free audit, outside) |
| 8.4 | India's business economy (UPI and who won) | after 8.1 | ER | Explain | MOD-RW-INDIA (S); 51 India bridges (T) |
| 8.5 | Business and government: regulation, tax, non-market strategy | after 2.6 | ER, CJ | Explain | MOD-MICRO-FAILURE (F); regulation rows in industry profiles (T); Pakistan and India business tax basics **X** (CD §7.3.8) |
| 8.6 | Cycles, fiscal, labour, growth | on demand | ER | Explain | MACRO-CYCLES, FISCAL, LABOR, GROWTH (F) |

### 2.9 Phase 9: capital allocation and judgement (consensus stage 9)

Order source: no programme teaches it by name. The practitioners do (Berkshire, Mauboussin, Damodaran),
and it "Needs stages 1-3 and 7" (EC 3A). The graph gives C34 ← C29, C38, C03. DiBello reports that
capital-allocation expertise transfers best across industries (CD §2.2).

| # | Unit | Concepts (depends on) | Skill | Target | DB material (status) |
|---|---|---|---|---|---|
| 9.1 | Capital allocation: scoring a management's record | C34 (C29, C38, C03) | CJ, BN | **Judge** | MOD-BIZ-CAPALLOC (**S**); Toolkit §18 (T); exercise EX-09 (T); Berkshire letters (outside) |
| 9.2 | Read the price: expectations built into a share price | C30, C38 | CJ, BN | Apply | Mauboussin's ten free tutorials (outside, EC 4.6) |
| 9.3 | Updating: disclosure-sequence exercises (see years 1 to 3, predict years 4 and 5) | C08, C41 | CJ | **Judge** (S11 = 4) | **X**: "No triad-interaction exercises, no disclosure-sequence exercises" (CD §7.2) |

### 2.10 Phase 10: integration (consensus stage 10)

Order source: integration comes last in every programme that states an order: HBS spring, INSEAD P3, the
HBSO capstone, the LUMS consultancy project, CFA L3, ACCA SBL (EC 3A).

| # | Unit | Concepts (depends on) | Skill | Target | DB material (status) |
|---|---|---|---|---|---|
| 10.1 | Company analysis and memo: the 35-question as-of test | C42 (C41, C30, C40, C08) | all four | **Judge** | MOD-CI-COMPANY (**S**); UNIVERSAL_COMPANY_ANALYSIS Part 2 (T); COMPANY_EXERCISE_TEMPLATE (T); company profiles **0 of 200** |
| 10.2 | Entrepreneurship: pre-mortem, hypothesis, test and kill criterion | after 3.2, 4.1 | CJ | **Judge** | MOD-BIZ-ENTREPRENEURSHIP (**S**). VER confirms Camuffo et al.: cite the replication's effect (more idea termination, fewer pivots), not revenue |
| 10.3 | Gaps and opportunity design | after 4.2, 8.5 | CJ | **Judge** | MOD-CI-GAPS (**S, 0 resources**), MOD-CI-OPPORTUNITY (S); 196 gap seeds, **unverified** |
| 10.4 | Governance, ethics and the purpose of the firm | after 2.6 | CJ | Explain | Mentioned in 16 files; no module: **partial**. Required in 8 of 9 programmes (EC 3A) |

**Held at Explain or below** (EC 3A): law, derivatives and portfolio theory (MOD-FIN-MARKETS, F) at
Explain; CAIA and FRM at Aware. Econometrics (MOD-DATA-ECONOMETRICS, S) is used at Explain inside Reading
evidence ("is this coefficient causal?"), as the DB puts it "before any claim about causes".

### 2.11 The prerequisite chains that decide the order (CD §6)

- opportunity cost → marginal → supply and demand → elasticity → pricing: 1.1 → 2.1 → 2.4
- accounting equation → statements → cash → valuation: 1.3 → 1.4 → 3.8
- rates → discounting → cost of capital → DCF: 1.2 and 3.0 → 3.4 → 3.8
- supply and demand → structure → industry → moats: 2.1 → 2.3 → 7.1 → 7.3
- probability → forecasting → company memo: 1.5 → 1.7 → 10.1

The DB graph has "no CONCEPT nodes at all" (CD §6); build step 6 adds them.

---

## 3. The three spines and how they interleave

### 3.1 The spines (EC Part 3C)

**Spine B, Damodaran's Corporate Finance and Valuation: the backbone, from week one** ("B is the backbone
because it builds on his degree", EC 3C). It covers Phases 1 and 3 and unit 9.1. From his spring 2025
documents (VER): weekly challenges with posted solutions (firm vs equity value, fundamental growth,
terminal value, consistency in multiples); quizzes without laptops, work shown; the project, narrative
first, with a midway DCF draft "reviewed and returned with comments, not graded". His posted solutions are
the expert answer Faiz compares against after his attempt: the attempt-then-compare pair the old system
never had (postmortem cause 3).

**Spine A, the MBA core as a case method: weekly, alongside B.** INSEAD's three periods set the order; HBS
supplies function and integration courses; IIM-A adds costing, written analysis and the local environment.
Each case: he writes a one-page decision memo with numbers, the tutor cold-calls and argues the other side,
he revises, the memo is graded on the ACCA-style rubric. Guard from his record (AD §3): open investigation
failed twice (C40 to C43), so the first cases are "guess the CEO's move" with two to four named options,
dated context and no outcome.

**Spine C, founder and operator track: starts once Phases 1 to 3 reach Apply** (EC 3C's condition). YC
Startup School is the build sequence; *The Personal MBA* order covers the units the MBAs leave thin (4.1 to
4.3, 5.3, 6.x); work is a weekly written update, logged customer and sales conversations and a monthly
triad review. It needs a real venture or customer problem (decision 5).

### 3.2 Which spine runs when

| Period | Phases | Spine B (backbone) | Spine A (weekly case) | Spine C | Always on |
|---|---|---|---|---|---|
| Opening | 0, 1 | Primers: accounting, statistics, present value; how to read a 10-K | "Guess the move" cases on statements and pricing (named options) | not yet | Forecast log, recall queue, estimation drills |
| Core | 2, 3 with 4–6 | Corporate finance sessions, then valuation; Valuation 1 (a Pakistani or Indian firm) | INSEAD P1 → P2 order: prices and markets, strategy, customer, operations, managerial accounting | Starts when 1.x to 3.x pass at Apply | Same |
| Judgement | 7, 8, 9 | Valuation 2 and 3; Mauboussin "read the price" | Strategy and moats cases; INSEAD P3 macro with IMF FPP Part 1 and Pakistan cases | Weekly update; monthly triad review | Disclosure-sequence exercises begin (9.3) |
| Integration | 10 | Final valuation, the top exam (§5.4) | 35-question as-of tests (§5.3) | Pre-mortem and kill criterion on his own idea | Forecast log scored |

### 3.3 How they interleave inside a week

Interleaved, not blocked (postmortem cause 6: 74% vs 42% a month later, Rohrer 2015). Consumption
sources (MRU, Acquired, Berkshire letters) are "input to a task, not the task" (EC 3B.1). Units are 20 to
25 minutes as in the AI track; the number a week is decision 2.

| Slot | Content |
|---|---|
| Daily, 3 min | Recall queue (shared with the AI track) plus one estimation item |
| Unit type 1 | Spine B: the current Business-numbers unit, or the Damodaran weekly challenge (attempt, then his posted solution) |
| Unit type 2 | Economic reasoning: one causal chain with a sign on every link (two named options per link at first) |
| Unit type 3 | Spine A: one case memo, written unaided, then cold call and rubric |
| Unit type 4 | Reading evidence: one real filing extract; label each claim OBSERVED, REPORTED, ESTIMATE or INFERENCE; list explanations for an odd number, then rule them out (VER on Plumlee et al.) |
| Weekly | Dated forecasts into the log (the S9 bar needs 100 or more, CD §3.2) |
| Monthly | One tool-free session re-testing S1, S8 and S9. A falling score sends him back a level (CD §5) |

---

## 4. Placement: what a finance student likely knows, and the rapid check

### 4.1 What to expect

The DB's sequence, written for "a second year finance undergraduate", says the degree "already covers much
of L1 and L2 in micro, macro and corporate finance": "attempt the mastery task first and only study the
module if you fail it". But a full principles course lifts students from about 9 to 13 of 30 on TUCE (CD
§2.1), and misconceptions survive courses (Goffe, `econ-reasoning.md` §1). So "likely known" means **test
first**, never skip untested.

### 4.2 The check

Kalyuga's rapid first-step test (a new problem, first step only; 3.2 to 4.9 times faster, correlation up
to .92, postmortem §6). Rules as in the AI track: right step with the right reason twice → skip the worked
example; then the DB's L3 mastery task unaided as the exit check; pass → the unit becomes recall items,
rechecked cold at 7 days. A confidence rating comes first, because self-ratings track learning only when
practised with feedback (r = .29 vs .51, `../curricula/curriculum-design.md`).

| Unit | Likely known as a finance student? (INFERENCE, to test) | Rapid first-step item | Exit check (DB L3 mastery task unless noted) |
|---|---|---|---|
| 1.1 Economic thinking | Likely at L1–L2; threshold concepts often held naively (`econ-reasoning.md` §1) | "A firm owns a warehouse outright. What is the cost of using it for a new product line?" First step only | FOUND-THINKING: name the opportunity cost, marginal comparison and each party's incentive for an unfamiliar decision |
| 1.2 TVM | Likely | Set up (not solve) a PV of an uneven cash-flow stream | FOUND-MATH: PV by hand, plus profit-maximising output from a cost function |
| 1.3 Statements | Likely mechanics; linkage less sure | First line affected by an inventory purchase on credit | CD §3.2 S1 Explain: trace a purchase and its sale through all three statements on paper |
| 1.4 Cash and quality | Partly | "Receivables grew faster than sales. First question to ask?" | FIN-STATEMENTS: an annual report cold, three-statement summary plus five red or green flags, 60 minutes |
| 1.5 Probability | Likely | Turn a percentage claim into counts out of 1,000 (VER: Sedlmeier and Gigerenzer) | FOUND-STATS: interpret a regression and say whether the coefficient is causal |
| 1.6 Estimation | Unlikely (X in the DB) | First decomposition of a Fermi question | No placement; starting bar CD §3.2 S8 (within 2× on 80% of items, an INFERENCE target) |
| 1.7 Forecasting | Unlikely | Name a reference class for a stated forecast | No placement: the log starts in Phase 0 |
| 2.1–2.3 Micro | Likely at L1–L2 | Sign of a demand shift, with two options | MICRO-MARKETS: classify five industries by structure with concentration data and predict their margin ranking |
| 2.4 Pricing | Partly (elasticity yes, pricing decisions less so) | Name the mechanism behind one two-part tariff | MICRO-PRICING: reverse-engineer three companies' pricing |
| 2.5–2.6 Games, information | Partly | Set up a two-firm payoff table | MICRO-GAMETHEORY and MICRO-INFO mastery tasks |
| 3.0 Rates | Likely in outline | First link from a 100 bp policy hike to bank margins | MACRO-MONETARY: trace a 100 bp change for a named economy |
| 3.1–3.2 Models, unit economics | Unlikely (the DB map calls this under-taught in a BSc Finance) | Write the revenue equation's first term for a marketplace | BIZ-MODELS and BIZ-UNITECON mastery tasks |
| 3.4–3.7 Corporate finance | Likely at L1–L2 | First step of a WACC estimate from a filing | FIN-CORPFIN: WACC and ROIC from filings; creates value or not |
| 3.8–3.9 Valuation | Partly | First line of an FCFF build | FIN-VALUATION: DCF and LBO from filings, every assumption defended |
| 4.x–6.x, 7.x, 9.x, 10.x | Unlikely, and mostly S or X in the DB | Placement item written once the unit is sourced | Skeleton mastery tasks (listed in each module file) |
| 8.x Macro | Likely at L1–L2 | First line of a BoP table reading | MACRO-INTL; RW-PAKISTAN mastery task once sourced |

Worked examples are reserved for units he fails (VER on Halabi).

---

## 5. Milestones and the top exam

### 5.1 Rules shared by every milestone

- **Unaided and time-stamped**: paper, the source document, a basic calculator; no AI or templates until
  committed; "The score is the unaided artefact" (CD §3.1). Bastani et al.: GPT-4 access left students 17%
  lower once removed (VER, confirmed).
- **Mastery bar**: 90% on unit checks, a 7-day cold recheck and a transfer item on an unseen company
  (postmortem §5.6; Kulik: the 91 to 100% bar gave 0.64 SD, the largest).
- **Capstones**: 100-point rubric, pass 70, as in the AI track; for written work 20 points go to ACCA
  SBL's professional skills (EC 2.3).
- **Luck**: a single company outcome never passes or fails him; judgement is scored on process against
  expert reasoning, and forecasts are pooled (Mauboussin, AD §4.3).
- **Keys** come from named outside sources (Damodaran's solutions, filings, what the company did); the AI
  does not author keys (AD §5).

### 5.2 Milestone ladder

| Milestone | After | Test (unaided) | Pass bar |
|---|---|---|---|
| M1 Mechanics | Phase 1 | FIN-STATEMENTS mastery task on an annual report he has not seen, plus CD S1 Explain linkage on paper | 90% of linkage items; the report task on the 100-point rubric, pass 70; 7-day cold recheck |
| M2 Micro | Phase 2 | MICRO-MARKETS and MICRO-PRICING mastery tasks; one pricing recommendation with a predicted volume response and a probability range (CD S3 Judge) | Rubric pass 70; the forecast goes into the log (not pass or fail) |
| M3 Numbers core | Phase 3 | FIN-CORPFIN task (WACC and ROIC from filings); BIZ-UNITECON task; a Damodaran-style no-laptop quiz with work shown | 90% on quiz items, partial credit for shown work (VER: Damodaran grades this way); rubric pass 70 on the tasks |
| M4 Strategy | Phase 7 | BIZ-STRATEGY one-page diagnosis naming the key assumption; BIZ-MOAT test against ROIC history | Rubric pass 70, 20 points on ACCA skills |
| M5 Macro | Phase 8 | CD S7 Judge: rank five companies by expected impact of a stated macro scenario, scored against realised results (for example Pakistan FY23) | Rubric on the chains; rank correlation logged, not a bar (luck) |
| M6 Capital allocation | Phase 9 | BIZ-CAPALLOC: score a management's ten-year record with numbers | Rubric pass 70 |
| **Top exam 1** | Phase 10 | 35-question as-of company test (§5.3) | §5.3 |
| **Top exam 2** | Spine B end | Damodaran-style valuation project (§5.4) | §5.4 |

### 5.3 Top exam 1: the as-of 35-question company test with dated forecasts

**Design** (CD §7.4, DiBello's FutureView Profiler in the DB's own format):
1. A company and a **past as-of date**; only filings published before it. No outcome, later news or
   consensus (seeing consensus first anchors the forecast, CD §5).
2. All 35 questions (UNIVERSAL_COMPANY_ANALYSIS Part 2), each with an evidence label and source, or marked
   HYPOTHESIS with the evidence that would confirm or kill it, as the framework requires.
3. **Three dated probability forecasts**: revenue growth band, margin direction, one strategic event.
4. The verdicts (questions 34 and 35) as a one-page memo ending with the triad close.
5. Then the reveal, compared section by section with the profile and what happened.

**Scoring**:
- **35 answers** against a key built from the dated filings: pass at 90% sourced and right or correctly
  hedged (the mastery bar; *a starting bar, recalibrated after his first two attempts*).
- **Memo**: rubric, pass 70.
- **Forecasts** go to the log, not pass or fail on one company. The log's bar is CD S9 Judge: Brier below a
  naive base-rate benchmark over 100+ forecasts, calibration inside ±10 points per bin (CD's starting
  targets).
- **Transfer**: passed only when repeated cold on a second company from another industry and country.

**Companies**: Pakistan and India first (CD §8.4; AD §4.4, to test), then at least one AI company.
**Blocked by**: 0 of 200 profiles, no Pakistani company universe (`11_PAKISTAN_ECONOMY` is empty), no
as-of case built.

### 5.4 Top exam 2: the Damodaran-style valuation project

**Design** (VER, Damodaran's spring 2025 documents): (1) a one-page **narrative first**, before any
number; (2) the narrative tied to growth, margins, reinvestment and risk; (3) a DCF by hand from the
filings, the **midway draft reviewed with comments, not graded**; (4) comparables, then a sector regression
where data allow; (5) the report: value against price, the weakest assumption, what would change his mind.
Weekly challenges and no-laptop quizzes run alongside.

**Required mix** (VER's adaptation of Damodaran's group rule): over the track he values four companies,
one per slot: (a) **negative earnings**, (b) **high growth**, (c) **Pakistani or Indian, in its local
listing**, (d) **a service firm**; at least one is an AI company. Each must be public with filings, so
private SV 100 firms (Anthropic, OpenAI) cannot fill a slot. Candidates: SV 100 public pool (64), India 100
listed pool (76), PSX. Systems Limited is one PSX service candidate; its DB bridges are Tier 3, so figures
come from its annual report. **The picks are his (decision 4).** Three valuations are practice; the
fourth, fully unaided, is the exam.

**Pass bar**: rubric, pass 70, weighted like Damodaran's report (narrative and its consistency with the
numbers, DCF, relative valuation, defended conclusion; 20 points ACCA skills). Hard fails: an unsourced
number; a narrative time-stamped after the numbers; AI drafting before commit. Accuracy against the later
price is **not** scored (luck); the value and key assumption go to the forecast log, revisited a year later
(CD S5 Judge).

---

## 6. Content-preparation plan

### 6.1 The quality rule for teaching facts

A DB record becomes a teaching fact only if all four hold:
1. It has a source URL or a filing ID.
2. It has a verification date, and the fact is shown with that date.
3. It carries an evidence label (OBSERVED, REPORTED, ESTIMATE with the estimator named, and so on). FORECAST
   and ASSUMPTION are shown as such, never as facts.
4. Its source is **not Tier 4** and its status is **not** `draft_needs_primary_source` (AD §4.2).

What it removes today: 39 of the 160 bridges are Tier 4 and `draft_needs_primary_source` (15 India, 12
US, 1 Pakistan) and are excluded until a filing replaces the source; the other 121 are Tier 1 (65) or Tier
3 (56, usable only with their label). Industry market-size fields reading "not sourced" or INFERENCE (for
example FMCG, Media, EdTech) are estimation targets, never facts. ILLUSTRATIVE worked examples (for example
FIN-STATEMENTS §2) may serve as the "tiny generic example" (AD §1), never as real numbers. The AI only cuts
rungs from a named expert example (postmortem cause 4).

### 6.2 Build order, and what each gap blocks

Order: CD §8 (the econ file's build order is §8, not §10), plus two added items for gaps CD lists in §7.3
that block the top exams.

| Order | Build | Blocks | Source to use (from EC and CD) | Starts |
|---|---|---|---|---|
| 1 | **Estimation question bank; forecast log and Brier scoring** | 1.6, 1.7, 9.3, the forecast half of both top exams | Market-sizing and paper-LBO formats (CD §2.1); Mellers et al. for the scoring method; Mauboussin's Base Rate Book for reference classes (`business-judgement.md`) | Phase 0 |
| 2 | **BIZ-STRATEGY → BIZ-MOAT → BIZ-CAPALLOC → BIZ-OPERATIONS**: concept notes, exercises, misconceptions, cases | 7.1, 7.3, 7.4, 9.1, 5.1; milestones M4, M6 | Toolkit §12–25, the 40 industry profiles and MICRO-IO already hold raw content (CD §8.2); BIZ-OPERATIONS has 0 core resources, so it needs resources found first (HBS TOM, INSEAD Process and Operations) | Before Phase 7; BIZ-OPERATIONS before 5.1 |
| 3 | **FIN and BIZ bridges** (company examples for statements, unit economics, capital) | Real-company second examples in 1.3, 1.4, 3.1–3.8 | Filings via SEC XBRL (data_lab loaders), Indian and PSX annual reports | During Phase 1 |
| 4 | **CI-COMPANY as-of cases**: 5 to 10, Pakistan and India first, profiler format | 10.1, 9.3, top exam 1 | PROFILE_SPEC (five years of filings); the 10-exercise template | Before Phase 9 |
| 5 | **New modules**: go-to-market and customer discovery; management accounting; people and organisation | 4.1, 4.3, 5.3, 6.1 and Spine C | Personal MBA, YC Startup School, Startup Garage (customer and sales); INSEAD Managerial Accounting, IIM-A Costing and Control (management accounting); HBS LEAD, *The Hard Thing About Hard Things* (people) | Before Phase 4–6 units are reached |
| 6 | **CONCEPT nodes and PREREQUISITE edges** (the 42 in CD §6) | Concept-level scheduling and placement inference | CD §6 table, added as new nodes without editing modules | Any time; needed before placement is automated |
| 7 (added) | **Pakistan layer**: a PSX company list and a filled `11_PAKISTAN_ECONOMY` (SBP, PBS and IMF documents, dated) | 8.3, the Pakistani valuation slot, Pakistani as-of cases | SBP and PBS releases, IMF programme documents, PSX filings; LUMS cases if obtained (EC 6.3) | Before Phase 8 and valuation slot (c) |
| 8 (added) | **Memo rubric, negotiation unit, DuPont note, venture-financing note, business tax basics** | 6.2, 6.3, 3.3, 3.7, 8.5 | ACCA SBL skills (rubric); INSEAD OB1 and the HBSO negotiation module; CFA FSA (DuPont); YC library (financing) | The rubric before the first Spine A memo; the rest before their units |

**What must be sourced before it is taught** (the eight missing topics in the brief):

| Missing topic | Status | Minimum before teaching |
|---|---|---|
| Sales and go-to-market | X | An expert worked example (for example from YC material) plus a rubric |
| Management accounting | X | Worked problems with published solutions (costing text, CIMA or ACCA) |
| Negotiation | X | A case with a published debrief (the INSEAD or HBSO type) |
| Operations | S, 0 resources | Core resources chosen; one sourced bottleneck case |
| People and organisation | X | Sourced cases beyond Wells Fargo |
| Memo writing | X | The rubric plus two expert memos to compare against |
| Estimation | X | A question bank whose answers are dated, sourced figures |
| Forecasting | X | The log, the scoring method and a base-rate source |

---

## 7. Decisions only Faiz can make

1. **Start date** relative to the AI track, which starts one new track at a time (AD §6).
2. **Units a week** and which days (§3.3).
3. **Valuation depth**: Apply (AI founder, CD §4) or Judge (keeps a finance career open, EC 3A).
4. **The four valuation companies and the as-of test companies**, all public with filings.
5. **Spine C's venture**: a real venture or customer problem for the weekly update, or cases only.
6. **Pakistan and India first, or expert order regardless of country** (AD §6). Default here: expert order
   for topics, home-ground companies within each topic.
7. **Paid cases** (HBS or LUMS) for Spine A; everything else here is free.
8. **An outside human grader** for memos (lecturer, practitioner, peer); the rubric makes AI grading
   consistent, not independent.
9. **Priority among the four skills** if time is short (AD §6).
10. **His degree record**, so placement starts at the right units.
