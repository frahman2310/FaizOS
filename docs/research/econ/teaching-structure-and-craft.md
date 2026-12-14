# How economics, finance and business are taught: structure and craft

Researched 2026-09-24 for FaizOS's business-acumen track. Learner: Faiz, Pakistan-based finance
student, learns alone from an AI tutor in chat, one step per message. He wants the full picture and the
problem before any question, no jargon, short files, his own thinking engaged, and worked examples with
full workings for applied skills.

This file does not repeat general learning science (Khan videos and hints, 3Blue1Brown, Math Academy,
Brilliant, CS50, Karpathy are covered in `docs/research/teaching-methods.md` and the curricula files).
It covers only how economics, finance and business are taught, and how their best explainers explain.

**Evidence tags.** [M] measured, with n and effect where known. [S] stated by the provider or author,
not tested. [R] self-report by learners or a platform's own numbers. [U] my background knowledge, not
confirmed this session; check before relying on it. Saved source texts are in
`private/research-base/econ/teaching/`.

**One rule runs through the whole file (added at the learner's request).** The system must build Faiz's
thinking, not do it for him. Every technique below is marked **L** (the learner produces the reasoning:
predicts, explains back, derives, estimates, writes, builds) or **T** (the teacher explains). The best
evidence in this field keeps landing on the L side, and several platforms have built explicit guards
against the tutor or the tool doing the thinking. Section 3 lists those guards.

---

## The short version

1. The best-evidenced econ courses start from a real problem or real data, not from a definition.
   CORE's *The Economy* is the clearest case, and it has the best outcome evidence in the field: students
   taught with it scored 0.26 standard deviations higher in all later subjects at La Trobe (n = 4,608)
   [M].
2. Letting learners *do* the economics before hearing the theory works. Classroom experiments raise
   scores on the standard economics test (TUCE), and one small study found that running the experiment
   *before* the lecture added 5.4 points on a 20-point exam question (about 60 students) [M].
3. Instant-feedback homework with unlimited retries can backfire. In one study it raised homework scores
   but *lowered* exam scores by about 2 points (n = 504) [M]. Students guess and retry instead of
   thinking. Feedback must not be a guessing loop.
4. The best explainers share a shape: a real event or puzzle first, a plain mechanism second, numbers
   that the reader could rebuild third, the limits last. Damodaran, Buffett, Levine, Thompson and Planet
   Money all do versions of this.
5. For Faiz: every unit should open with a situation and his own prediction, then a fully worked example,
   then faded practice where he writes the reasoning, then a cold check a few days later. The tutor
   explains *after* his attempt and compares against it.

---

## Part 1. Teaching structure: one unit, start to finish

### 1.1 Khan Academy economics and finance

**Unit shape.** A course (for example AP Macroeconomics, or Finance and Capital Markets) is split into
units, units into lessons. A lesson is a few short videos or articles, often a lesson summary article,
then a practice exercise. Units end in a unit test; the course ends in a course challenge. [U: I could not
load Khan course pages this session because they render with JavaScript; confirm the lesson-summary and
4-question practice pattern in the browser.]

**Introduction and example.** Sal Khan's finance videos introduce a concept by drawing a concrete case on
a blackboard as he talks: a balance sheet for a made-up bank, a house bought with a mortgage, a company
with a few shares. The example comes first and the definition falls out of it. [U]

**Practice items and feedback.** Practice exercises are mostly multiple choice or numeric entry. Each item
has step-by-step hints; the learner can reveal them one at a time. [U: Khan has long treated using a hint
as not getting the question right for mastery purposes; confirm.]

**Mastery rules.** Four levels per skill: Attempted, Familiar, Proficient, Mastered. Each skill is worth
100 points: Familiar 50, Proficient 80, Mastered 100. To go from Familiar to Proficient you must get
*all* questions on that skill right in an exercise, quiz, test or challenge. Levels also fall: at
Mastered, scoring 70 to 99% on an exercise drops you to Proficient; under 70% drops you to Familiar. [S]
(support.khanacademy.org/hc/en-us/articles/5548760867853; the page refused WebFetch, so these rules come
from search-result text of that page.)

**Spacing and review.** Mastery Challenges are 6 questions covering 3 skills. They unlock only when you
are Familiar on at least 3 skills, Proficient on at least 1, and at least 12 hours have passed since the
last one. [S] (support.khanacademy.org/hc/en-us/articles/360037494231-What-are-Mastery-Challenges). So the
spacing is built into the unlock rule, not left to the learner.

**Evidence.** Khan reports that 30+ minutes a week is "associated with better learning outcomes" and that
the share of skills at Proficient or above correlates with MAP Growth maths scores. [R, correlational, n
not given] (blog.khanacademy.org/why-khan-academy-will-be-using-skills-to-proficient-to-measure-learning-outcomes/).
I found no measured study of Khan's *economics or finance* content specifically.

**Khanmigo (the AI tutor).** Designed not to hand over answers. Sal Khan: it "will instead ask the student
what *they* think is the first step to solving the problem and then go from there." [S]
(freethink.com/consumer-tech/khanmigo-ai-tutor). It also flags pastes of 15+ words and shows teachers the
conversations [S] (same source). The weakness: a September 2026 report says students often pushed for
direct answers and disengaged from the questioning, but the summary I could fetch gave no n or numbers
[R] (efinstitute.org/2026/09/khanmigo-ai-tutor-faces-low-student-engagement-in-math/).

**What to take for Faiz.** The mastery ladder is useful because it *falls* as well as rises, and because
Proficient requires a clean run, not an average. The review unlock rule (only after some mastery, and
spaced by time) is simple and copyable. Khanmigo's lesson is double: withholding answers protects
thinking (L), but questioning alone fails when the learner has nothing to reason with. Faiz's stated
preference, "problem and full context first", is the fix: give the context, then ask.

### 1.2 Marginal Revolution University (Cowen and Tabarrok)

**Unit shape.** Principles of Microeconomics has 13 sections, from Introduction through supply and
demand to monopoly, price discrimination and asymmetric information. Each topic is short videos, then
practice questions, plus some interactive modules [S] (learn.mru.org/courses/principles-of-microeconomics).
Teachers get unit plans, lesson plans and assessments; the videos pair with their textbook *Modern
Principles* and the Achieve homework system [S] (mru.org, search results).

**Introduction and example.** Titles show the method: "I, Rose" (the invisible hand told through the
supply chain of a single rose), "Rent Control in Mumbai" (a price ceiling seen in one real city) [S]
(learn.mru.org). The concept arrives inside a specific object or place.

**Practice and feedback.** Short multiple-choice questions after each video, with explanation of the
answer [U: confirm format in browser]. "Office Hours" videos are a second pass where an instructor works
a problem step by step, for example an elasticity calculation or a game-theory problem [S]
(learn.mru.org). That is a worked example offered after the concept video, for learners who got stuck.

**Mastery and spacing.** No public mastery model for self-learners; teachers set it through Achieve. [U]

**Evidence.** I found no measured outcome study of MRU itself.

**What to take.** The two-pass structure: concept video (T), then attempt (L), then an Office Hours
worked solution for the learner who missed (T, but *after* the attempt).

### 1.3 CORE Econ, *The Economy 2.0*

**Unit shape.** 10 microeconomics and 10 macroeconomics units. The ebook has interactive questions with
instant feedback, interactive charts, step-by-step figures, videos and pop-up definitions [S]
(books.core-econ.org/the-economy/). CORE says the book is "motivated by real-world problems and
real-world data" [S] (same page).

**How a concept is introduced (a real section).** Section 2.10, "Escaping the Malthusian trap":
- Opens with a situation: conditions in 18th-century Britain that pushed firms to adopt new technology.
- Shows data first: Figure 2.17, real wages and population in England before and after 1800.
- Then walks a causal chain as a step-through figure (2.18a to f): continuous technological revolution,
  urban unemployment, new opportunities, workers' power, escape from the Malthusian trap. Each step is
  its own frame with a caption, so the learner sees one link at a time.
- **Question box** (Question 2.10): four statements about the data; the learner picks, and each option
  has its own explanation of why it is right or wrong.
- **Exercise box** (Exercise 2.13): open questions to think or write about, such as why private
  property matters for technological progress. No auto-marking.
- An embedded short video of an economist, then a summary paragraph.
[S] (books.core-econ.org/the-economy/microeconomics/02-technology-incentives-10-malthusian-trap.html)

Unit 1 of the book opens on the "hockey stick" chart of GDP per person since the year 1000 and only then
introduces the production function and the Malthusian model to explain the flat part [S] (search
summary of core-econ.org/the-economy-2-0-microeconomics-unit-1/; the page itself is teacher-login).

**Doing Economics (the data companion).** Each empirical project uses real data on a policy problem, is
split into 2 or 3 parts with stated learning objectives, and can be done in Excel, R, Google Sheets or
Python. Hard steps have walk-throughs: videos and annotated screenshots for Excel, explained code for R.
Solutions exist for all projects but are "not model answers" for the interpretive questions [S]
(books.core-econ.org/doing-economics/book/text/0-5-note-to-instructors.html).

**Practice types.** Three layers: closed Question boxes with per-option feedback (check), open Exercise
boxes (L, write), and data projects (L, build).

**Mastery and spacing.** No built-in mastery or spacing for self-learners. [U]

**Evidence, the best in this file.**
- Cardak, O'Keefe, Tong and Walker (La Trobe University, Australia). Same university, same semester;
  students in some degrees took CORE, others took a Mankiw-based course. Difference-in-differences.
  Average marks in *all later subjects* were 0.26 standard deviations higher for CORE students; +0.25
  for business school subjects; economics +0.24, accounting +0.30, finance +0.26, management +0.24;
  marketing smaller and not significant. n = 4,608 students. [M]
  (core-econ.org/wp-content/uploads/2024/11/Testing-a-new-approach-to-teaching-introductory-economics.pdf).
  The authors' own limit: they cannot tell whether the gain comes from content, teaching design or
  something else.
- UCL: the first CORE cohort did better in second-year micro, macro and econometrics than the last
  pre-CORE cohort: more firsts and upper seconds, fewer thirds, fewer macro fails [M, but cohort
  comparison, no significance tests, per Cardak et al.] (core-econ.org/case-studies/university-college-london-2/).
- Uruguay (Araya et al. 2026): no difference in pass or dropout rates or later course performance; CORE
  students 18% more likely to say the course helped their professional development [M for grades, R for
  the 18%] (core-econ.org/research-on-core/).
- Japan (Tokumaru 2024): better economic literacy, engagement and ability to apply economics to
  real-world problems than a standard textbook [M, numbers not on the summary page] (same source).
- I did not find a published Sciences Po or Bristol outcome study; Sciences Po describes adopting CORE
  but gives no outcome numbers [S] (sciencespo.fr/en/news/news/core-a-different-way-to-study-economics/3625).

**What to take.** Data or a real event first, then the model that explains it. Causal chains shown one
link at a time. Per-option feedback on closed questions. Open questions left open, with "not model
answers" guidance so the learner compares rather than copies.

### 1.4 HBS Online CORe and Financial Accounting

**Unit shape.** Three courses (Business Analytics, Economics for Managers, Financial Accounting), taught
through cases rather than lectures. Material is gated and paced by quizzes so learners move as a cohort.
Same 170 hours of content whether spread over 8 or 18 weeks. In-person final exam originally [S]
(blog.accepted.com/hbxcore-teaching-the-language-of-business/).

**Introduction and example.** Each concept is met inside a business situation with a protagonist who has
a decision to make; the concept is what you need to make the decision [S] (same source).

**Cold call (L).** At random, a learner gets a notification, a question appears, and they have 2 minutes
to write an answer. Only after that is the answer published to classmates to read and discuss [S]
(online.hbs.edu/blog/post/how-cold-calls-make-learning-with-hbx-unique). The order matters: you commit
your own answer before you see anyone else's.

**Peer learning.** Contextual "peer help" on each page; learners report learning how to phrase ideas and
use terms by reading classmates' answers [R] (online.hbs.edu cold-call post).

**Completion.** 85% of the first cohort completed, stated by faculty chair Bharat Anand, who credited
both paid tuition and the interactive, social design [R, platform-stated]
(thecrimson.com/article/2014/11/4/hbx-expansion-completion-rate/). No learning-outcome study found.

**What to take.** Cold call is the cleanest "learner first" device in business teaching: forced, timed,
written commitment before any model answer. A solo AI tutor can copy it: ask for a two-line answer,
then show how an expert or a peer would answer, and compare.

### 1.5 Coursera Yale "Financial Markets" (Robert Shiller)

**Unit shape.** 7 modules, about 28 hours, 110+ videos, 26 graded assignments, a final exam and a project
on the financialisation of housing [S/R, platform page] (coursera.org/learn/financial-markets-global).
Formats: straight lectures, "Chalk Talk" explanations, "Salon" discussions on topics like bubbles and
regulation, and interviews with practitioners (e.g. Roger Ferguson) [S] (same).

**Evidence.** 2,430,524 enrolled, 4.8 of 5 from 32,308 reviews [R, platform numbers]. No learning study.

**The Yale original (ECON 252).** 23 lectures; guests David Swensen, Hank Greenberg (AIG), Laura Cha.
Assessment: two midterms (20% and 30%), problem sets 10%, final 40%. Shiller's exams are "roughly 50%
math and theory problems and 50% facts and general understanding questions about financial markets" [S]
(oyc.yale.edu/economics/econ-252).

**What to take.** Shiller's 50/50 split: every finance idea gets both a calculation and a "how does the
real institution work" question. Practitioner interviews show the idea being used.

### 1.6 MIT OCW 15.401 Finance Theory I (Andrew Lo)

**Unit shape.** A strict build-up: present value, then fixed income, equities, forwards and futures,
options, risk and return, portfolio theory, CAPM and APT, capital budgeting, efficient markets. Video
lectures, slides, problem sets with solutions, exams with answer keys, recitations [S]
(ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/).

**Practice.** Problem sets are the practice; recitations are worked examples by a TA [S]. The order
means every later tool (bonds, stocks, projects) is "present value applied to a different cash flow".

**Evidence.** None published for learning outcomes.

**What to take.** One master idea (present value) reused across every unit, so each new unit is a new
case of an old tool. For Faiz this is the spine for the finance side.

### 1.7 Corporate Finance Institute (FMVA) and Wall Street Prep

**CFI FMVA.** 45 courses: 15 required, at least 3 electives, 9 optional prep. Videos plus Excel
exercises and downloadable models. Every course ends in an exam with multiple choice, fill-in-the-blank
and Excel-based questions; 80% to pass, unlimited retakes. Final exam needs 70% [S]
(corporatefinanceinstitute.com/certifications/financial-modeling-valuation-analyst-fmva-program/).
"Trusted by 3 Million" learners [R, platform].

**Wall Street Prep Premium.** 7 courses, 417 lessons, about 46 hours. The core method is build-along:
you "develop a 3-statement model completely from scratch", starting from Apple's real SEC filings, with
a template open beside the video. Certification requires passing the final exam of each of 6 courses
[S] (wallstreetprep.com/self-study-programs/premium-package/).

**Unit shape (both).** Watch a step, do the same step in your own spreadsheet, check against the
completed model, move on. Tests are Excel tasks with a right number.

**Evidence.** None published for learning outcomes.

**What to take.** Build-along is a worked example where the learner's hands do every step (L at the
level of doing, T at the level of deciding). The gap: the learner copies decisions rather than making
them. For Faiz, fade it: first build-along, then "here's the next line, you choose the assumption and
say why", then build alone.

### 1.8 Adaptive homework: Aplia, MindTap, Sapling, MyLab Economics

**Unit shape.** Chapter-aligned problem sets, often graphing items where you drag curves, with instant
feedback and sometimes retries. Aplia's "Grade It Now" gave up to three attempts per problem with
feedback after each [S] (Lee et al., aeaweb.org/conference/2010/retrieve.php?pdfid=339).

**Evidence (mixed to negative).**
- Trost and Salehi-Isfahani (Virginia Tech, classes of 547 and 135): students were randomly allowed to
  skip some Aplia assignments. Doing the homework was linked to about 0.3 to 0.6 more correct questions
  on that topic in the midterm, and no effect on the final [M]
  (aeaweb.org/conference/2010/retrieve.php?pdfid=227; draft paper).
- Lee, Courtney and Balassi (Saint Mary's College, n = 171): no difference in TUCE gains between Aplia
  and instructor-graded homework overall; A and B students on Grade It Now gained nearly 2 TUCE points
  more [M]. Their own survey: 90% of 58 students said Aplia helped, 73% preferred it [R]
  (aeaweb.org/conference/2010/retrieve.php?pdfid=339).
- Dolar 2018 (12 sections, n = 504): Grade It Now raised homework scores 4.2 points (5.8 for weaker
  students) but *lowered* midterm scores 2.2 points and final exam scores 2.4 points; final grade no
  different. Her reading: students gamed the retries and eased off on exams [M]
  (abacademies.org, "Does instant feedback on online homework assignments improve student learning").
- MyLab Economics and Sapling: I found no independent study this session. Pearson publishes efficacy
  reports [U]; open in browser.

**What to take.** The lesson is the most important structural warning in this file. Feedback that lets
you retry until green turns thinking into guessing, and students love it anyway (the 90% "it helped").
Feedback must come after a committed answer with reasoning, and a wrong answer should cost a
re-explanation, not just a retry.

### 1.9 Econ games, MobLab and classroom experiments

**Unit shape.** Learners play a market or game (a double auction, a public goods game, a Cournot
duopoly), the results are shown, the class discusses what happened, and the theory is introduced to
explain the results; often the game is replayed to show convergence [S]
(economicsnetwork.ac.uk/handbook/experiments/). MobLab runs these on phones [S] (moblab.com).

**Evidence.**
- Emerson and Taylor 2004: sections with eleven experiments had significantly higher TUCE gains than
  lecture sections; helped women close the gender gap and helped weaker students; no significant effect
  on course grades [M] (economicsnetwork.ac.uk handbook; researchgate summary).
- Dickie 2006: TUCE gains confirmed, but the benefit disappears when students are graded on how they
  do in the game [M] (economicsnetwork.ac.uk handbook).
- Ball, Eckel and Rojas 2006: better final exam marks, stronger for women and first-years [M] (same).
- Emerson and English 2016: more experiments, more learning, at a decreasing rate [M] (same).
- Li and Wong 2018 (Hong Kong PolyU, about 60 students): running an oligopoly experiment *before*
  teaching the theory raised scores on a 20-point oligopoly exam question by 5.4 points, after a
  selection correction [M, small n, voluntary participation]
  (files.eric.ed.gov/fulltext/EJ1198659.pdf).
- MobLab itself: only marketing claims ("students consistently rank MobLab as one of the most engaging
  aspects") [R] (moblab.com).

**What to take.** Experience first, theory second (L). Don't grade the play itself (Dickie). A solo
learner can play a paper version: "You are one of two cement makers in Punjab; choose your output; here
is what your rival chose; what's your profit?"

### 1.10 Crash Course Economics

35 episodes, from basics (specialisation, supply and demand) through money, trade, inequality and
behavioural economics to health care, tax and happiness [S] (thecrashcourse.com/topic/economics/). Fast
10-to-15-minute videos with an animated "Thought Bubble" segment [U]. No practice, no mastery, no
evidence. **Use:** orientation and hooks, never as the teaching unit.

---

## Part 2. Teaching craft: how the best explainers explain

Each entry: signature techniques, a concrete example, and whether the technique is L or T.

### Aswath Damodaran (NYU Stern)
- **Current event first.** Recent posts open with rising Treasury rates or a venture capitalist's tweet
  about growth versus profit, then build a framework, then the data [S] (aswathdamodaran.blogspot.com,
  Sep 2026). (T)
- **Story then numbers.** His "narrative and numbers" method: every valuation input must trace to a
  sentence of the story (large market, high margins, low reinvestment), and every story must show up in
  a number. [U, from his book *Narrative and Numbers*; confirm.] (T, and L when the reader rewrites the
  story)
- **Open spreadsheet.** He links the spreadsheet so readers can change the inputs and see a different
  value [S] (blog). (L)
- **"It depends", made precise.** "The right choice will depend on the firm", followed by the factors
  it depends on [S] (blog). (T)
- **Valuation of the month / live valuations.** He values a company in the news with full assumptions
  and a range, then revisits it later [U]. (T, becomes L if the learner does it first)
Example: faced with "should a startup chase scale or profit?", he lists the drivers (network effects,
unit economics, access to capital) and places companies on a grid.

### Tyler Cowen and Alex Tabarrok (MRU)
- **Object as doorway.** "I, Rose": the invisible hand explained through the chain that gets one rose
  to a buyer [S] (learn.mru.org). (T)
- **Real city, real policy.** "Rent Control in Mumbai" [S]. (T)
- **Office Hours second pass** (worked problem) [S]. (T after L)
- **Short videos, one idea each.** [U]

### Greg Mankiw (*Principles of Economics*)
- **Ten Principles up front.** A short list ("People face trade-offs", "The cost of something is what
  you give up to get it", "Rational people think at the margin", "People respond to incentives"...) that
  every later chapter points back to [S] (en.wikipedia.org/wiki/Principles_of_Economics_(Mankiw)). (T)
- **Boxes for application:** case studies and news clippings. [U]
- **Criticised** for implying more consensus than exists (Bofinger) [S] (same). Lesson: say when
  economists disagree.

### Sal Khan
- **Draw it as you talk:** a made-up bank's balance sheet built line by line. [U] (T)
- **Tiny round numbers** (a $100 deposit, 10% reserve) so the arithmetic never hides the mechanism.
  [U] (T)
- **Khanmigo:** ask the learner's next step before explaining [S] (freethink). (L)

### Matt Levine (*Money Stuff*)
- Daily, deadpan, about 300,000 subscribers in January 2024 [S] (en.wikipedia.org/wiki/Matt_Levine_(columnist)).
- **Stylised toy model.** "Imagine you are a bank. You have deposits and you have loans..." then the real
  deal is shown as a version of the toy. [U] (T)
- **Say what the people actually wanted.** He explains a strange financial structure by the incentive of
  each party, so the structure looks sensible. [U] (T)
- **Running jokes as memory hooks** ("everything is securities fraud"). [U] (T)
Could not fetch Bloomberg; open in browser.

### Tim Harford
- **Story, then the idea, then a caution.** Columns and *Cautionary Tales* episodes start with a
  historical story and pull out the economic point [S] (timharford.com).
- **Rules for reading numbers:** *How to Make the World Add Up* gives ten rules for judging statistics
  [S] (timharford.com). (L when turned into questions: "what's the denominator?")
- **Data against intuition:** e.g. "Nudge or Tax? At Last, Some Data" [S].

### The Economist explainers
- **Question headline, one answer:** "Why do...?" pieces of a few hundred words: the question, the
  background, the mechanism, the caveat. [U; economist.com refused fetching.] (T)

### Planet Money and The Indicator (NPR)
- **Do the economics yourself:** Planet Money bought 100 barrels of crude oil to follow it, made a
  T-shirt to trace a supply chain (Kickstarter raised over $500,000), launched a satellite [S]
  (en.wikipedia.org/wiki/Planet_Money). (Hosts do L; the listener watches.)
- **One number a day:** The Indicator, since 2017, about 10 minutes, every weekday, built round one
  indicator [S] (same). (T)
- **A character with a problem** carries each episode. [U]

### Patrick Boyle
- Former hedge fund manager; YouTube finance explainers with deadpan humour. [U; page 404.] Technique:
  explain a market blow-up by walking through who held what and what they were paid to do. (T)

### Ben Thompson (Stratechery)
- **Build the framework on screen.** Aggregation Theory: start with a value chain of suppliers,
  distributors and consumers; show that before the internet profit went to whoever controlled
  distribution; show how free distribution flips that; walk seven cases (Google, Facebook, Amazon,
  Netflix, Snapchat, Uber, Airbnb); draw the diagram; turn it into a prediction [S]
  (stratechery.com/2015/aggregation-theory/). (T)
- **Reuse the framework** on each new news item, so readers learn to apply it. (L if the reader applies
  it first)

### Acquired (Ben Gilbert and David Rosenthal)
- About four-hour single-company histories, "over 200 hours of research" each [R, self-reported],
  always organised round one question: why did this company work when others failed? [S]
  (acquired.fm/about). (T)
- **History first, analysis after**, and they close with a structured analysis section. [U: segment
  names such as "Playbook" and "Grading"; confirm.]

### Morgan Housel
- **Historical anecdote, one idea, the lesson for you** [S] (collabfund.com/blog, e.g. "Long-Term
  Money" opening on Adam Smith). Short. No formulas. (T)

### Warren Buffett's letters
- **Write for one named reader.** The 2023 letter introduces his sister Bertie: smart, reads four
  newspapers daily, knows accounting terms but "not ready for a CPA exam". His job is "to anticipate her
  questions and give her honest answers" [S] (berkshirehathaway.com/letters/2023ltr.pdf). (T)
- **Say which number misleads and why.** Same letter: GAAP net earnings were $90bn, minus $23bn, $96bn
  in 2021 to 2023; operating earnings were $27.6bn, $30.9bn, $37.4bn. He explains why the second series
  tells the real story [S] (same). (T; easily made L: "why might these two lines differ?")
- **Homely analogy for a hard idea:** sharing a stock tip is "like finding gold and then handing a map
  to the neighbors" [S] (same).

### Howard Marks memos
- Letter format since 1990; titles as questions or metaphors ("Nobody Knows", "Is It a Bubble?") [S]
  (oaktreecapital.com/insights/memos). Recurring ideas: cycles, risk, what you can and can't know. (T)
- **Admits uncertainty openly** and separates what is knowable from what is not. [U]

### Robert Shiller and analogy in finance
- Shiller mixes theory with the history and institutions of real markets and brings in practitioners
  [S] (oyc.yale.edu/economics/econ-252). His "narrative economics" idea treats popular stories as
  things that spread like disease. [U] Feynman-style: explain with a physical picture the listener
  already owns (insurance as a pool, a bubble as a story that spreads). (T)

### Pakistan and India
- **Tabadlab** (Islamabad policy research): lists "Pakistonomy" among its economy content [S]
  (tabadlab.com). Format not confirmed; open in browser.
- **Dawn Business, Mint, Pakistan Economy Watch:** not fetched this session; see browser list.
- **Zerodha Varsity (India).** zerodha.com refused all fetches. From prior knowledge [U, all of this]:
  free, organised as modules (Introduction to Stock Markets, Technical Analysis, Fundamental Analysis,
  Futures, Options Theory, Option Strategies, Markets and Taxation, Currency and Commodities, Risk
  Management and Trading Psychology, Personal Finance, and later ones on sector analysis and
  innovation), each module a sequence of numbered chapters of about 1,500 to 3,000 words. Each chapter
  opens in conversational first-person, works one idea through rupee examples from real Indian
  companies (often with screenshots of real annual reports or price charts), and ends with a "Key
  takeaways from this chapter" list; many chapters have a short quiz and there is an app with the same
  content. Fundamental Analysis builds a real company's financial statements chapter by chapter and ends
  in a DCF on a real Indian company. Confirm module names, chapter counts and the quiz format in the
  browser before using any of this.

---

## (A) Catalogue of craft techniques

**L = the learner generates the reasoning. T = the teacher explains.** Use L techniques first in every
unit; use T techniques to follow or compare.

| # | Technique | L/T | Where seen | What it looks like for Faiz |
|---|---|---|---|---|
| 1 | Predict before the reveal | L | CORE data-first; Li & Wong experiment-before-theory [M] | "SBP raises the rate from 12% to 15%. Do HBL's profits go up or down next quarter? One line why." |
| 2 | Commit in writing before seeing an answer | L | HBS cold call, 2 minutes then published [S] | Two-line answer, then the model answer, then compare |
| 3 | Play the market first | L | Classroom experiments, MobLab [M] | "You and one rival sell cement in Punjab; choose output" |
| 4 | Change an input and re-run | L | Damodaran open spreadsheets [S]; CORE interactive charts [S] | "Change the growth rate from 8% to 5%. What happens to value, and why so much?" |
| 5 | Build it yourself from real filings | L | Wall Street Prep build-along on Apple [S]; Doing Economics real data [S] | Build three lines of a PSX company's income statement from its annual report |
| 6 | Explain it back to a named reader | L | Buffett's Bertie [S] | "Explain this to your uncle who runs a shop in Saddar in four sentences" |
| 7 | Estimate first (Fermi) | L | [U] common in consulting interviews | "Roughly how many cars are sold in Pakistan a year? Show your chain" |
| 8 | Judge each option, not only pick | L | CORE Question boxes, per-option feedback [S] | "For each of these four statements, true or false, and why" |
| 9 | Apply a framework to fresh news | L | Stratechery [S] | "Is Daraz an aggregator by Thompson's test? Which link fails?" |
| 10 | Write the story that justifies the number | L | Damodaran narrative-to-numbers [U] | "Margin assumption 25%. Write the story that must be true for that" |
| 11 | Real event or data first | T | CORE, Damodaran, Planet Money [S] | Open on an SBP decision or a PSX result |
| 12 | One concrete object as doorway | T | MRU "I, Rose" [S]; Planet Money T-shirt [S] | Follow one bag of Pakistani rice to Dubai |
| 13 | Tiny round-number toy model | T | Sal Khan, Levine [U] | Bank with Rs 100 of deposits |
| 14 | Causal chain one link at a time | T | CORE step-through figures [S] | One link per message |
| 15 | Show which number misleads | T | Buffett GAAP vs operating earnings [S] | "Net profit rose; cash from operations fell. Which to trust here?" |
| 16 | Incentive of each party | T | Levine [U] | "Why would the bank agree? Why would the borrower?" |
| 17 | One master idea reused | T | MIT 15.401 present value spine [S]; Mankiw ten principles [S] | Every unit links back to cash flows, time and risk |
| 18 | Worked solution after attempt | T | MRU Office Hours [S]; Doing Economics walk-throughs [S] | Full workings, but only after his try |
| 19 | Say the limits and disagreements | T | Harford cautions; Marks's "Nobody Knows"; criticism of Mankiw [S] | "This fails when..." at the end of every explanation |
| 20 | Calculation plus institution | T | Shiller 50/50 exams [S] | Each unit has one number question and one "how does it really work" question |

---

## (B) The explanation standard for econ and finance

Fifteen checks. An explanation passes only if every box is ticked. Items 1 to 4 enforce that Faiz's
thinking comes first.

**Learner first**
1. **He answered first.** Before any explanation of a new idea, Faiz gave a prediction, estimate or
   two-line answer to a concrete question. (Cold call, predict-before-reveal.)
2. **The explanation starts from his answer.** The first sentence of the explanation names what he got
   right or which link of his chain differs. It does not start from scratch as if he had not answered.
3. **One gap left for him.** The explanation stops at least one step short and asks him to take the
   last step (the direction, the sign, the final number), unless it is a first worked example.
4. **No answer on demand.** If he asks "just tell me", the tutor gives the next hint or a smaller
   question, not the answer, unless he has made a real attempt. (Khanmigo rule.) After a real attempt
   the full workings are shown.

**Context and plainness**
5. **Situation before question.** Who, what, when, where, with numbers, stated before anything is asked.
6. **Why it matters in money.** One sentence on whose money or which decision changes.
7. **Every term earned.** No term appears before the thing it names has been shown. If a term is
   needed, it follows the plain description ("the gap between what the bank earns on loans and pays on
   deposits, called the net interest margin").
8. **One concrete case, local where possible.** Real Pakistani or regional case, or a toy with round
   numbers. Not "a firm" or "an economy".

**Mechanism and numbers**
9. **Causal chain with every link shown.** A causes B because C. No skipped links. One link per message
   when teaching new.
10. **Numbers he could rebuild.** Every number either comes from a named source or is computed in view,
    with the arithmetic written out.
11. **Direction stated.** Says which way each variable moves and why, including which way a wrong input
    bends the decision.
12. **Incentives named.** Says what each party wants and why they act as they do.

**Honesty and transfer**
13. **Limits and counter-forces.** At least one force pushing the other way, and when the effect
    reverses.
14. **Links to the spine.** Names which earlier idea this is a new case of (present value, marginal
    thinking, incentives, risk).
15. **Ends with a transfer check he answers.** One new situation where the same mechanism applies,
    answered by him, not by the tutor.

---

## (C) Before and after: why a central bank rate hike can raise bank profits

### Before (typical textbook or chatbot answer)

> When the central bank raises the policy rate, banks' net interest margins typically expand because
> their assets are more rate-sensitive than their liabilities. Asset yields reprice faster, especially
> for floating-rate loans benchmarked to KIBOR and short-duration government securities, while deposit
> betas lag, particularly for CASA balances. As a result NII increases. However, higher rates may
> increase credit costs and cause MTM losses on AFS portfolios, partially offsetting the benefit.

Fails checks 1 to 4 (no attempt asked for, nothing left for him), 5 (no situation), 7 (NIM, CASA,
deposit beta, NII, MTM, AFS unexplained), 8 (no case), 10 (no numbers), 15 (no transfer).

### After (as a chat sequence, one step per message)

**Message 1: situation, then his prediction.**
> The State Bank of Pakistan sets a policy rate: the rate at which banks can borrow from it overnight.
> Suppose it raises it from 12% to 15%. You've seen headlines that bank shares on the PSX often rise
> after hikes like this, even though borrowing gets dearer for everyone else.
>
> Take a simple bank. It has taken Rs 100 from depositors: Rs 40 in current accounts, Rs 60 in savings
> accounts. It has put Rs 90 into loans and government treasury bills (it keeps Rs 10 as cash).
>
> Before you see any working: does this bank earn more or less after the hike? Give your one-line reason.

*(Faiz answers. Suppose he says: "More, because it charges more on loans.")*

**Message 2: build on his answer, then the worked numbers.**
> Right direction, and the reason is half there. It does charge more on loans, but it also pays more
> on savings accounts. So the real question is which side rises faster. Here are the full workings.
>
> Before the hike (illustrative rates, not actual bank data):
> - Loans and T-bills earn 12%: Rs 90 × 12% = Rs 10.8
> - Current accounts pay 0%: Rs 40 × 0% = Rs 0
> - Savings accounts pay 8%: Rs 60 × 8% = Rs 4.8
> - Earned minus paid: 10.8 − 4.8 = **Rs 6.0**
>
> After the hike, assets move up the full 5 points, savings rates only 4 points:
> - Loans and T-bills earn 17%: Rs 90 × 17% = Rs 15.3
> - Current accounts still pay 0%: Rs 0
> - Savings accounts pay 12%: Rs 60 × 12% = Rs 7.2
> - Earned minus paid: 15.3 − 7.2 = **Rs 8.1**
>
> The gap between what it earns and what it pays went from Rs 6.0 to Rs 8.1, up 35%. (Bankers call
> this gap "net interest income".)
>
> Now you take the last step: of the Rs 2.1 gain, which single line in this table did most of the work?
> Why?

*(He should find the Rs 40 of current accounts that pay nothing whatever the policy rate: the bank earns
17% on money that costs it zero. If he doesn't, the tutor points to the 0% line and asks again.)*

**Message 3: the mechanism in one chain, then the counter-forces.**
> The chain: rate up → loans and T-bills reprice quickly, many loans are linked to KIBOR which follows
> the policy rate → deposit costs rise less, because current accounts pay nothing and savings rates move
> less than one-for-one → the gap widens → profit up.
>
> Three forces push the other way:
> 1. Borrowers who can't pay 17% default, so the bank writes off loans.
> 2. Bonds the bank already holds at old, lower rates lose market value.
> 3. If depositors move money from current to savings accounts, or to higher-paying banks, the free
>    funding shrinks.
>
> Which of these three would hurt most in a year when rates stayed high for a long time? One line.

**Message 4: transfer check.**
> New case: a bank whose deposits are mostly fixed-term deposits that reprice immediately, and whose
> loans are mostly fixed-rate mortgages for 10 years. Same hike. Up or down, and which line of the table
> changes your answer?

This version passes all 15 checks. Note the rates are made up and should be labelled as such; the
Pakistan-specific facts (KIBOR-linked lending, the SBP rule on minimum savings rates, banks' large
T-bill holdings) should be sourced from SBP before this goes into a live lesson.

---

## (D) What the best resources consistently avoid

1. **Definitions first.** CORE, MRU, Planet Money and Damodaran never open on a definition; the term
   arrives after the thing it names. Mankiw's list-first opening is the exception, and it is the one
   criticised for false consensus.
2. **Unanchored abstraction.** "A firm", "an economy", "a representative agent" with no numbers. The
   best use a real rose, a real city, a real company, or a toy with round numbers.
3. **Retry-until-green feedback.** Dolar's study shows it raises homework scores and lowers exam scores.
4. **Grading the play.** Dickie: grading on performance inside the game wipes out the learning gain.
5. **Model answers presented as the only answer** for interpretive questions (CORE: solutions are "not
   model answers").
6. **Hidden arithmetic.** Buffett shows the exact numbers; Wall Street Prep builds every line;
   Damodaran publishes his spreadsheet.
7. **False certainty.** Marks's "Nobody Knows", Harford's cautions, Damodaran's ranges.
8. **Jargon without translation.** Buffett writes for Bertie, who knows accounting terms but not CPA
   level.
9. **Doing the learner's thinking.** Khanmigo withholds the answer; HBS makes you commit before seeing
   others; Doing Economics gives walk-throughs for software steps, not for the interpretation.
10. **Long, multi-idea blocks.** The Indicator is one number in ten minutes; CORE step-through figures
    show one link per frame; MRU videos cover one idea.

---

## (E) Patterns in the best-evidenced courses, and a unit template for Faiz

### What the best-evidenced courses share

The strongest measured results in this file are CORE (0.26 SD across later subjects, n = 4,608) and
classroom experiments (TUCE gains in several studies; 5.4 of 20 points when run before theory). Weaker or
negative results come from adaptive homework with retries. Shared patterns:

1. **Real problem or data before theory.** Both CORE and experiments put the learner in front of a real
   pattern (a hockey-stick chart, a market they just played) before naming the model. [M]
2. **Learner generates something first.** A prediction, a market choice, a written cold call. [M for
   experiments; S for cold call]
3. **Theory arrives as the explanation of what the learner just saw**, so it answers a question he
   already has.
4. **Feedback explains each option**, not just right or wrong (CORE Question boxes). [S]
5. **Open questions stay open**, with guidance rather than model answers (CORE Exercises and Doing
   Economics). [S]
6. **The real tool, early.** Spreadsheets with real data (Doing Economics, Wall Street Prep, CFI). [S]
7. **Low stakes for the doing, real stakes for the check.** Don't grade the experiment (Dickie); do
   require a clean run to count as proficient (Khan). [M] [S]
8. **Social or accountable commitment.** HBS's cold call and cohort; 85% completion with paid tuition
   [R].

### Unit template for Faiz (one unit = one mechanism, several short chat sessions)

Each step is one message. L = Faiz produces the reasoning. T = the tutor explains.

**Session 1: meet it**
1. **Situation (T).** A real Pakistani or regional event with numbers and full context. Plain words.
   One sentence on whose money changes.
2. **Predict (L).** "Which way, and one line why?" No options offered, so he must produce the reason.
3. **Compare and build on his answer (T).** Start from what he said. Name the part he got and the link
   he missed.
4. **Worked example with full workings (T).** Toy numbers or real figures, every line of arithmetic
   shown. Leave the last step for him.
5. **Last step (L).** He finishes the calculation or names the line that did most of the work.
6. **The chain (T).** Mechanism in one line, arrows, every link. Then one to three counter-forces.
7. **Judge the counter-force (L).** "Which of these matters most when...?"

**Session 2: use it (same or next day)**
8. **Faded example (L).** Same mechanism, new case, with half the workings given. He fills the rest
   and writes one sentence of reasoning.
9. **Change an input (L).** "Now make X twice as large. What changes and by how much?" Direction
   before number.
10. **Explain it to a named reader (L).** Four sentences to someone like Buffett's Bertie: sensible,
    not a specialist. Tutor then shows its own version and they compare.

**Session 3: check it (2 to 4 days later)**
11. **Cold check (L).** A new case with no hints, mixing this unit and one earlier unit. Short written
    answer with reasoning, then a number.
12. **Feedback per step (T).** For each wrong step, show the correct step and why his step fails. No
    retry without a re-explanation first.
13. **Transfer (L).** One case from a different industry or country where the same mechanism works,
    or one where it reverses.

**Mastery rule (adapted from Khan).** Familiar after session 1. Proficient only after a *fully* correct
cold check in session 3, with the reasoning right as well as the number. Mastered after a correct
answer in a mixed review at least a week later. Levels fall: a wrong answer in review drops one level
and brings the unit back into the review queue.

**Review (adapted from Khan's Mastery Challenge).** A mixed review of 3 units, one question each, no
sooner than 12 hours after the last review, and only once at least 3 units are Familiar.

**Guardrails against the tutor doing his thinking**
- Never explain a new idea before he has answered a concrete question about it.
- "Just tell me" gets a smaller question or the next hint, until he has made one real attempt.
- No retry-until-right on multiple choice: a wrong answer leads to a short explanation, then a
  *different* question.
- Worked examples are shown in full, but only once per mechanism; after that, examples fade.
- Model answers for interpretive questions are presented as "one good answer", to compare against his.

---

## Pages to open in the browser

These refused WebFetch or need login. What to look for is in brackets.

- support.khanacademy.org/hc/en-us/articles/5548760867853 (confirm exact mastery-level rules and wording)
- khanacademy.org/economics-finance-domain/macroeconomics and /core-finance (lesson shape: videos,
  articles, lesson summary, number of practice questions, quizzes, unit test; whether hint use counts
  as wrong)
- zerodha.com/varsity/ (module list, chapter counts, "Key takeaways" and quiz format; one Fundamental
  Analysis chapter to confirm the DCF-on-a-real-company build)
- bloomberg.com Money Stuff (one column, to confirm the toy-model opening and incentive framing)
- economist.com/the-economist-explains (format and length of three explainers)
- tandfonline.com/doi/full/10.1080/00220485.2016.1213684 (Emerson and English 2016 numbers)
- researchgate.net Emerson and Taylor 2004 (TUCE point gain and n)
- Pearson MyLab Economics efficacy reports; Macmillan Sapling/Achieve studies (any measured effect)
- mru.org practice question format after a video (feedback style)
- core-econ.org/the-economy-2-0-microeconomics-unit-1/ (teacher-only unit guide)
- tabadlab.com Pakistonomy; dawn.com/business; livemint.com explainers; "Pakistan Economy Watch" (format
  of explainers; whether any teach with worked numbers)
- acquired.fm episode page (names of the closing analysis segments)
- sbp.org.pk (minimum savings rate rule and KIBOR link, before using the rate-hike lesson live)
- Patrick Boyle YouTube "About" (background and typical structure)

## Sources fetched this session (saved in private/research-base/econ/teaching/)

- core-econ.org/wp-content/uploads/2024/11/Testing-a-new-approach-to-teaching-introductory-economics.pdf
- core-econ.org/research-on-core/ ; core-econ.org/case-studies/university-college-london-2/
- books.core-econ.org/the-economy/ ; books.core-econ.org/the-economy/microeconomics/02-technology-incentives-10-malthusian-trap.html
- books.core-econ.org/doing-economics/book/text/0-5-note-to-instructors.html
- aeaweb.org/conference/2010/retrieve.php?pdfid=227 (Trost and Salehi-Isfahani)
- aeaweb.org/conference/2010/retrieve.php?pdfid=339 (Lee, Courtney and Balassi)
- abacademies.org article by Dolar (2018) on Aplia Grade It Now
- files.eric.ed.gov/fulltext/EJ1198659.pdf (Li and Wong 2018)
- economicsnetwork.ac.uk/handbook/experiments/
- blog.khanacademy.org/why-khan-academy-will-be-using-skills-to-proficient-to-measure-learning-outcomes/
- freethink.com/consumer-tech/khanmigo-ai-tutor ; efinstitute.org/2026/09/khanmigo-ai-tutor-faces-low-student-engagement-in-math/
- thecrimson.com/article/2014/11/4/hbx-expansion-completion-rate/ ; online.hbs.edu/blog/post/how-cold-calls-make-learning-with-hbx-unique ; blog.accepted.com/hbxcore-teaching-the-language-of-business/
- coursera.org/learn/financial-markets-global ; oyc.yale.edu/economics/econ-252
- ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/
- corporatefinanceinstitute.com/certifications/financial-modeling-valuation-analyst-fmva-program/ ; wallstreetprep.com/self-study-programs/premium-package/
- learn.mru.org/courses/principles-of-microeconomics
- aswathdamodaran.blogspot.com ; stratechery.com/2015/aggregation-theory/ ; oaktreecapital.com/insights/memos ; acquired.fm/about ; collabfund.com/blog/ ; timharford.com
- berkshirehathaway.com/letters/2023ltr.pdf
- en.wikipedia.org/wiki/Planet_Money ; en.wikipedia.org/wiki/Matt_Levine_(columnist) ; en.wikipedia.org/wiki/Principles_of_Economics_(Mankiw)
- thecrashcourse.com/topic/economics/ ; tabadlab.com
