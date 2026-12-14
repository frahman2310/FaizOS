# Reading evidence: how people are trained to read business evidence critically

Skill: reading annual reports, 10-Ks, earnings calls, investor decks, central-bank and statistics releases, charts and news. Spotting red flags and earnings-quality problems. Telling a reported fact from an estimate or a sales pitch. Judging how good a source is. Noticing what is missing.

Learner: Faiz. Weak spot E12: judging what a number actually proves, and which way a biased number pushes a decision. Learns alone with an AI tutor in chat. Wants full context first, no jargon, and his own thinking engaged.

Evidence tags used below:
- **[M] measured**: a study with a sample and a result. The sample size (n) and effect are given where the source gave them.
- **[S] stated**: an expert, course, regulator or book says so. No outcome was measured.
- **[R] self-report**: the people involved say it worked. Vendor claims count here.

Researched September 2026 with WebSearch and WebFetch only. Where a page would not load, it is listed at the end.

---

## 1. What kind of learning this is

This is **perceptual and diagnostic learning**. It is closer to a radiologist reading scans, or a rater scoring essays against a rubric, than to learning a theory. The learner has to do four things fast and reliably:

1. **See the cue.** Receivables growing faster than sales. A chart axis that does not start at zero. The words "adjusted" or "expected" in a sentence that reads like a fact.
2. **Classify it against a standard.** Is this sentence OBSERVED, REPORTED, ESTIMATE or FORECAST? Where does this set of accounts sit on the CFA quality ladder?
3. **Judge which way it leans.** Who made this number, what did they want, and which way would their error push my decision?
4. **Notice what is absent.** The number that should be there and is not, the comparison nobody made, the people left out of the sample.

Three findings from the research shape the rest of this report.

- **Expert readers are quicker, and they read differently, not just more carefully.** Professional fact-checkers left a website almost at once to check who was behind it. PhD historians and Stanford students stayed on the page and were fooled by logos and domain names. The fact-checkers "arrived at more warranted conclusions in a fraction of the time" [M, n=45: 10 fact-checkers, 10 historians, 25 undergraduates; think-aloud study] (https://eric.ed.gov/?id=EJ1262001). In finance the same move means leaving management's story and checking it against something management does not control.
- **One red flag is rarely enough. Patterns of flags are what matter.** Hammersley's review of fraud-planning research concludes that spotting a single fraud cue seldom produces an accurate fraud hypothesis. The more cues an auditor recognises and combines, the more likely they are to reach the right one. The same review finds that fraud knowledge comes mostly from indirect experience such as training, not from direct experience [S, literature review] (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1758097).
- **Skepticism is partly a trait and partly a state the situation can switch on.** Hurtt's scale measures six traits: questioning mind, suspension of judgement, search for knowledge, interpersonal understanding, self-determination and self-confidence. It treats skepticism as both a stable trait and a temporary state [S, scale development] (https://publications.aaahq.org/ajpt/article/29/1/149/5718/Development-of-a-Scale-to-Measure-Professional). Nelson's model, built from more than 250 studies, defines skepticism by what it produces: judgements that rate the risk that a claim is wrong more highly. Firms influence it through hiring, training, review, decision aids and incentives [S, review] (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1735435). **Implication:** do not try to train a "skeptical personality". Train particular moves that the situation calls up.

---

## 2. What research has actually measured

### 2a. Evaluating sources and claims (the best measured area)

| Study | Design | Result | Tag |
|---|---|---|---|
| Wineburg, Breakstone, McGrew et al. 2022, J. Educational Psychology | Cluster-randomised field study. 271 treated vs 228 control high-school students. Six 50-minute lessons over 3 months | Treated students improved significantly more at judging the credibility of online content. The Stanford summary says their scores roughly doubled from baseline but were still only about half the maximum | [M] (https://www.semanticscholar.org/paper/6211e2f1235e91f7ca0390aca37ea1f97d72c67e ; https://ed.stanford.edu/news/it-doesn-t-take-long-learn-how-spot-misinformation-online-stanford-study-finds) |
| McGrew & Breakstone 2023, AERA Open | Pre/post, no control group. N=574 ninth-graders. Lessons built into biology and geography | Significant growth in judging credibility. The paper explicitly contrasts its approach with checklist methods like CRAAP, which focus on surface features | [M, weaker design] (https://journals.sagepub.com/doi/full/10.1177/23328584231176451) |
| Brodsky et al., HKS Misinformation Review | Pre/post. n=87 undergraduates. Four online modules | Share who read laterally went from 3 of 87 to 67 of 87. Mean score rose from 3.95 to 7.08 out of 13. Trust in ".org" fell from 23 students to 7. The authors say they do not know whether the change lasts | [M] (https://misinforeview.hks.harvard.edu/article/lateral-reading-college-students-learn-to-critically-evaluate-internet-sources-in-an-online-course/) |
| Guess et al. 2020, PNAS | Preregistered experiments in the US and India. A short "tips to spot false news" intervention | Better discernment in the US national sample and a highly educated Indian sample. **No effect in a rural north-Indian sample.** After several weeks the effect lasted only in the US | [M] (https://www.pnas.org/doi/10.1073/pnas.1920498117) |
| Kozyreva et al. 2024, Nature Human Behaviour | Review of 81 papers, nine types of intervention, including lateral reading | Maps which interventions have evidence behind them | [S/M review] (https://www.nature.com/articles/s41562-024-01881-0) |

**What this tells Faiz's system:** short, explicit teaching of *one* expert strategy (leave the page and check the source) produces large, measurable gains quickly. The gains are fragile in two ways. They are smaller for learners in contexts unlike the study's, and nobody has shown they last. Checklists of surface features, of the "does it have an author, is the spelling clean" kind, are what the stronger studies were built to replace.

### 2b. Statistical reasoning

- **Natural frequencies.** Sedlmeier & Gigerenzer 2001 wrote a computer tutorial that taught people to turn probabilities into counts ("of 1,000 people, 10 have it...") using frequency grids and trees. They compared this with teaching Bayes' rule directly. The paper's abstract says both methods transferred equally well to new problems, but representation training produced a bigger immediate gain and lasted longer. Secondary summaries of the paper report correct Bayesian answers rising from about 10% to about 90% with frequency training, against 0% to about 65% with rule training, and rule-trained accuracy falling to about 20% by five weeks [M; abstract at https://pubmed.ncbi.nlm.nih.gov/11561916/, full text https://www.apa.org/pubs/journals/releases/xge-1303380.pdf]. The percentages come from secondary summaries and should be checked against the full text. **Lesson for E12:** get the learner to *re-represent* the number, for example "out of 100 firms flagged, how many are actually manipulating?". Do not give him a formula.
- **Forecasting and calibration.** In the Good Judgment Project, a training module of under an hour called CHAMPS KNOW (comparison classes and base rates, averaging, awareness of biases) improved forecast accuracy, measured by Brier score, by 6–12% over controls in each of four years. Yearly samples were roughly 213–399 forecasters. Using comparison classes was the habit most predictive of accuracy [M] (https://www.cambridge.org/core/journals/judgment-and-decision-making/article/developing-expert-political-judgment-the-impact-of-training-and-practice-on-judgmental-accuracy-in-geopolitical-forecasting-tournaments/123EB18425391D05FA6581FDBB3F309F).
- **Confidence-interval calibration.** Hubbard Decision Research says it has data from more than 880 people and that half a day of training makes most people close to perfectly calibrated on 90% intervals. The methods include the "equivalent bet" and ruling out impossible values [R, vendor claim, not peer-reviewed] (https://hubbardresearch.com/calibration-training/).

### 2c. Auditors and fraud detection

- **The kind of feedback matters most.** Bonner & Walker 1994 (The Accounting Review) tested ways of learning ratio analysis for audit planning. Two conditions built knowledge that looked like an expert's: instruction that explained the rules, and practice with *explanatory* feedback. Practice with *outcome-only* feedback ("right/wrong") was significantly less effective [M; sample size not in the summaries I could reach] (https://www.semanticscholar.org/paper/37c038b8413826648618a86e7c85aba36c82b145). **This is the most transferable finding in the audit literature for an AI tutor.**
- **Generate explanations, then eliminate them.** Plumlee, Rixom & Rosman 2015 (The Accounting Review) trained junior auditors in two steps. First, divergent thinking: list possible explanations for an unusual number. Second, convergent thinking: rule out the explanations that cannot be true. Three conditions were tested: both steps, divergent only, and control. Divergent-only training produced more and better explanations. Only the group trained in both steps reliably included the true cause and picked a correct answer more often, in the same time [M; sample size not retrieved] (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1890779).
- **Experience helps with analytical procedures.** Knapp & Knapp 2001 found audit experience was positively linked to spotting fraud with analytical procedures. They also tested explicit fraud-risk assessment [M; details behind paywall] (https://ideas.repec.org/a/eee/aosoci/v26y2001i1p25-37.html). Earley 2001 trained novice auditors to recognise cue relationships in property valuation [M; details behind paywall] (https://www.jstor.org/stable/3068845).
- **Nonfinancial cross-checks.** Brazel, Jones & Zimbelman 2009 found that fraud firms showed a significantly larger gap than their honest competitors between revenue growth and growth in hard-to-fake nonfinancial measures, such as store count, headcount and capacity [M, archival] (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=886545). This is lateral reading inside a filing: check the figure management controls against one it does not.
- **What regulators see going wrong.** A PCAOB staff paper lists skepticism failures found in inspections: deferring to management's supposed expertise; relying on asking management instead of getting other evidence; failing to weigh evidence that contradicts the conclusion; and accepting management's calculations without checking the underlying data. It adds that time pressure pushes auditors toward evidence that is easy to get and toward "confirming evidence without adequately considering contrary evidence" [S, regulator] (https://pcaobus.org/News/Events/Documents/11292017-SAG-meeting/Professional-Skepticism-Briefing-Paper.pdf ; Practice Alert 10: https://pcaobus.org/standards/qanda/12-04-2012_sapa_10.pdf).
- **A reality check on how fraud is actually found.** The ACFE 2024 Report to the Nations covers 1,921 cases. Tips uncovered 43% of them. Financial-statement fraud was only 5% of cases but had the highest median loss, $766,000. The typical fraud ran 12 months before it was caught [M, practitioner survey] (https://legacy.acfe.com/report-to-the-nations/2024/). Reading the numbers finds some frauds. Tips, whistleblowers and field checks find many more. That is why short sellers leave the filing.

### 2d. Screening models as teaching tools

- **Beneish M-score.** Eight ratios: receivables vs sales (DSRI), gross margin, asset quality, sales growth, depreciation, SG&A, leverage and accruals. It was estimated on 74 companies caught manipulating by the SEC between 1982 and 1992. On a holdout sample of 24 manipulators and 624 controls, it caught about **half** of manipulators before they were discovered, while wrongly flagging about 7.2% of honest companies, at the error-cost ratios Beneish considered most relevant to investors. Beneish himself warns that error rates are large and that a flag calls for further investigation, not a verdict [M] (https://www.calctopia.com/papers/beneish1999.pdf). Some websites quote "76% accuracy". That figure did not match the paper's holdout results and should not be used.
- **The Cornell–Enron story.** In 1998, Cornell MBA students ran an early version of the model on Enron, flagged likely manipulation and rated it a Sell, while Wall Street analysts were still recommending Buy [S, widely repeated] (https://en.wikipedia.org/wiki/Beneish_M-score). It is a strong hook for motivation. It is a single case, not evidence that the method works.
- **Dechow F-score.** Built from 2,190 SEC enforcement releases (1982–2005). It looks at accrual quality, performance, nonfinancial measures, off-balance-sheet activity and market signals [M] (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=997483).
- **Why these suit E12.** With 7.2% false positives and a low base rate of manipulation, most flagged companies are *not* manipulators. That is a natural-frequency exercise built into the tool: "Of 1,000 companies, if 10 manipulate, the model catches about 5, and also flags about 71 honest ones." (These are illustrative numbers built from the paper's rates, marked CALCULATED.) It is the cleanest way to teach what a red flag does and does not prove.

### 2e. Perceptual learning (Kellman) as a training design

- **The design.** Perceptual learning modules (PLMs) use many short classification trials. The surface features vary while the underlying structure stays constant, and each answer gets feedback. Adaptive versions retire a category once the learner is both accurate and fast.
- **Maths.** Effect sizes were 0.14–0.48 across modules. Gains were still present a year later (0.31 and 0.21 for two cohorts) [M] (https://kellmanlab.psych.ucla.edu/files/massey_ies_pl_mtg_poster_2016.pdf).
- **Medicine.** A dermatology module improved medical students' classification with average training under 30 minutes, and the gain held a year later. ECG training roughly doubled fluency [M, as summarised by the lab] (https://kellmanlab.psych.ucla.edu/research/perceptual-and-adaptive-learning-in-medicine/).
- **Skin-lesion classification.** n=122 novices. Every adaptive perceptual learning condition beat a 50-minute video lecture, with reported effect sizes of d = 2.24–2.68 [M] (https://pmc.ncbi.nlm.nih.gov/articles/PMC10764053/).
- **In finance and accounting:** I found **no** published perceptual-learning study on reading financial statements. Applying it here is an extrapolation.

---

## 3. How the best courses and practitioners structure it

| Source | What is taught | How it is taught | Tag + URL |
|---|---|---|---|
| Schilit, *Financial Shenanigans* (4th ed.) | Four families of tricks: earnings manipulation, cash-flow tricks, key-metric tricks, acquisition accounting | A taxonomy with case examples for each trick. The reader learns categories, then recognises them in new companies | [S] https://www.mheducation.com/highered/mhp/product/financial-shenanigans-fourth-edition-how-detect-accounting-gimmicks-fraud-financial-reports.html |
| O'glove, *Quality of Earnings* (1987) | Receivables, inventory, cash flow vs profit, book vs tax earnings. Do not take the shareholder letter at face value | Read the primary documents yourself. Compare the story with the statements | [S] https://www.goodreads.com/book/show/1758518.Quality_of_Earnings |
| CFA Program, Financial Reporting and Analysis | A six-level quality ladder: GAAP, useful and sustainable → GAAP but sustainable? → within GAAP but biased choices → within GAAP but "earnings management" → non-compliant → fictitious transactions | Place a company on the ladder. Warning-sign lists. Practice items | [S] https://analystprep.com/cfa-level-1-exam/financial-reporting-and-analysis/spectrum-financial-reporting-quality/ |
| Jim Chanos, Yale SOM "Financial Fraud Through History" | Repeating patterns: larger-than-life CEO, weak board, loyalty culture, conflicts of interest, investor "willful ignorance", unsustainable margins, footnotes | Eight 3-hour sessions of historical cases (Kreuger, Lincoln S&L, Enron, AIG, Lehman, Tyco, WorldCom). Students act as "expert witness" groups. Take-home final analysing a fraud of the student's choice | [S] https://www.yalealumnimagazine.com/articles/3737-the-fraud-detective ; https://www.thekeyexecutives.com/2021/03/30/yale-alum-and-short-selling-icon-jim-chanos-teaches-next-generation-of-fraud-finders/ |
| Muddy Waters (Carson Block) | Verify the claimed assets physically | Site visits and document checks. In the Sino-Forest case: land titles, timber volumes, certificates | [S] https://en.wikipedia.org/wiki/Muddy_Waters_Research |
| Hindenburg (Nate Anderson) | Accounting irregularities, bad actors, undisclosed related parties, hidden regulatory problems | "Hard-to-find information from atypical sources": whistleblowers, former employees, public records. Fundamentals are the starting point, not the edge. Anderson said in 2025 that he would open-source the method | [S] https://hindenburgresearch.com/about-us/ |
| ACFE / CFE exam | Four areas: financial transactions and fraud schemes, law, investigation, prevention | A body-of-knowledge manual plus an exam. Heavy on scheme categories | [S] https://www.acfe.com/cfe-credential/about-the-cfe-exam/exam-blueprint |
| Teaching cases: HBS "Dan McCrum – Unmasking Wirecard" (2023); AAA *Issues in Accounting Education* Satyam case | Journalists, short sellers and auditors (Wirecard). Confirming cash and receivables, related parties, tone at the top (Satyam) | Case discussion with teaching notes | [S] https://www.hbs.edu/faculty/Pages/item.aspx?num=64958 ; https://publications.aaahq.org/iae/article/29/3/419/7908/Satyam-Fraud-A-Case-Study-of-India-s-Enron |
| Buffett, 2002 Berkshire letter | Three warnings: beware weak accounting; "unintelligible footnotes usually indicate untrustworthy management"; distrust companies that trumpet earnings projections. "Seldom just one cockroach" | Advice drawn from his own reading practice | [S] https://elischolar.library.yale.edu/cgi/viewcontent.cgi?article=6826&context=ypfs-documents |
| Columbia Applied Value Investing | A full company view, ending in a buy or sell call | About 40 students write five full investment memos, then present to outside fund managers. Applicants write a two-page long/short memo | [S] https://business.columbia.edu/heilbrunn/curriculum-courses/valueinvestingprogram |
| Calling Bullshit (Bergstrom & West, UW) | Plausibility and Fermi checks, causality, base rates, Simpson's paradox, misleading charts, Goodhart's law, publication bias | Twelve weekly topics, each tied to a case. Capstone: a one-week "bullshit inventory" of the student's own encounters | [S] https://callingbullshit.org/syllabus.html |
| Harford, *How to Make the World Add Up* / *The Data Detective* | Ten rules, including: search your feelings, avoid premature enumeration (know what is being counted), step back, get the backstory, ask who is missing, don't take statistical bedrock for granted. Golden rule: be curious | Narrative book with worked stories | [S] https://www.goodreads.com/en/book/show/201280067-how-to-make-the-world-add-up |
| FT Chart Doctor / Visual Vocabulary (Alan Smith) | Which chart suits which relationship. How axes mislead | Reference poster, columns, an FT-for-schools pack | [S] https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary |
| Stanford Civic Online Reasoning | Three questions: who is behind this, what is the evidence, what do other sources say. Lateral reading, click restraint | Short explicit lessons on real, live content. Modelling ("cognitive apprenticeship"). Formative assessment | [M, see §2a] https://journals.sagepub.com/doi/full/10.1177/23328584231176451 |

**The shared structure across the strongest practitioners:**
1. Learn a **taxonomy** of known tricks (Schilit, CFA ladder, ACFE).
2. Practise on **real cases**, including ones where the answer is later known (Chanos, Wirecard, Satyam, Cornell–Enron).
3. **Cross-check the company's number against one it does not control**: nonfinancial measures, site visits, former employees, other sources (Brazel, Muddy Waters, Hindenburg, lateral reading).
4. **Commit to a written call** that someone else challenges (Columbia memos, Chanos expert-witness groups).

---

## 4. Methods graded, and what each changes in a 25-minute solo session

Grading rules. **Strong** means a randomised or controlled study in a related domain showing a sizeable effect. **Moderate** means a controlled study with gaps (no sample size, lab only, or a neighbouring domain), or consistent practice across many expert programmes. **Weak** means expert statement or self-report only.

**Who does the thinking** (learner priority): **L** = Faiz produces the reasoning; the AI only chooses the material, checks it, and compares his answer with an expert's. **AI** = the AI produces the reasoning for him. **Mixed** = it depends on how the step is run; the safe way to run it is stated. Both extremes failed in FaizOS before: the AI doing his reasoning, and open-ended investigation with no structure. So every method below keeps a fixed task and a fixed standard, but the answer always comes from Faiz first.

| # | Method | Grade | Why | Who does the thinking | What it changes in 25 minutes |
|---|---|---|---|---|---|
| 1 | **Explanatory feedback on every classification** (why the right label is right, and why his label was wrong) | Strong | Bonner & Walker 1994: explanatory feedback beat outcome-only feedback. Kellman PLMs build it in | L, then AI checks. Risk: if the tutor explains before Faiz commits, the AI is thinking for him. Explanation comes only after his answer, and is set against his own stated reason | The tutor never says just "correct" or "wrong". Every item gets a one- or two-sentence reason tied to the standard, given after he answers |
| 2 | **Many short, varied classification trials** (perceptual learning) | Strong in medicine and maths. Untested in finance | Kellman: large and lasting gains from under 30 minutes of training. No accounting study exists | L. The AI picks the items; Faiz labels them | 8–12 quick items per session: sentences from 10-Ks, earnings calls, SBP/PBS releases, chart snippets. Surface varies, labels repeat |
| 3 | **Lateral reading: check the claim against a source the claimant does not control** | Strong (RCT, n≈500) for web sources. Moderate for finance, by analogy with Brazel | Wineburg 2022; Brodsky n=87; Brazel 2009 | L. Faiz names the check source himself. **Flag:** the AI fetching and verifying for him would be AI thinking | For every key number, Faiz names the outside or nonfinancial figure that would confirm or break it |
| 4 | **Re-represent as natural frequencies** | Strong | Sedlmeier & Gigerenzer 2001: bigger gains that lasted longer than rule training | L. Faiz builds the "out of 1,000" table. **Flag:** the AI doing the conversion for him defeats the method | Any "the model flags X" or "Y% of..." claim gets turned into "out of 1,000..." before he judges it. This targets E12 directly |
| 5 | **Divergent, then convergent explanation** | Moderate (controlled experiment, sample size not retrieved) | Plumlee et al. 2015 | L. The AI adds missing explanations only after Faiz's list is done, labelled "expert additions" | For one anomaly per session: list 3 or more explanations (innocent and not), then rule them out with evidence |
| 6 | **Base rates and comparison classes before judging** | Strong (forecasting) | GJP CHAMPS KNOW: 6–12% better Brier scores from under an hour of training | L. Faiz picks the comparison class; the AI supplies the data he asks for | Ask "compared with what: peers, last year, the industry?" before any "this is high/low" |
| 7 | **Calibration: state confidence, then score it** | Moderate. The GJP part is measured; the Hubbard part is vendor self-report | Tetlock/Mellers; Hubbard [R] | L. The AI only keeps score | He gives each call a 50–95% confidence. The session ends with his hit rate at each confidence level |
| 8 | **Taxonomy of tricks** (Schilit, CFA ladder, Beneish variables) | Moderate | Standard in expert programmes. Hammersley: fraud knowledge comes mostly from training | Mixed. Taught by the AI, but only *after* Faiz has tried to spot the trick himself. A lecture delivered first would be AI thinking | One named trick per session, taught after his own attempt |
| 9 | **Cases with known outcomes** (Enron, Wirecard, Satyam) | Moderate as practice. Its effect on skill has not been measured | Chanos, HBS, IAE | L. Faiz reads blind and makes the call; the AI reveals the outcome and the expert's reading afterwards | He reads a pre-scandal excerpt blind, makes a call, then sees what happened. Hindsight is removed by design |
| 10 | **Written call challenged by someone else** (memo, pitch) | Weak to moderate. Universal in practice, not measured | Columbia AVI, Chanos | L writes; the AI argues the other side | Two sentences: "What this proves / what it does not. Which way it bends my decision." The tutor argues the other side |
| 11 | **Checklists of surface features** (CRAAP-style) | Weak, and possibly harmful | The McGrew & Breakstone paper names checklists as the thing its lessons replace. Brodsky found trust in ".org" was a misconception | L, but shallow | Avoid. Do not reward "it has a logo / it's an official PDF" |
| 12 | **General "be skeptical" exhortation** | Weak | Nelson and the PCAOB both show skepticism is situational. The PCAOB keeps finding failures despite the reminders | Neither: no task | Replace with specific moves (items 3–6) |
| 13 | **Screening scores as verdicts** | Weak as a verdict. Useful as a teaching device | Beneish: about 50% of manipulators caught, 7.2% false positives | **AI/tool.** If the score is computed and handed over, the thinking is outsourced. Faiz computes one or two components himself and interprets them | Use M-score components as things to look at, and always put the false-positive count next to them |
| 14 | **AI summary of the filing** ("here are the key points and red flags") | Weak for learning. No study supports it, and it removes the skill being trained | None | **AI. Do not use in training.** It may be used only after his own reading, as the "expert comparison" | Never at the start of a session |
| 15 | **Open, unstructured "go investigate this company"** | Weak for a novice. No standard means no feedback, and FaizOS history shows it failed | Contrasts with every structured programme above (fixed tasks, a gold standard, feedback) | L, but with no standard to check against | Replace with fixed tasks and gold labels. Open investigation only as an occasional capstone, as in the Chanos take-home |

---

## 5. Recommended 25-minute session shape

Each step is traced to its source. Built for chat, solo, with an AI tutor.

**0:00–0:03. Context first (the backstory).**
The tutor names the document: who published it, why, when, and for whom. For example: "This is from a PSX-listed cement maker's analyst call. Management wants the share price up before a rights issue."
*Traces to:* Harford's "get the backstory" [S]; the Civic Online Reasoning question "who is behind this?" [M]; Faiz's own need for full context.

**0:03–0:05. Predict and commit.**
Before the drill, Faiz says in one line what he expects to find, and how confident he is.
*Traces to:* calibration training in the GJP and Hubbard [M/R]; commit-then-check as in the Columbia memos and Chanos's expert-witness groups [S].

**0:05–0:13. Classification drill, about 10 items.**
Each item is one sentence, number or chart from real material. Mix 10-K and MD&A lines, earnings-call remarks, SBP monetary policy statements, PBS releases, a deck slide and a news line. For each one Faiz gives three things:
(a) the **evidence label** (see below);
(b) **bias direction**: who produced the number, and which way their incentive would push it;
(c) **what it would prove** if true, in one line.
The tutor gives explanatory feedback straight away, one or two sentences per item.
*Traces to:* Kellman's PLM design (many short varied trials with feedback) [M]; Bonner & Walker on explanatory feedback [M]; rater-style classification against a standard.

**0:13–0:20. One deep anomaly.**
Show a pair of numbers that do not fit together. Examples: revenue +30% while store count is +5% and headcount is flat (Brazel); receivables growing faster than sales (Beneish DSRI); operating cash flow lagging profit (O'glove, Schilit).
Faiz first lists at least three explanations, innocent and guilty (divergent). He then eliminates them using what is in the document, or names what he would need to see (convergent).
The tutor then turns any screening claim into natural frequencies: "out of 1,000 firms with this pattern, how many are actually manipulating?"
*Traces to:* Plumlee et al. 2015 [M]; Brazel 2009 [M]; Beneish 1999 [M]; Sedlmeier & Gigerenzer 2001 [M]; Hammersley on combining cues [S].

**0:20–0:23. The lateral check and what is missing.**
Faiz answers two questions. Which source that management does not control would confirm or break this: a regulator filing, SBP or PBS data, supplier or customer disclosures, a site-level figure? What number *should* be here and is not?
*Traces to:* Wineburg's lateral reading [M]; Harford's "ask who is missing" [S]; the PCAOB finding that auditors fail to look for contradicting evidence [S]; the Hindenburg and Muddy Waters method [S]; Buffett on unintelligible footnotes [S].

**Where the AI would be thinking for him (flags for the session designer).** Setting the context at 0:00 is the only step where the AI talks first, and it gives only facts about who made the document, never a reading of it. At no point does the AI summarise the document, list its red flags, or state what a number proves before Faiz has answered. In every step the order is the same: Faiz answers, the AI checks against the gold standard, then the AI shows the expert reading for comparison. If Faiz stalls, the tutor gives a narrower question ("look at receivables vs sales"), not the answer.

**0:23–0:25. Score and log.**
The tutor reports three things. Label accuracy against the gold labels. Calibration (hit rate at each confidence level). The confusions that keep coming back (for example ESTIMATE vs FORECAST). Missed items go into a spaced-review queue for the next session. Once a category is fast and accurate, it is retired.
*Traces to:* Kellman adaptive retirement (accurate *and* fast) [M]; calibration scoring [M].

### Using the database's evidence labels as the training standard

The nine labels (OBSERVED / REPORTED / ESTIMATE / FORECAST / ASSUMPTION / CALCULATED / INFERENCE / HYPOTHESIS / OPINION) work as a rater rubric, the same way radiology trainees classify against a fixed list of findings. How to run it:

1. **Write a one-line definition and a "default bias question" for each label.** The bias question is what drives E12:
   - OBSERVED: seen or measured directly by someone independent. *Ask: how was it measured, and by whom?*
   - REPORTED: stated by an interested party, such as management figures in a filing. *Ask: which way does the reporter gain? Usually toward good news.*
   - ESTIMATE: a present value that needs judgement (fair value, provisions, useful lives). *Ask: whose judgement, and which way would they lean?* This is the CFA ladder's "biased choices" level.
   - FORECAST: a claim about the future. *Ask: what was their track record? Company guidance tends to lean optimistic.* Buffett warns against firms that trumpet projections.
   - ASSUMPTION: an input taken as given (discount rate, growth rate). *Ask: what happens to the answer if it moves 20%?*
   - CALCULATED: derived from other numbers. *Ask: check the inputs' labels. A calculation is only as good as its weakest input.* "Adjusted EBITDA" is CALCULATED from REPORTED figures plus ASSUMPTION add-backs.
   - INFERENCE: a conclusion drawn from evidence. *Ask: what else could explain it?* Use the divergent–convergent step.
   - HYPOTHESIS: a proposed explanation not yet tested. *Ask: what would test it?*
   - OPINION: a judgement of value or preference. *Ask: who holds it, and do they have a stake?*
2. **Build gold-label items from real text,** and include deliberately hard **confusion pairs**:
   - REPORTED vs OBSERVED (a management-stated plant capacity vs a regulator's inspected figure);
   - ESTIMATE vs FORECAST;
   - INFERENCE vs HYPOTHESIS vs OPINION;
   - CALCULATED figures that hide an ASSUMPTION.
   Perceptual learning works by contrast: same surface, different label, and different surface, same label.
3. **Allow two labels where the text really supports two** (for example REPORTED + ESTIMATE for a management fair-value figure). Score Faiz's agreement with the gold label, as inter-rater agreement is scored.
4. **Always pair the label with direction and meaning.** A correct label with no bias direction and no "what it proves" line counts as half credit. The goal is E12, not tagging for its own sake.
5. **Track per-label accuracy and speed over sessions.** Retire a label when it is reliably accurate and quick. Keep feeding in the confusion pairs.

---

## 6. Gaps and honest caveats

- **No controlled study trains financial-statement red-flag spotting with perceptual-learning methods.** Section 5 carries over results from medicine, maths and web credibility. Treat it as a hypothesis to test on Faiz: log accuracy and speed per session.
- **Most forensic-accounting teaching (Schilit, Chanos, ACFE, case studies) has no measured learning outcome.** It is expert practice, graded [S].
- **Several audit experiments** (Plumlee 2015, Bonner & Walker 1994, Knapp & Knapp 2001, Earley 2001) were only reachable as abstracts. Their sample sizes and effect sizes are not given here.
- **The web-literacy gains may not last and may not transfer.** Guess et al. found no effect in rural India and no persistence in India. Faiz is in Pakistan, and his material (PSX filings, SBP and PBS releases, Urdu and English business press) differs from the US study settings.
- **Screening models have real error rates.** Beneish's holdout caught about half of manipulators, and the sample is from 1982–1992 US firms. Dechow's is 1982–2005. Neither is validated on PSX companies in what I found.
- **Calibration evidence beyond the GJP is vendor self-report (Hubbard).**
- **I found no study on training people to read central-bank or statistics-office releases** (revisions, seasonal adjustment, base effects). Harford, Calling Bullshit and the FT Chart Doctor cover the ideas only as expert advice.
- **Sedlmeier & Gigerenzer percentages** came from secondary summaries plus the abstract. Check them against the full text.
- **Hindenburg's promised open-source methodology** was announced in January 2025. I could not confirm whether it was published.

---

## Pages to open in the browser

These blocked WebFetch (403 error, paywall, or an unreadable PDF), or need the full text to confirm numbers:

- Wineburg et al. 2022 full text, for the effect size: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3936112
- McGrew & Breakstone 2023 (SAGE returned 403; the ERIC PDF only partly read): https://journals.sagepub.com/doi/full/10.1177/23328584231176451
- Kellman 2010 PLMs in mathematics (Wiley returned 403): https://onlinelibrary.wiley.com/doi/full/10.1111/j.1756-8765.2009.01053.x
- Kellman et al. 2018, perceptual and adaptive learning in medicine (PubMed showed only a cookie wall): https://pubmed.ncbi.nlm.nih.gov/30091650/
- Sedlmeier & Gigerenzer 2001 full PDF, results tables: https://www.apa.org/pubs/journals/releases/xge-1303380.pdf
- Plumlee, Rixom & Rosman 2015, for sample size and effects: https://publications.aaahq.org/accounting-review/article-abstract/90/1/351/3693/Training-Auditors-to-Perform-Analytical-Procedures
- Bonner & Walker 1994: https://www.proquest.com/scholarly-journals/effects-instruction-experience-on-acquisition/docview/1301312110/se-2
- Knapp & Knapp 2001: https://ideas.repec.org/a/eee/aosoci/v26y2001i1p25-37.html
- Earley 2001: https://www.jstor.org/stable/3068845
- Brazel, Jones & Zimbelman 2009 full text: https://onlinelibrary.wiley.com/doi/full/10.1111/j.1475-679X.2009.00349.x
- PCAOB Staff Audit Practice Alert 10: https://pcaobus.org/standards/qanda/12-04-2012_sapa_10.pdf
- Berkshire 2002 letter, original PDF (did not parse): https://www.berkshirehathaway.com/letters/2002pdf.pdf
- Kozyreva et al. toolbox, evidence tables: https://interventionstoolbox.mpib-berlin.mpg.de/
- Chanos Yale syllabus: https://www.studocu.com/tw/document/soochow-university-taiwan/financial-management-ii/james-chanos-financial-fraud-a-forensic-approach-spring-2-2015/61682650
- HBS Wirecard teaching note: https://www.hbs.edu/faculty/Pages/item.aspx?num=64958
- Hurtt et al. 2013 skepticism synthesis: https://www.researchgate.net/publication/275944454
