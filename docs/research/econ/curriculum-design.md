# Business acumen: definition, measurement, levels and database map

Research for the FaizOS economics, finance and business track. Written 24 September 2026.

Evidence tags: **[M]** measured (n and effect given), **[S]** stated by an author or organisation, **[R]** self-report. **INFERENCE** marks my own design judgement. Saved source texts are in `private/research-base/econ/design/`. The web search budget for this session ran out partway through, so several primary papers were confirmed from bibliographic metadata only. They are marked as such and listed at the end under "Pages to open in the browser".

---

## 0. Summary

1. **Business acumen is not a body of knowledge. It is a working model of how a business turns capital into cash through customers and operations, plus the habit of revising that model when the facts change.** The best evidence for this comes from Lia DiBello's NSF-funded study of repeat-success executives. They share one mental model with three legs: supply (operations), demand (market) and capital (finance). What sets them apart is that they understand how a change in one leg moves the other two. Merely competent managers are strong in one or two legs [S, https://commoncog.com/tacit-mental-model-of-business/].
2. **There is no validated general test of business acumen.** The validated instruments measure parts of it. TUCE measures economic understanding, the CFA exams measure financial analysis knowledge, and Brier scores measure forecasting accuracy. Practitioner tools such as Zodiak, BTS, SHRM anchors and 360 surveys publish no validity data that I could find. The closest thing to a direct test is DiBello's FutureView Profiler: you read five years of a company's disclosures and predict what happens next. Its validity data were not retrievable in this pass.
3. **What the top 1% can do that a good performer cannot:** (a) hold all three legs at once and trace second-order effects; (b) give calibrated probabilities, so their confidence drops when the data are poor; (c) update fast when conditions change; (d) reduce a business to a few core relationships (Charan's cash, margin, velocity, growth, customers).
4. **For FaizOS:** the database is already strong on economics and on statement, valuation and unit-economics mechanics (28 full modules). It is thin exactly where acumen becomes judgement. Strategy, moats, capital allocation, operations and all four Commercial Intelligence modules are skeletons. Nothing at all covers estimation or number sense, forecasting calibration, go-to-market and sales, management accounting and budgeting, negotiation, or people and organisation (the "supply/leadership" leg).
5. **Learner priority (added mid-task).** Every level test below is something Faiz produces unaided before any tool or AI sees it: an estimate, a causal chain, a memo, or a decision with reasons. Section 5 lists the capabilities that research shows weaken or never form when tools do the work.

---

## 1. What business acumen is

### 1.1 Definitions from practitioners and researchers

| Source | Definition or model | Tag |
|---|---|---|
| SHRM (HR Curriculum Guidebook, 2022, via Wikipedia) | "knowledge, skills, abilities, and experience that enable individuals to comprehend an organization's operations, functions, and external environment" | [S] https://en.wikipedia.org/wiki/Business_acumen |
| SHRM Competency Model | "The ability to understand business functions and metrics within the organization and industry", with behavioural proficiency standards at four career levels: entry, mid, senior, executive | [S] https://www.shrm.org/topics-tools/news/organizational-employee-development/business-acumen-just-business-knowledge |
| Reilly and Reilly (HR West, 2009) | "keenness and quickness in understanding and dealing with a business situation (risks and opportunities) in a manner that is likely to lead to a good outcome". Traits: seeing the dimensions of an issue, handling complexity and uncertainty, seeing implications for each party, decisiveness, flexibility | [S] https://en.wikipedia.org/wiki/Business_acumen |
| Kevin Cope, *Seeing the Big Picture* (2012), Acumen Learning | Five drivers: cash, profit, assets, growth, people. Five abilities: see the big picture of the key drivers; read company communications and financial statements; use that knowledge to decide well; see how your own actions move the key measures; communicate it to managers and executives | [S] https://en.wikipedia.org/wiki/Business_acumen |
| Ram Charan, *What the CEO Wants You to Know* | Cash, margin, velocity, growth, customers: "Everything about a business emanates from this nucleus." Return = margin × velocity. "Think like a street vendor." | [S] https://actionablebooks.com/summaries/what-the-ceo-wants-you-to-know/ |
| Berman and Knight, *Financial Intelligence* | Four parts: foundation (read the three statements; know profit is not cash), art (see where estimates and assumptions shaped the numbers), analysis (ratios, ROI), big picture (economy, competition, regulation, customers, technology) | [S] https://www.nateliason.com/notes/financial-intelligence-karen-berman-joe-knight |
| Paradigm Learning, Zodiak simulation | Board-game simulation: learners take over a struggling company, borrow from a bank, attract investors and buy equipment, so that cash flow, ROE, working capital and COGS "come to life" | [S] search summary of https://paradigmlearning.com/products/zodiak (the page itself returned no text) |
| BTS | Business acumen as "an intuitive and applicable understanding of how a company makes money", covering strategic thinking, financial acumen and market orientation. Taught through computer simulations of the client's own business | [S] search summary of https://bts.com/expertise/business-acumen (insight pages returned 404) |
| Perth Leadership Institute (via Wikipedia) | Financial literacy is necessary but not sufficient. Acumen rests mainly on "behavioral and experiential factors, not on formal learning" | [S] https://en.wikipedia.org/wiki/Business_acumen |
| Cohen, *Leadership Without Borders* (2007) | A study of 55 global business leaders named business acumen "the most critical competency area for global leaders" | [R] n=55, reported via https://en.wikipedia.org/wiki/Business_acumen |
| Lia DiBello, *Oxford Handbook of Expertise* chapter "Expertise in Business" (2019), summarised by Cedric Chin | Expert businesspeople share a triad model: supply/operations, demand/market, capital/finance. "The key property of business expertise is in understanding how a change in one leg of the triad affects the other two legs." The second component is **cognitive agility**, "the extent to which an individual revises his or her evaluation of a situation in response to data indicating that conditions have changed" | [S] https://commoncog.com/tacit-mental-model-of-business/ ; https://commoncog.com/business-expertise-cognitive-agility/ ; DOI 10.1093/oxfordhb/9780198795872.013.35 |
| DiBello interview | The study ran about four years under NSF funding. It started with IBM consultants who worked across sectors and extended to leaders who stayed successful through 2001 and 2008. Capital-allocation expertise transfers best across industries; operations expertise transfers worst | [S/R] https://commoncog.com/transcript-lia-dibello-business-expertise/ |
| Cedric Chin (Commoncog) on tacit knowledge | Expert judgement is tacit: "incredibly difficult to make explicit, and incredibly difficult to teach". It is learned through cognitive task analysis of experts, collections of cases, feedback on past decisions and practice at mental simulation | [S] https://commoncog.com/how-to-learn-tacit-knowledge/ |
| UK graduate "commercial awareness" | Recruiter usage: knowing how a business makes money, who its competitors are and what in the wider market affects it. I could not fetch a primary employer-body source in this pass (Prospects URLs returned 404) | not verified; see "Pages to open" |

### 1.2 Synthesis: a working definition for FaizOS

**INFERENCE.** Across these sources there are four layers, and each builds on the one before:

1. **Mechanics.** How cash, profit and assets move and are reported. This is Berman and Knight's "foundation", Cope's "cash, profit, assets" and Charan's "cash, margin, velocity".
2. **The triad.** How the business is built on the demand side (customers, pricing, market), the supply side (costs, operations, people) and the capital side (cost of capital, returns, financing). Every framework has these three, under different names. Cope adds "people" and Charan adds "customers"; DiBello names the three legs outright.
3. **Interplay and environment.** How a change in one leg, or in the macro economy or the competition, spreads to the others. This is where DiBello separates superstars from competent managers. It is also the "big picture" in Berman and Knight and the macro-to-company translation in the database's `UNIVERSAL_COMPANY_ANALYSIS.md` Part 3.
4. **Judgement under uncertainty.** Committing to a forecast or decision with a stated probability, then revising it. This is DiBello's cognitive agility, Reilly and Reilly's "decisiveness" and "flexibility", and the forecasting literature below.

**Working definition:** *business acumen is the ability to explain, from the numbers, how a business turns capital and operations into cash from customers; to predict how a change anywhere (a price, a competitor, a rate, a hire) will move that system; and to commit to decisions with calibrated confidence while revising them as evidence arrives.*

### 1.3 Sub-skills used in the rest of this document

| ID | Sub-skill | Triad leg | Main source anchor |
|---|---|---|---|
| S1 | Money mechanics: three statements, profit versus cash, working capital | Capital | Berman and Knight "foundation"; Charan "cash" |
| S2 | Business model and unit economics | All three | Charan "margin × velocity"; a16z metrics |
| S3 | Demand: customers, willingness to pay, pricing, market size | Demand | Charan "customers"; DiBello demand leg |
| S4 | Supply: cost structure, operating leverage, operations, people | Supply | DiBello supply/leadership leg; Cope "people" |
| S5 | Capital: cost of capital, valuation, deal maths, capital allocation | Capital | CFA II; PE interview tests |
| S6 | Competition and advantage | Demand × Supply | Five forces, IO; the database's MICRO-IO |
| S7 | Macro and environment to company translation | Environment | Berman and Knight "big picture" |
| S8 | Number sense and estimation | Tool skill | Paper-LBO and market-sizing interviews |
| S9 | Forecasting and calibration | Judgement | Mellers et al. 2014; DiBello profiler |
| S10 | Synthesis and communication: diagnosis, memo, recommendation | Judgement | Cope ability 5; O*NET "present reports" |
| S11 | Updating and interplay (cognitive agility) | Judgement | DiBello |

---

## 2. How it is measured

### 2.1 Instruments and what they actually capture

| Instrument | What it measures | Evidence of quality | Tag and URL |
|---|---|---|---|
| **TUCE-4** (Test of Understanding in College Economics) | Principles of micro and macro. Two 30-item multiple-choice tests with three cognitive levels: Recognition and Understanding; Explicit Application; Implicit Application. The last covers applying concepts not named in the question, and "judges the adequacy with which conclusions are supported by data or analysis involving unstated assumptions". 80% of items are application items | Normed in fall 2005 on 5,480 (micro) and 5,517 (macro) students. The matched pre/post sample was 3,255 micro students at 43 institutions and 2,789 macro students at 44. Coefficient alpha 0.70 (micro) and 0.77 (macro). Pretest means 9.39 and 9.80 of 30, close to guessing. Posttest means 12.77 (about 43%) and 14.19. **A full principles course lifts students from roughly guessing to under half correct** | [M] https://www.econedlink.org/wp-content/uploads/2018/09/TUCE-4th.pdf ; AER summary https://www.aeaweb.org/articles?id=10.1257%2Faer.98.2.547 |
| **CFA Program**, Levels I to III | Level I: "tools and inputs". Level II: "asset valuation" applying those tools. Level III: portfolio management and strategy | Pass rates hit a record low of 25% (Level I, 2021) and 29% (Level II, August 2021). Candidates take four years on average to earn the charter. I found no published predictive-validity study | [S/M] https://en.wikipedia.org/wiki/Chartered_Financial_Analyst |
| **Case interviews** (MBB) | Structured problem solving, estimation, synthesis. Bain says cases test whether a candidate can "think in a logical and structured way" and "reward precision, but also creativity" | No public rubric or validity data found. The McKinsey page timed out | [S] https://www.bain.com/careers/interview-prep/case-interview/ |
| **PE modelling tests** | Mental paper LBO; written paper LBO (about 30 minutes); 1 to 3 hour model; 3 to 7 day take-home model with investment thesis; 3-statement or growth-equity model; consulting-style case. Interviewers use technicals "to weed out candidates" and ask how the statements and valuation differ across business models | Practitioner description only | [S] https://mergersandinquisitions.com/private-equity-interviews/ |
| **Brier score** (forecasting tournaments) | Squared error of probability forecasts. 0 is best and 2 is worst in the tournament's scoring | IARPA tournament: 2,246 participants in Year 1 and 1,648 in Year 2; 85 and 114 scored questions. The top 2% of Year 1 were put in superforecaster teams. Probability training (about 45 minutes), teaming and tracking each improved accuracy. Examples: training F(2, 1586) = 14.29, p < .001; team members who commented more were more accurate, r = −.19 (Year 1) and −.22 (Year 2) | [M] https://escholarship.org/content/qt4rg4n9vr/qt4rg4n9vr.pdf |
| Brier, caveat | A 2024 reanalysis using item response theory found that controlling for method variance "substantially eliminated, reduced, and, in some cases, even reversed" the reported training and teaming effects | Treat the training effect as contested. Selecting top performers ("tracking") is less affected by this critique, but that is my reading, not the paper's statement | [M] DOI 10.1177/09567976241266481 (metadata and abstract via Crossref and Semantic Scholar) |
| **FutureView Profiler** (DiBello) | Five years of a real but disguised company's annual reports, financials and CEO letters. The participant predicts stock moves and product success and names the clues used. This reveals blind spots in individual triad legs and shows whether the person is calibrated | No validity numbers retrieved. DiBello says experts "always know" the direction of the stock price. That is her claim, not a published statistic | [S/R] https://commoncog.com/transcript-lia-dibello-business-expertise/ |
| **Simulations** (Zodiak, BTS Business Simulator) | Running a simulated company | Vendors publish claims, not effect sizes. Wikipedia notes that critics question transfer to real work | [S] https://en.wikipedia.org/wiki/Business_acumen |
| **SHRM behavioural anchors, 360 surveys** | Ratings of observed behaviour by the person or colleagues | Rating instruments; no accuracy criterion | [R] https://www.shrm.org/credentials/certification/exam-preparation/bask |

**What this means for design (INFERENCE):**
- The only instruments with published psychometrics are TUCE (knowledge and application) and the Brier score (judgement).
- Business acumen itself is best measured the way DiBello and PE firms do it: give real disclosures, ask for a prediction or decision, then score it against what actually happened or against an expert's answer.
- FaizOS can do exactly that, because the database is built from real filings with dates.

### 2.2 What separates the top performer from the good one

| Finding | Evidence | Tag |
|---|---|---|
| Superstars model how the triad legs interact; competent managers are strong in one or two legs and blind in the rest | DiBello NSF study, as reported by Chin | [S] https://commoncog.com/tacit-mental-model-of-business/ |
| Experts lower their confidence when information is poor; novices stay confident on incomplete data | DiBello profiler observations | [S] https://commoncog.com/transcript-lia-dibello-business-expertise/ |
| The top 2% of Year 1 were placed in elite teams in Year 2, and tracking improved accuracy. Early "100%" forecasts were right only about 70% of the time, the same forecasts late in a question about 90%, and "the problem was a lack of updating" | Mellers et al. 2014 | [M] https://escholarship.org/content/qt4rg4n9vr/qt4rg4n9vr.pdf |
| GJP forecasters were "reportedly 30% better than intelligence officers with access to actual classified information" and "35% to 72% more accurate than any other research team" | Wikipedia, citing NPR and the Tetlock papers | [S] https://en.wikipedia.org/wiki/Good_Judgment_Project |
| Credentialed experts often forecast no better than others | Tetlock, *Expert Political Judgment* (2005) | [S] https://en.wikipedia.org/wiki/Expert_Political_Judgment |
| Intuitive expertise is trustworthy only where the environment gives regular, valid cues and quick feedback | Kahneman and Klein 2009, *American Psychologist* (thesis as commonly cited; abstract not retrieved) | [S] DOI 10.1037/a0016755 |
| Expert and novice financial analysts differ in *how* they process statements. This was studied with think-aloud protocol analysis | Bouwman 1984, *Accounting, Organizations and Society*. Only the metadata and TLDR were retrieved. The often-quoted details (experts reason from hypotheses and compare against mental templates of a "normal" company) are **not verified in this pass** | [S] DOI 10.1016/0361-3682(84)90016-3 |
| Expert entrepreneurs reason "effectually": they start from the means they have and the loss they can afford, rather than from a goal and a forecast | Sarasvathy 2001 (AMR) and 2006 (SSRN). Sample sizes not verified in this pass | [S] DOI 10.2307/259121 ; DOI 10.2139/ssrn.909038 |
| Capital-allocation skill transfers across industries; operations skill does not | DiBello interview | [R] https://commoncog.com/transcript-lia-dibello-business-expertise/ |

**INFERENCE, as design rules:**
- The gap between "good" and "top 1%" is not more concepts. It is (a) forward simulation across all three legs, (b) calibration, and (c) updating.
- All three can be trained only with feedback against real outcomes.
- Markets and company results are feedback-poor and slow. That is the Kahneman and Klein condition for untrustworthy intuition. So FaizOS has to manufacture feedback: **predict before you read what happened**, using dated historical filings that the database already holds.

---

## 3. A four-level ladder per sub-skill, with unaided tests

### 3.1 Level definitions and how they line up with existing scales

| FaizOS level | Meaning | TUCE level | CFA level | Database module ladder |
|---|---|---|---|---|
| **1 Aware** | Can recognise and define it, and give one real example | Recognition and Understanding | Level I (knowledge) | L1 |
| **2 Explain** | Can explain the mechanism and derive it on paper without notes | Explicit Application | Level I to II | L2 |
| **3 Apply** | Can use it on a real company or market when nobody names the concept | Implicit Application 3.1 and 3.2 | Level II | L3 (the module's mastery task) |
| **4 Judge** | Can commit to a decision or forecast with stated confidence, name the weakest assumption, and be scored against the actual outcome | Implicit Application 3.3 and 3.4 ("probable and improbable outcomes", "adequacy of conclusions") | Level III | L4 and L5 |

**Rule for every test (learner priority): unaided first.**
- The artefact (number, chain, memo, decision) is produced by Faiz alone. Allowed: paper, the source document and a basic calculator. No AI and no spreadsheet templates until the artefact is committed.
- Only then may AI or a tool check, critique or extend it.
- The score is the unaided artefact, graded against the source or the outcome.

### 3.2 The ladder

| Sub-skill | 1 Aware (unaided test) | 2 Explain (unaided test) | 3 Apply (unaided test) | 4 Judge (unaided test, scored) |
|---|---|---|---|---|
| S1 Money mechanics | Define revenue, gross profit, EBIT, operating cash flow, capex and FCF. Say which statement each lives on | On paper, trace a USD 100 inventory purchase on credit, then its sale, through all three statements | From a real 10-K or annual report you have not seen, write a one-page three-statement summary with five red or green flags in 60 minutes (this is the FIN-STATEMENTS mastery task) | Before reading the next year's filing, predict the direction of FCF, working capital and one accounting risk, each with a probability. Score against the filing |
| S2 Business model and unit economics | Name the business model and who pays, uses and decides, for five companies | Write a revenue equation and a cost equation for a named model | Reconstruct contribution margin, CAC payback or take rate for a public company from its disclosures, labelling every assumption | Say which single variable decides whether the model works at scale and what value it must reach. Defend this to a critic and revise it in writing |
| S3 Demand and pricing | Define elasticity, willingness to pay and price discrimination | Explain one real company's pricing (for example Costco's two-part tariff) from first principles | Size a market two independent ways on paper in 30 minutes and reconcile the gap | Recommend a price change with a predicted volume response and a probability range. Check it against a real episode (Jio, a Pakistani tax change) |
| S4 Supply and operations | Define fixed and variable cost, operating leverage, bottleneck and cash conversion cycle | Derive break-even and degree of operating leverage for a stated cost structure | Find the binding operational constraint in a named business and put a money value on it | Predict how profit moves for a given revenue shock and say which cost line management will cut first. Compare with 2020 or 2022 actuals |
| S5 Capital | Define WACC, NPV, IRR, ROIC and enterprise value | Build a three-year DCF by hand, and do a paper LBO in 30 minutes without a spreadsheet | Estimate a real company's ROIC and WACC from filings and state whether it creates value | Write an investment-committee memo with a decision, the price you would pay and a kill criterion. Score it a year later |
| S6 Competition and advantage | Name the five forces and the seven powers, with an example of each | Explain why a named industry earns high or low margins, using structure | Test a claimed moat against ten years of ROIC and share data | Name what would destroy the moat and assign a probability over five years. Log it and revisit |
| S7 Macro to company | Define the policy rate, inflation, FX pass-through and the current account | Write the chain from a 100 bp rate hike to a named company's FCF, with a sign on each link | For a PKR business, quantify the effect of a 20% depreciation on margins using its import share | Given a macro scenario, rank five companies by expected impact, then score the ranking against realised results (for example FY23 Pakistan) |
| S8 Number sense | Know the anchor numbers: GDP, population and revenue orders of magnitude for Pakistan, India and the US | Do mental arithmetic on growth, CAGR, margins and the rule of 72 within 10% in under a minute | Fermi-estimate a company's revenue before looking it up. Target: within 2× on 80% of items | Spot an implausible number in a pitch or report (for example a TAM larger than GDP share) without tools, and explain why |
| S9 Forecasting and calibration | Define probability, base rate, Brier score and calibration | Explain how to build a forecast from a reference class plus adjustments | Make 50 dated, probabilistic business forecasts (earnings, launches, rate decisions) | Keep a Brier score below a naive base-rate benchmark over 100 or more forecasts, with a calibration curve inside ±10 points per bin |
| S10 Synthesis and memo | Summarise a company in three sentences | Write a one-page strategy diagnosis that names the single assumption it rests on | Answer the 35-question test for an unfamiliar company with sources | Write a 1,500-word recommendation that a practitioner or grader rates as decision-ready, with the strongest counter-case stated fairly |
| S11 Updating and interplay | Name the three triad legs for any business | Trace how one change (a price cut) spreads through demand, supply and capital | Rework a prior forecast or memo after new data, and say what changed and why | In a disclosure-sequence exercise (profiler-style: years 1 to 3 revealed, predict years 4 to 5), change your view at the right moment. Score both the final accuracy and how quickly you updated |

**Why these tests (sources):**
- The level 3 items reuse the database's own L3 mastery tasks where they exist, so the teaching material is already aligned.
- The level 4 items copy the three measured formats: the Brier score (Mellers et al.), profiler-style prediction from disclosures (DiBello), and the PE take-home thesis (Mergers and Inquisitions).
- The number-sense thresholds (within 2× on 80% of items; within 10% on mental arithmetic) are **INFERENCE**. They are starting targets to calibrate on Faiz's first 30 attempts, not sourced norms.

---

## 4. Role data: what the jobs actually ask for

| Role | What the job asks, from sources | Tag and URL |
|---|---|---|
| Financial and investment analyst | "Employ financial models to develop solutions to financial problems"; "Evaluate and compare the relative quality of various securities in a given industry"; "Inform investment decisions by analyzing financial information to forecast business conditions"; "Perform securities valuation or pricing"; "Present oral or written reports". BLS: examine statements "to determine its value and growth prospects", prepare written reports. 2025 median pay USD 102,740 | [S] https://www.onetonline.org/link/summary/13-2051.00 ; https://www.bls.gov/ooh/business-and-financial/financial-analysts.htm |
| Consultant / management analyst | "Gather and organize information on problems or procedures"; "Analyze data gathered and develop solutions"; "Document findings ... and prepare recommendations"; interview staff and observe operations; study "inventory control, or cost analysis". Case interviews test structured, logical thinking | [S] https://www.onetonline.org/link/summary/13-1111.00 ; https://www.bain.com/careers/interview-prep/case-interview/ |
| PE associate | Paper LBO by mental arithmetic; 1 to 3 hour models; a take-home investment thesis; an "investor's view" of past deals (recommendation, risks, mitigants); how statements and valuation differ across business models | [S] https://mergersandinquisitions.com/private-equity-interviews/ |
| VC associate or investor in startups | Must read startup metrics correctly: bookings versus revenue, GMV versus revenue, deferred revenue, blended versus paid CAC, gross versus net churn, CMGR, burn. Must spot vanity metrics and chart tricks | [S] https://a16z.com/16-startup-metrics/ |
| Founder / CEO | O*NET chief executives: direct financial activities, prepare budgets, analyse operations, appoint managers, negotiate contracts, direct investment. Knowledge areas include administration and management, personnel, sales and marketing, economics and accounting. Job Zone 5 ("more than five years of experience") | [S] https://www.onetonline.org/link/summary/11-1011.00 |
| Founder (expert reasoning style) | Expert entrepreneurs reason from the means they have and the loss they can afford (effectuation) | [S] DOI 10.2307/259121 |

### Target level per sub-skill by role (INFERENCE from the table above)

Levels: 1 Aware, 2 Explain, 3 Apply, 4 Judge.

| Sub-skill | Analyst (IB/ER) | Consultant | PE associate | VC associate | Operator | **AI founder (Faiz)** |
|---|---|---|---|---|---|---|
| S1 Money mechanics | 4 | 3 | 4 | 3 | 3 | **4** (must read his own and competitors' numbers cold) |
| S2 Model and unit economics | 3 | 3 | 3 | 4 | 4 | **4** |
| S3 Demand and pricing | 2 | 4 | 3 | 3 | 4 | **4** (AI pricing is usage-based and uncertain) |
| S4 Supply, ops, people | 2 | 4 | 3 | 2 | 4 | **3**, then **4** once hiring starts |
| S5 Capital and valuation | 4 | 2 | 4 | 3 | 2 | **3** (fund-raising, dilution, runway); 4 is not needed early |
| S6 Competition and moat | 3 | 4 | 4 | 4 | 3 | **4** |
| S7 Macro to company | 3 | 2 | 3 | 2 | 3 | **3** (PKR, rates, cost of compute in USD) |
| S8 Number sense | 4 | 4 | 4 | 3 | 3 | **4** |
| S9 Forecasting and calibration | 3 | 2 | 3 | 4 | 3 | **4** (every startup bet is a forecast) |
| S10 Synthesis and memo | 4 | 4 | 4 | 4 | 3 | **4** |
| S11 Updating and interplay | 3 | 3 | 3 | 4 | 4 | **4** |

The founder column differs from the PE or banker column in two ways (INFERENCE):
- **Lower** on valuation depth: LBO and merger models are rarely needed.
- **Higher** on demand, pricing, calibration and updating. DiBello's finding that superstars "understand how a change in one leg affects the other two" describes the founder's day.

---

## 5. What weakens or never forms when tools do the work

| Capability | Evidence that tool use can erode it or stop it forming | Tag | FaizOS guard |
|---|---|---|---|
| Learning a skill at all (versus doing the task) | Field experiment with about 1,000 high-school students: unrestricted GPT-4 access "can harm educational outcomes". Grades were 17% lower once access was removed. A tutor version with guardrails mitigated this | [M] Bastani et al. 2025, PNAS, DOI 10.1073/pnas.2422633122 | Attempt first; AI may only give hints or critique after a committed attempt |
| Critical thinking effort | Survey of knowledge workers: self-reported reductions in cognitive effort, with confidence effects (title and venue verified; numbers not retrieved) | [R] Lee et al. 2025, CHI, DOI 10.1145/3706598.3713778 | Faiz writes a "what I expect and why" line before any AI answer |
| General critical thinking | 666 participants: significant negative correlation between frequent AI use and critical-thinking scores; stronger in younger users. Correlational, and a correction was issued | [M, correlational] Gerlich 2025, DOI 10.3390/soc15010006 | Periodic tool-free checks (below) |
| Cognitive, not manual, skills under automation | 16 airline pilots: hands-on control and instrument scanning "mostly intact", but cognitive tasks done manually (tracking position, recognising failures) degraded. This was linked to mind-wandering during automated flight | [M] Casner et al. 2014, DOI 10.1177/0018720814535628 | The analogue is keeping the model in your head (where the business stands, what is abnormal), not typing formulas |
| Counter-evidence: arithmetic with calculators | Meta-analysis of 79 studies: calculators used *alongside* traditional instruction improved basic skills at most grades, except Grade 4, where sustained use was counterproductive | [M] Hembree and Dessart 1986, DOI 10.5951/jresematheduc.17.2.0083 | Tools are fine **after** the basic skill forms; they are harmful when they replace the forming stage |

**Business-acumen capabilities at risk (INFERENCE, reasoning from the evidence above):**

1. **Number sense and plausibility checking (S8).** If a spreadsheet or AI always computes, the person never builds the anchor numbers and ratio intuitions that make a bad figure feel wrong. Paper LBOs and mental IRR in PE interviews exist precisely to test this (Mergers and Inquisitions, above).
2. **Statement-linkage intuition (S1).** Knowing without looking that a working-capital build eats cash. Templates hide the links.
3. **Forming a prior before seeing consensus (S9).** If AI summaries or analyst consensus come first, the forecast becomes an anchor on theirs, and calibration can never be scored.
4. **Holding the triad in the head (S11).** This is the Casner analogue: supervising an automated analysis is not the same as running it yourself.
5. **Writing as thinking (S10).** A memo drafted by AI hides whether the argument exists.
6. **Reading primary documents (S1, S7).** Summaries remove the "art" that Berman and Knight say is where the judgement lives.

**Design rules that follow from this (INFERENCE):**
- Every level test is taken unaided and time-stamped before any tool.
- One tool-free session a month re-tests S1, S8 and S9. A falling score triggers a return to the level below.
- AI is used as critic and Socratic questioner, the "guardrailed tutor" design that avoided harm in the Bastani study, never as the first drafter.
- Forecast logs are write-once.

---

## 6. Prerequisite graph: 42 core concepts

Edge justification codes:
- **DB**: prerequisite order already declared in `MASTER_CURRICULUM_MAP.md`.
- **TXT**: standard textbook order in the database's core texts (Mankiw or CORE principles; Berk and DeMarzo or Brealey-Myers-Allen corporate finance; McKinsey *Valuation*).
- **SRC**: a named source above.

Status codes for the database home: **F** = full module (Phase 1 or 2 content); **S** = skeleton; **T** = covered in the toolkit or other records; **X** = missing.

| # | Concept | Depends on | Justification | Database home (status) |
|---|---|---|---|---|
| C01 | Scarcity and opportunity cost | none | TXT (chapter 1 of every principles text) | FOUND-THINKING (F); Toolkit §2 (T) |
| C02 | Marginal analysis | C01 | TXT; FOUND-THINKING mastery task combines both | FOUND-THINKING (F); Toolkit §1 |
| C03 | Incentives and principal-agent | C01 | TXT; Toolkit §3, §9 | FOUND-THINKING (F); MICRO-INFO (F) |
| C04 | Percentages, growth, compounding | none | TXT | FOUND-MATH (F) |
| C05 | Time value of money, discounting | C04 | TXT; FOUND-MATH concept order | FOUND-MATH (F) |
| C06 | Probability, expected value, base rates | C04 | DB (FOUND-STATS after FOUND-MATH) | FOUND-STATS (F) |
| C07 | Estimation and number sense | C04 | SRC (paper LBO, market-sizing interviews) | **X** |
| C08 | Forecasting and calibration | C06 | SRC (Mellers: Brier needs probability; training taught reference classes) | **X** (FOUND-STATS covers Bayes and base rates only) |
| C09 | Supply, demand, equilibrium | C02 | TXT | MICRO-MARKETS (F); Toolkit §4, §6 |
| C10 | Elasticity | C09, C04 | TXT; FOUND-MATH "elasticity as a derivative" | MICRO-CONSUMER (F); Toolkit §5 |
| C11 | Customer, segment, willingness to pay | C10 | TXT (marketing texts); Charan "customers" | CI-MARKET (S) partial; **X** for customer discovery |
| C12 | Pricing strategies | C10, C35 | DB (MICRO-PRICING after MICRO-MARKETS) | MICRO-PRICING (F) |
| C13 | Market sizing | C07, C11 | SRC (case interviews); CI-MARKET mastery task | CI-MARKET (S) |
| C14 | Cost structure: fixed, variable, marginal | C02 | TXT; DB (MICRO-PRODUCER) | MICRO-PRODUCER (F) |
| C15 | Operating leverage and break-even | C14 | TXT; Toolkit §22 | MICRO-PRODUCER (F); data_lab ex06 |
| C16 | Scale, scope, learning curves | C14 | TXT | MICRO-PRODUCER (F); Toolkit §12 |
| C17 | Capacity, bottlenecks, inventory | C14 | TXT (operations texts) | BIZ-OPERATIONS (S, 0 core resources) |
| C18 | Working capital and cash conversion cycle | C17, C21 | TXT; Charan "velocity" | FIN-STATEMENTS §7 (F); FIN-CORPFIN §9 (F); BIZ-OPERATIONS (S) |
| C19 | Accounting equation, double entry | C04 | TXT (every accounting text starts here) | FIN-STATEMENTS §1 (F), implicit |
| C20 | Accruals and revenue recognition | C19 | TXT | FIN-STATEMENTS §3 (F) |
| C21 | Three-statement linkage | C19, C20 | TXT; Berman and Knight "foundation" | FIN-STATEMENTS §1 and §2 worked example (F) |
| C22 | Profit versus cash; free cash flow | C21 | SRC (Berman and Knight; Charan "cash") | FIN-CORPFIN §8 (F); Toolkit §21 |
| C23 | Earnings quality and red flags | C21 | SRC (Berman and Knight "art") | FIN-STATEMENTS §9 and §10 plus Satyam, Wirecard, Luckin cases (F) |
| C24 | Margin × turnover (DuPont), return on assets | C21 | SRC (Charan "return = margin × velocity") | Partial in FIN-CORPFIN §6; no DuPont note, **X** |
| C25 | Business model as equations | C12, C21 | DB (BIZ-MODELS after MICRO-PRICING and FIN-STATEMENTS) | BIZ-MODELS (F); 30 BM cards (T) |
| C26 | Unit economics: CAC, LTV, payback, cohorts | C25, C05 | DB | BIZ-UNITECON (F) |
| C27 | Risk and return, cost of capital (CAPM, WACC) | C05, C06, C39 | TXT; FIN-CORPFIN §3 and §4 | FIN-CORPFIN (F); Toolkit §20 |
| C28 | NPV, IRR, capital budgeting | C05, C22 | TXT | FIN-CORPFIN §5 (F) |
| C29 | ROIC versus WACC, economic profit | C24, C27 | TXT (McKinsey *Valuation*) | FIN-CORPFIN §6 (F); FIN-VALUATION §11; Toolkit §19 |
| C30 | DCF valuation | C22, C27, C28 | DB (FIN-VALUATION after FIN-CORPFIN) | FIN-VALUATION (F) |
| C31 | Multiples, relative valuation | C30 | TXT | FIN-VALUATION §5 and §6 (F) |
| C32 | Capital structure and financial leverage | C27 | TXT (MM, trade-off) | FIN-CORPFIN §1 and §2 (F); Toolkit §23 |
| C33 | LBO and deal maths | C30, C32 | TXT; SRC (PE tests) | FIN-VALUATION §7 to §10 (F) |
| C34 | Capital allocation | C29, C38, C03 | DB (BIZ-CAPALLOC after FIN-CORPFIN and BIZ-MOAT); SRC (DiBello: the most transferable skill) | BIZ-CAPALLOC (S); Toolkit §18 |
| C35 | Market structure and concentration | C09, C14 | DB (MICRO-MARKETS after CONSUMER and PRODUCER) | MICRO-MARKETS (F) |
| C36 | Game theory, competitor response | C35 | DB | MICRO-GAMETHEORY (F) |
| C37 | Industry analysis (five forces, value chain) | C35 | DB (BIZ-STRATEGY after MICRO-IO) | BIZ-STRATEGY (S); 40 industry profiles (T); RW-INDUSTRIES (S) |
| C38 | Moats: scale, network effects, switching costs, brand | C16, C36, C37, C29 | DB (BIZ-MOAT after BIZ-STRATEGY and FIN-CORPFIN); SRC (Mauboussin *Measuring the Moat*, in the module) | MICRO-IO (F) for mechanisms; BIZ-MOAT (S); Toolkit §13, §14, §25 |
| C39 | Interest rates and monetary transmission | C05 | DB (MACRO-MONETARY) | MACRO-MONETARY (F) |
| C40 | FX, inflation, macro-to-company translation | C39 | DB; UNIVERSAL Part 3 | MACRO-INTL, MACRO-INFLATION (F); UNIVERSAL_COMPANY_ANALYSIS Part 3 and 4 (T); MACRO_SENSITIVITY_MATRIX (T) |
| C41 | Strategy diagnosis and key assumption | C26, C37, C38 | DB (BIZ-STRATEGY mastery task) | BIZ-STRATEGY (S) |
| C42 | Company analysis and investment memo | C41, C30, C40, C08 | DB (CI-COMPANY after BIZ-MOAT and FIN-VALUATION); SRC (DiBello profiler adds prediction) | CI-COMPANY (S); 35-question test (T); 0 of 200 company profiles |

The four chains in the brief all sit inside this graph:
- opportunity cost → marginal → pricing: C01 → C02 → C09 → C10 → C12
- accounting equation → statements → cash → valuation: C19 → C21 → C22 → C30
- rates → discounting → DCF: C39 and C05 → C27 → C30
- supply/demand → structure → moats: C09 → C35 → C37 → C38

One design note (INFERENCE):
- The database's module graph puts FIN-STATEMENTS directly after FOUND-MATH, which matches this concept graph.
- But the knowledge graph (`20_KNOWLEDGE_GRAPH/nodes.csv`) has **no CONCEPT nodes at all**. It has 45 modules, 222 resources, 160 bridges and so on, but zero concepts.
- So this 42-node graph would be new. It should be added as `CONCEPT-*` nodes with `PREREQUISITE_OF` edges, not by editing module files.

---

## 7. Mapping onto the existing database

### 7.1 What exists, by layer

| Layer | Records | Supplies which levels | Status |
|---|---|---|---|
| 28 full modules: Foundations 3, Macro 10, Micro 8, Finance 5, BIZ-MODELS, BIZ-UNITECON | Concept notes, worked examples, misconceptions, 3 to 4 cases, exercises tagged L1 to L5, analytical questions, L3 mastery task | Aware, Explain, Apply; some Judge (the L5 items, for example FIN-VALUATION's 1,500-word IC memo on a Pakistani consumer company) | F |
| 17 skeleton modules: BIZ-STRATEGY, BIZ-MOAT, BIZ-CAPALLOC, BIZ-OPERATIONS, BIZ-ENTREPRENEURSHIP, CI-MARKET, CI-COMPANY, CI-GAPS, CI-OPPORTUNITY, the six RW modules, DATA-PYTHON, DATA-ECONOMETRICS | Prerequisites, core concepts, L1 to L5 ladder text, one L3 mastery task, mapped resources and papers. **No concept notes, exercises, misconceptions or cases** | Only a reading list and a single L3 test. BIZ-OPERATIONS and CI-GAPS have **0** core resources | S |
| `ECONOMIC_THINKING_TOOLKIT.md` | 25 frameworks, each with meaning, maths, assumptions, analyst checklist, company examples, failure cases, limits | Aware and Explain for C02, C03, C09, C10, C16, C22, C27, C29, C32, C34, C38; the checklist starts on Apply | T |
| `UNIVERSAL_COMPANY_ANALYSIS.md` | 10-block screen, the 35-question test, macro-to-company chains | The rubric for S10 and S7 at levels 3 and 4 | T |
| `business_bridges.csv` | 160 concept-to-company records (35 Pakistan, 51 India) with evidence and counterpoint | Apply examples. **All 160 bridges point to economics modules (FOUND, MACRO, MICRO). None point to FIN or BIZ modules** | T, partial |
| 30 BM cards (`07_BUSINESS_MODELS`) | Revenue and cost equations, unit economics, benchmarks from filings, failure modes, Pakistan and India notes | Explain and Apply for S2 | T |
| 40 industry profiles plus `MACRO_SENSITIVITY_MATRIX.md` | How the industry makes money, structure, unit economics, macro drivers, US, India and Pakistan views | Apply for S6 and S7; a source for market sizing | T |
| data_lab (6 scripts: FRED, World Bank, SEC XBRL) | Includes ex06 on operating leverage from SEC data | Apply for C15 and C39; tool skills | T |
| 196 gap seeds | Unverified seeds | Input to CI-GAPS | T, unverified |
| Cases, failures, competitive-advantage folders | README only | none | X |
| Company profiles | 0 of 200. Spec and the 10-exercise template exist | The main source of Judge-level practice once built | X |
| Knowledge graph | 689 nodes and 1,925 edges, but no concept nodes | none for concepts | X |

### 7.2 Coverage by sub-skill and level

✔ means teaching material exists; ◐ means partial; ✘ means missing.

| Sub-skill | Aware | Explain | Apply | Judge | Where the Judge material is, or what is missing |
|---|---|---|---|---|---|
| S1 Money mechanics | ✔ FIN-STATEMENTS | ✔ worked linkage example | ✔ mastery task, Microsoft FY2026 walk-through | ◐ L5 exercise only | No predict-then-reveal exercise on dated filings |
| S2 Model and unit economics | ✔ BIZ-MODELS, BM cards | ✔ equations by archetype | ✔ Swiggy, DoorDash, Airlift cases | ◐ | Key-variable judgement exists only in the exercise template (EX-10) |
| S3 Demand and pricing | ✔ MICRO-CONSUMER, PRICING | ✔ | ✔ Jio, Costco, Uber cases | ◐ | Market sizing is a skeleton (CI-MARKET); customer discovery and sales/GTM are **✘** |
| S4 Supply and operations | ✔ MICRO-PRODUCER | ✔ | ◐ AWS operating leverage, data_lab ex06 | ✘ | BIZ-OPERATIONS is a skeleton with 0 core resources; people and organisation design **✘**; management accounting, budgeting and variance analysis **✘** |
| S5 Capital | ✔ FIN-CORPFIN, VALUATION | ✔ DCF, LBO, accretion worked examples | ✔ Apple WACC, Twitter LBO, PKR valuation | ◐ IC memo L5 | Capital allocation (BIZ-CAPALLOC) is a skeleton |
| S6 Competition and moat | ✔ MICRO-MARKETS, IO, GAMETHEORY | ✔ | ✔ cement and sugar cartels, UPI | ✘ | BIZ-STRATEGY and BIZ-MOAT are skeletons; the competitive-advantage folder is empty |
| S7 Macro to company | ✔ 10 macro modules | ✔ 100 bp transmission chain | ✔ UNIVERSAL Part 3, sensitivity matrix, macro bridges | ◐ | No scored scenario-ranking exercise |
| S8 Number sense | ◐ FOUND-MATH (PV "by hand") | ◐ | ✘ | ✘ | **No estimation or Fermi content anywhere** (grep for "Fermi" finds 0 files) |
| S9 Forecasting and calibration | ◐ FOUND-STATS (Bayes, base rates) | ✘ | ✘ | ✘ | **"Brier" finds 0 files.** No forecast log, no scoring |
| S10 Synthesis and memo | ✘ | ◐ BIZ-STRATEGY mastery task (text only) | ◐ 35-question test (no worked example) | ◐ FIN-VALUATION L5 memo | CI-COMPANY is a skeleton; 0 company profiles; no memo rubric |
| S11 Updating and interplay | ◐ UNIVERSAL 10-block screen covers all legs | ✘ | ✘ | ✘ | No triad-interaction exercises, no disclosure-sequence (profiler-style) exercises |

### 7.3 Missing entirely (not even a skeleton)

1. **Estimation and number sense.** Fermi problems, anchor numbers for Pakistan, India and the US, mental IRR and CAGR.
2. **Forecasting and calibration.** Brier scoring, reference-class forecasting, a forecast log.
3. **Go-to-market, sales and customer discovery.** Charan's "customers" and the demand leg in practice. The only hit is one mention of "go-to-market" in the DATA-DEVTOOLS industry profile.
4. **Management accounting.** Budgeting, variance analysis, contribution by product, pricing from costs. "management accounting" and "variance analysis" both return 0 files.
5. **People and organisation.** Hiring, incentives design inside the firm, org structure: Cope's "people" driver and DiBello's supply/leadership leg. FOUND-THINKING's Wells Fargo case is the only incentives-in-organisation case.
6. **Negotiation and deal-making practice.** Appears only in resource lists.
7. **Memo and recommendation writing as a skill,** with a rubric.
8. **Business tax basics** for Pakistan and India, beyond dataset listings.
9. **Integrative triad exercises and profiler-style prediction exercises** (S11).
10. **Concept-level nodes in the knowledge graph.**

### 7.4 PROFILE_SPEC and the 35-question test as the capstone

The 35-question test (`UNIVERSAL_COMPANY_ANALYSIS.md` Part 2) maps cleanly onto the sub-skills. That makes it a good Level 3 integrative test and, with one change, a Level 4 test.

| Question group | Questions | Sub-skills |
|---|---|---|
| What it is | 1 to 6 | S2, S3 |
| Economics | 7 to 11 | S2, S4, S1 |
| Structure and advantage | 12 to 16 | S6 |
| External exposure | 17 to 24 | S7, S6 |
| Value capture | 25 to 29 | S2, S10, S9 (evidence for and against) |
| Origin and alternatives | 30 to 33 | S6, S11 |
| Verdict | 34 and 35 | S10 |

**The one change, to make it a Judge test (INFERENCE):**
- Run it on a company *as of a past date*, using only the filings available then.
- Add three dated probability forecasts (revenue growth band, margin direction, one strategic event).
- Score those forecasts against what happened. That turns the test into DiBello's profiler format using material the database already collects: PROFILE_SPEC requires five fiscal years of filings.

The 10 exercises in `COMPANY_EXERCISE_TEMPLATE.md` already cover:
- S2: EX-01 and EX-02
- S6: EX-03 and EX-07
- S4: EX-04
- S7: EX-05
- S9: EX-06
- S3: EX-08
- S5: EX-09
- S10 and S11: EX-10

They should be attempted unaided before the profile is read, which the template itself already instructs ("Attempt before reading the profile").

---

## 8. Recommended build order (INFERENCE)

1. **Add the two missing judgement tracks first: S8 number sense and S9 calibration.** They are cheap to build (question banks plus a scoring script), they carry the best measurement evidence (Brier), and they are the capabilities most at risk from tool dependence. Start the forecast log in week one. The feedback delay means it pays off only after months.
2. **Fill the four business skeletons in DB order:** BIZ-STRATEGY → BIZ-MOAT → BIZ-CAPALLOC → BIZ-OPERATIONS. The toolkit (§12 to §25), the 40 industry profiles and MICRO-IO already hold much of the raw content. What is missing is exercises, misconceptions and cases.
3. **Build FIN and BIZ bridges.** The 160 existing bridges cover only economics concepts, while S1, S2 and S5 need company examples.
4. **Build CI-COMPANY around 5 to 10 "as of" company cases** (Pakistan and India first) in profiler format: reveal years 1 to 3, predict years 4 to 5, then reveal. This is the one exercise type that trains S11.
5. **Add new modules** for go-to-market and customer discovery, management accounting, and people and organisation, so that the supply and demand legs have practical depth for a founder.
6. **Add CONCEPT nodes and PREREQUISITE edges** to the knowledge graph from Section 6, so FaizOS can schedule by concept rather than by module.

---

## Pages to open in the browser

Pages that could not be fetched, or returned only metadata:
- Temple University dissertation on business acumen (403): https://scholarshare.temple.edu/bitstream/handle/20.500.12613/6553/Delgado_temple_0225E_14473.pdf
- Bastani et al. 2025 PNAS full text (403): https://www.pnas.org/doi/10.1073/pnas.2422633122
- Lee et al. 2025 CHI paper (403): https://dl.acm.org/doi/10.1145/3706598.3713778
- Bouwman 1984 (Elsevier redirect, no text): https://linkinghub.elsevier.com/retrieve/pii/0361368284900163
- Sarasvathy 2006 SSRN abstract (403): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=909038
- McKinsey interviewing page (timed out): https://www.mckinsey.com/careers/interviewing
- Paradigm Learning Zodiak product page (empty response): https://paradigmlearning.com/products/zodiak
- BTS business acumen pages (404 or not fetched): https://bts.com/insights/the-business-acumen-imperative/ ; https://btsspark.org/docs/publication-documents/bts-publications-business-acumen.pdf
- SPIVA scorecards, for "skill versus luck" in active management (403): https://www.spglobal.com/spdji/en/research-insights/spiva/
- Isenberg, "How Senior Managers Think", HBR 1984 (preview only): https://hbr.org/1984/11/how-senior-managers-think
- UK commercial awareness: no primary employer-body page found. Prospects URLs tried returned 404. Search Prospects, TARGETjobs or the Institute of Student Employers directly.
- Kahneman and Klein 2009 full text: DOI 10.1037/a0016755
- Hauenstein et al. 2024 reanalysis full text (open PDF listed by Semantic Scholar): https://osf.io/z9pxk/download

## Saved source texts

All in `/Users/faizr/AI OS for Learning/private/research-base/econ/design/`, fetched 2026-09-24:
- `mellers-2014-forecasting-tournament.md` (full text)
- `tuce-4-examiners-manual.md` (full text)
- `dibello-business-expertise-commoncog.md`
- `business-acumen-definitions.md`
- `forecasting-and-expertise-metadata.md`
- `role-data.md`

The last four hold extractions returned by the fetch tool. They are not raw page text, so check quotes against the live page before any public use.
