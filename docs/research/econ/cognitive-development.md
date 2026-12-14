# Thinking with an AI tutor without handing the thinking to it

Written 2026-09-24 for the economics, finance and business track. The question: how does Faiz, studying
alone with an AI tutor, build deep, independent thinking instead of outsourcing it, and which expert
curricula and formats most clearly demand that work? His requirement (2026-09-24): "I need this to
support and develop my cognitive use and development, not outsource it to AI."

Does not repeat: `../curricula/ai-tutoring.md` (controlled LLM-tutor trials, hint design, sycophancy),
`../teaching-methods.md` (self-explanation, contrasting cases, prediction, worked examples, fading),
`../curricula/judgement-training.md` (cognitive apprenticeship, ShadowBox, Klein, HBS cold call, chess
"guess the move"), `business-judgement.md` and `reading-evidence.md` (case method, forecasting and
calibration training, Columbia memos). Those are cited where they apply, not re-summarised.

Tags. **[M]** measured: a study with numbers (n and effect given where known). **[S]** stated: an author,
school or firm describing its practice or view, or a finding without numbers. **[R]** self-report: people
rating themselves, or a company reporting on its own product. Primary texts fetched for this file are in
`private/research-base/econ/cognition/`.

---

## The short version

1. **The same AI can build or erode thinking. Which one depends on who does the first draft of the
   thought.** When learners asked for answers or let the AI write, their unaided performance fell and
   they did not notice (Bastani: exam 17% below control; Liu et al. 2026: persistence and unaided
   performance fell after about 10 minutes of AI help). When learners attempted first and used the AI
   to explain or check, gains held on delayed tests (Kumar et al. 2023; Contractor and Reyes 2026).
2. **Most of the scary evidence is weak, but it all points the same way.** The MIT EEG study is a
   preprint with 54 people and 18 in the key session; the Gerlich and Microsoft studies are surveys;
   the Google-effect study failed replication. The strong evidence is the randomised trials, and they
   agree: answers on demand harm, attempt-first help does not.
3. **The mechanism is not that AI makes people stupid. It is that it removes the effort that builds
   memory and judgement, and it inflates the learner's sense of what he knows.** That is exactly what
   the learning science of effort predicts (generation, retrieval, productive failure, writing to
   learn), and exactly what his record showed (C35, C40, D7).
4. **The old formats that train independent thinking share one move: the learner produces a complete
   piece of reasoning alone, then defends it to someone more expert who attacks it.** Oxford tutorial
   essay, HBS individual case prep, Amazon six-pager, Columbia investment memo, chess analysis before
   the engine. Evidence for most of them is practitioner testimony, not trials; the strongest measured
   pieces are writing to learn (g about 0.2 to 0.3, larger with metacognitive prompts), testing for
   transfer (d = 0.40), and critical-thinking instruction built on dialogue, authentic problems and
   mentoring (g = 0.57 combined).
5. **The chess world solved this problem first.** Strong players use engines every day and keep their
   calculation by one rule: analyse and write your own lines before the engine is switched on; use the
   engine to check, never to think. That rule transfers directly to the econ track.
6. **Neither half of his history may be repeated.** The lessons designed his reasoning out; the open
   investigation left it unsupported. The fix is attempt inside a frame, then comparison with an
   outside expert answer, every time (postmortem cause 3).
7. **Measure his thinking with the AI switched off.** Cold 7-day tests, unseen companies, writing
   scored against an expert answer, and his predicted score against his actual score. High in-session
   scores with low cold scores is the signature of outsourcing.

---

## 1. The problem in his history

The record shows the system failing his thinking in two opposite ways, and him naming both.

**Reasoning designed out (08-06 to 09-22).** In the lesson format he answered questions whose answers
the AI already held. Decisions in the builds were multiple choice with the AI's key; his reply on 09-18
was "Option C obviously (decisions cannot be this obvious)" (C35). His request on 09-22 was for questions
"more analytical and thought provoking" (C38). On 09-23 he wrote: "My issue with this project is it is
not utilising my cognitive abilities. The AI is trying to teach me, but my brain works much better than
the AI" (C40). His handwritten notes on 09-24 say "The previous system was suppressing the use and
development of my cognitive ability" (C44). The postmortem calls this cause 3: comparison without attempt.

**Reasoning left unsupported (09-23 to 09-24).** The response was an open investigation of a real system
with no frame, no worked example and no expert answer. It failed in six moves: "What am I supposed to do
here" (C41), "seems unstructured and pointless" (C42), "i don't understand this at all" and "stop this
crap now" (C43). The postmortem: attempt without comparison.

**Signs of outsourcing already in the record.**
- Answers handed over after he asked ended the stall 6 of 6 times but were retained later only 1 of 3
  (D7). Getting the answer felt like progress and was not.
- He asked for answers 6 times, always after two failed hints or inside a message with 7 or more
  questions (section D of the record). The trigger was overload, not laziness, which matters for design.
- The system counted first-try accuracy on its own questions and "banked" 66 skills in a week, with no
  cold or transfer check (postmortem cause 5). It could not see whether his thinking was growing.
- He asked twice for the AI to stop showing answers in the chat bar, because "it ruins all the learning"
  (C11, C18). He already knows the danger; the system kept breaking the rule.

**What recovered his thinking when stuck, without replacing it.** Pointing at his own earlier answer
(15 of 17, D1), shrinking to two named options (5 of 7, D4; direction questions 0 of 3 open, 3 of 3 as
two options, E12), and one everyday picture (8 of 10, D2). More prose worked 0 of 5 (D6). Each of these
keeps him doing the final step himself. That is the pattern this file builds on.

**What this track adds.** `adaptation-econ.md` section 5 already states the rule in two halves: his
reasoning comes first in every unit, and every attempt is compared with an outside expert answer or the
real outcome. This file supplies the evidence behind that rule and turns it into per-step permissions.

---

## 2. What the evidence says about AI and thinking

### 2a. The studies, graded by strength

| Study | What was done | Result | Strength | Source |
|---|---|---|---|---|
| Bastani et al. 2025, PNAS | RCT, about 1,000 Turkish high-school maths students; GPT Base (plain ChatGPT-4), GPT Tutor (hints only, teacher solutions and common mistakes in the prompt), control | Practice +48% Base, +127% Tutor. Exam without AI: Base 17% below control (−0.054 on a control mean of 0.321); Tutor not different from control. Base students mostly asked for the answer and did not think they had learned less | [M] strong | https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/ |
| Liu, Christian, Dumbalska, Bakker, Dubey 2026 | RCTs, N = 1,222, maths reasoning and reading comprehension | AI help raised immediate performance but "reduces persistence and impairs unassisted performance"; effects appeared after about 10 minutes of use | [M] strong design, preprint | https://arxiv.org/abs/2604.04721 |
| Kumar, Rothschild, Goldstein, Hofman 2023 | Pre-registered experiment, about 1,200 adults, maths; attempt before vs after seeing the answer, answer only vs answer plus LLM explanation | LLM explanations beat answer-only; the benefit was largest for those who attempted first. Explanations also raised perceived learning and lowered perceived difficulty | [M] | https://www.microsoft.com/en-us/research/publication/math-education-with-large-language-models-peril-or-promise/ |
| Contractor and Reyes 2026 | Randomised, undergraduates learn unfamiliar material and write analytical essays with or without AI; immediate and 1-week tests | Immediate test +0.27 SD with AI, held at one week. Students who used AI to explain concepts ("augmentation") had larger delayed gains; those who used it to generate text ("automation") lost their gains when writing alone | [M] preprint; n not stated in the abstract | https://arxiv.org/abs/2607.08849 |
| Fan et al. 2025, BJET | Randomised, 117 university students, essay writing with ChatGPT, a human expert, writing analytics, or nothing | ChatGPT group improved essay scores most, but knowledge gain and transfer were not different; different self-regulation patterns; authors warn of "metacognitive laziness" | [M] small | https://arxiv.org/abs/2412.09315 |
| Stadler, Bannert, Sailer 2024, Computers in Human Behavior | 91 students randomly assigned ChatGPT-3.5 or Google to research a science question | ChatGPT users reported lower cognitive load of all three kinds but gave weaker reasoning and justifications for their recommendation | [M] small | https://www.sciencedirect.com/science/article/pii/S0747563224002541 |
| Darvishi et al. 2024, Computers & Education | 1,625 students, 10 courses, AI prompts during peer review | Students tended "to rely on, rather than learn from, AI"; self-regulation supports could partly replace AI help but were less effective | [M] | https://www.sciencedirect.com/science/article/pii/S0360131523002440 |
| Lehmann, Cornelius, Sting 2024 | Coding classes, observational plus experiments | Explanations helped, solutions hurt; perceived benefit exceeded real benefit | [M] (already in ai-tutoring.md) | https://arxiv.org/abs/2409.09047 |
| Prather et al. 2024, ICER | 21 novice programmers in the lab, eye tracking and interviews | Strong students used AI to implement their own plan and ignored bad suggestions; struggling students' metacognitive problems compounded; some "finished with an illusion of competence" | [M] qualitative, small | https://arxiv.org/abs/2405.17739 |
| Kazemitabaar et al. 2023, CHI | 69 novices aged 10 to 17, 45 Python tasks, half with Codex | Codex raised completion (1.15x) and scores (1.8x) without lowering manual modification scores; slightly better on one-week post-tests | [M] a counterweight: code generation with a structured course did not harm | https://arxiv.org/pdf/2302.07427 |
| Kosmyna et al. 2025, MIT "Your Brain on ChatGPT" | 54 adults wrote essays over 3 sessions (LLM, search, brain only), EEG; 18 swapped conditions in session 4 | LLM group had the weakest brain connectivity, lowest ownership, and struggled to quote their own essays; LLM-to-brain participants showed "under-engagement" in session 4 | [M] weak: arXiv preprint, not peer reviewed, 18 people in the key comparison, EEG connectivity is not a learning outcome | https://arxiv.org/abs/2506.08872 |
| Lee et al. 2025, CHI (Microsoft, CMU) | Survey of 319 knowledge workers, 936 examples | Higher confidence in the AI went with less critical thinking; higher self-confidence went with more. Critical thinking shifted to verifying, integrating and supervising. Self-reported critical thinking in 59% of examples | [R] survey; authors warn people confused less effort using AI with less critical thinking | https://www.microsoft.com/en-us/research/wp-content/uploads/2025/01/lee_2025_ai_critical_thinking_survey.pdf |
| Gerlich 2025, Societies | Survey and interviews, 666 people | Frequent AI use correlated negatively with critical-thinking test scores, through more offloading; younger people more dependent; education buffered it | [M] correlational, cross-sectional; cannot show cause | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5082524 |
| Sparrow, Liu, Wegner 2011, Science ("Google effects") | Lab studies: expecting to have access to information later lowered recall of it | Failed replication in Camerer et al. 2018 and again in 2020; Schooler and Storm 2021 found it only when people had learned that saved information stays accessible | [M] disputed | https://en.wikipedia.org/wiki/Google_effect |
| Risko and Gilbert 2016 | Review of cognitive offloading | People offload based on how hard the task feels and on beliefs about their own memory; those beliefs "are potentially erroneous, which may lead to suboptimal offloading" | [S] review | https://pubmed.ncbi.nlm.nih.gov/27542527/ |
| Dahmani and Bohbot 2020, Scientific Reports | 50 drivers; 13 retested after 3 years | More lifetime GPS use went with worse spatial memory when navigating unaided; more GPS use over 3 years went with steeper decline. Heavy users did not start with a worse sense of direction | [M] small; longitudinal n = 13 | https://www.nature.com/articles/s41598-020-62877-0 |
| Hembree and Dessart 1986 | Meta-analysis, 79 calculator studies | Calculators used alongside normal instruction improved paper-and-pencil skills at every grade except grade 4, where sustained use hindered basic skills | [M] old, but the cleanest "tool before or after the skill forms" result | https://pubs.nctm.org/view/journals/jrme/17/2/article-p83.xml |
| Shin, Kim, van Opheusden, Griffiths 2023, PNAS | 5.8 million professional Go moves, 1950 to 2021 | Decision quality rose after superhuman AI appeared, with more novel moves | [M] correlational; shows a strong tool can raise human skill when used to study, not to play | https://arxiv.org/abs/2303.07462 |

### 2b. What the pattern is

Read together, the studies say three things.

**First, the harm is to unaided performance and it is invisible to the learner.** Bastani's Base students
and Lehmann's students overrated what they learned; Prather's struggling students finished with an
illusion of competence; Kumar found explanations raised *perceived* learning; Lee found confidence in
the AI predicted less checking. Risko and Gilbert explain why: people decide what to offload from their
feeling of how hard the task is and how good their memory is, and those feelings are often wrong. For
Faiz this means his sense that a session "went well" cannot be the measure (see section 7).

**Second, the harm comes from a specific use, not from the tool.** Every study that split uses found
the same line:

| Use that preserved or built thinking | Use that eroded it |
|---|---|
| Attempt first, then read the AI's explanation (Kumar) | Ask for the answer first (Bastani Base) |
| Ask the AI to explain a concept, then write yourself (Contractor and Reyes "augmentation") | Let the AI write the text (Contractor and Reyes "automation"; Kosmyna LLM group) |
| AI gives hints from an expert solution and withholds the answer (Bastani GPT Tutor) | AI solves the problem itself (Bastani Base, 42% logic errors) |
| Learner has a plan and uses AI to carry it out, rejecting bad suggestions (Prather's strong students) | Learner without a plan follows the AI's suggestions (Prather's struggling students) |
| Tool added after the basic skill is formed (calculators, most grades) | Tool used while the basic skill is forming (calculators, grade 4; GPS for route learning) |
| AI attacks your reasoning (devil's advocate, see 2c) | AI supplies the reasoning |

**Third, the harm is fast and the protection has to be structural.** Liu et al. saw lower persistence
after about 10 minutes of help [M]. Darvishi found that prompting students to regulate themselves only
partly replaced AI help [M]. Bastani's GPT Tutor avoided harm through its prompt, but the earlier
research file notes that prompts alone drift (`../curricula/ai-tutoring.md` 4g). So the rules in
section 6 are enforced by the order of steps, not by the AI's good intentions or Faiz's willpower.

### 2c. Conditions that preserve or build thinking

1. **Learner-first attempts.** The largest benefit in Kumar was for attempt-first [M]. Kornell, Hays and
   Bjork found a failed attempt before seeing the answer improves later learning compared with reading
   question and answer together [M] (cited in `business-judgement.md`,
   https://web.williams.edu/Psychology/Faculty/Kornell/Publications/Kornell.Hays.Bjork.2009.pdf).
2. **AI as critic, not author.** Contractor and Reyes: explaining helped, generating text hurt [M].
   Chiang et al. 2024 found an interactive LLM devil's advocate was rated higher quality and more
   collaborative in AI-assisted group decisions [M, perception outcomes]
   (https://mingyin.org/paper/IUI-24/devil.pdf). No study found here measured a devil's-advocate AI's
   effect on an individual learner's later unaided reasoning; this is a gap.
3. **Delayed help.** Math Academy lets no hint interrupt a problem: the student answers, then sees the
   full solution; a failed lesson is paused and retried later, and it reports 95% of lessons passed first
   try and 99% within two [R] (`private/research-base/learning-methods/mathacademy-way.md`, p. 416-417,
   https://www.justinmath.com/files/the-math-academy-way.pdf). Bastani's GPT Tutor gave hints before
   answers [M].
4. **Expert content inside the tutor.** The tutors that did no harm had the expert solution in them
   (Bastani GPT Tutor; Harvard physics) [M]; see `../curricula/ai-tutoring.md` 3c.
5. **Self-confidence built from real skill.** Lee: self-confidence went with more critical thinking,
   confidence in the AI with less [R]. The design goal is that his confidence rests on cold results he
   has produced, not on the AI's fluency.
6. **Metacognitive support built into the tool.** GenAI raises the demand to monitor one's own
   thinking; tools should build that support in [S] (Tankelevitch et al. 2024, https://arxiv.org/abs/2312.10893).

---

## 3. The learning science of effort

The AI studies above are the new face of an old finding: effort that feels unproductive during study
is often what produces learning. The core results are already in the base; the new ones here are
writing to learn, transfer from testing, teaching, and the illusion of explanatory depth.

### 3a. Desirable difficulties and generation
Spacing, interleaving, testing and varied practice lower performance during study and raise it later
(Bjork and Bjork 2011) [S, review of M]. Producing an answer beats reading it, d about 0.40 (Bertsch et
al. 2007) [M]. Both are summarised in `../teaching-methods.md` (sections 1 and 3, sources lines 241-242).
**The point for AI:** a tutor that removes difficulty makes the session feel better and the learning
worse. Stadler's ChatGPT users reported lower load of every kind and reasoned worse [M]. "It felt easy" is
not evidence of learning.

### 3b. Retrieval, and whether it transfers
Testing yields transferable learning, not just recall of the same item: 192 effect sizes, 122
experiments, N = 10,382, d = 0.40 (95% CI 0.31 to 0.50) [M] (Pan and Rickard 2018,
https://pubmed.ncbi.nlm.nih.gov/29733621/). Conditions that matter for design:
- Transfer is larger when the answer format is similar (d = 0.58) than when it differs (0.28) [M].
- It grows with how well the learner did on the initial test and disappears when initial performance
  is very poor [M]. So retrieval must be pitched where he can succeed with effort, which matches his
  record that questions built on untaught rules produce guesses (E7).
- Elaborated retrieval (explaining, with elaborated feedback) adds d = 0.23 [M].
Practice testing and spacing are the two high-utility techniques in Dunlosky et al. 2013 [M, review]
(https://www.wku.edu/senate/documents/improving_student_learning_dunlosky_2013.pdf).

### 3c. Productive failure, with the consolidation requirement
Attempting a problem before instruction, then being taught, gave equal procedural knowledge and better
conceptual understanding (d = 2.00) and transfer (d = 1.52) in Kapur 2014 [M]
(https://www.cse.iitk.ac.in/users/se367/14/Readings/papers/kapur-14_productive-failure-in-learning-math.pdf).
Across 166 comparisons, problem solving then instruction beat the reverse, g = 0.36 [M] (Sinha and Kapur
2021, https://journals.sagepub.com/doi/10.3102/00346543211019105), with the reverse favoured for young
children and domain-general skills. The condition: studies found "no or negative effects" when the
attempt was not followed by instruction that builds on the students' solutions or by contrasting cases
[M, review] (Loibl, Roll and Rummel 2017,
https://www.wright.edu/sites/www.wright.edu/files/uploads/2017/Mar/event/Loibl2016_TheoryProblemSolvingandInstruction.pdf).
Minimal guidance without that step underperforms for novices (Kirschner, Sweller and Clark 2006) [S,
review]. This is his case-01 in one sentence: attempt, no consolidation.

### 3d. Self-explanation and elaborative interrogation
Self-explanation: g = 0.55 over 64 reports (Bisra et al. 2018) [M]. Elaborative interrogation ("why is
this true?") is moderate utility and works only with prior knowledge [M, review]. Both are in
`../teaching-methods.md` 1a and 1b. For the econ track: the "why" comes after he has the mechanism,
and aims at a target ("which number drives this, and why"), never open.

### 3e. Writing to learn
- Bangert-Drowns, Hurley and Wilkinson 2004: 48 school programmes, effect 0.22 (95% CI 0.13 to 0.31);
  programmes with prompts for metacognitive reflection were larger (moderator estimate 0.48) [M]
  (https://wviechtb.github.io/metadat/reference/dat.bangertdrowns2004.html).
- Graham, Kiuhara and MacKay 2020: 56 experiments, 6,235 students in science, social studies and maths,
  g = 0.30 (95% CI 0.20 to 0.41), on recall, comprehension and application; no moderator significant,
  though more frequent writing and metacognitive prompts trended larger [M]
  (https://www.clearinghouse.edu.tum.de/wp-content/uploads/2023/08/CHU-KR-29_ENG_Graham-2020.pdf).
Both are school studies; none tests adults writing investment memos. Effects are small to moderate and
reliable. The metacognitive-prompt result is the useful detail: writing plus "what do I not yet
understand, and how did my view change" does more than writing alone.

### 3f. Explaining and teaching
- Illusion of explanatory depth: people rated their understanding of everyday devices, wrote a
  step-by-step explanation, and then rated themselves much lower [M] (Rozenblit and Keil 2002,
  https://cogdevlab.yale.edu/sites/default/files/files/rozenblit%20&%20keil%20%202002.pdf). Writing the
  mechanism out is the cheapest test of whether he understands it.
- Learning by teaching: expecting to teach helped on an immediate test only; actually teaching (making
  a video lecture) gave the best one-week delayed comprehension [M] (Fiorella and Mayer 2013,
  https://www.sciencedirect.com/science/article/abs/pii/S0361476X13000209). The "Feynman technique"
  (explain it simply, find the gaps, go back to the source) has no direct study found; its active parts
  are these two findings.

### 3g. Critical thinking can be taught, best with dialogue, real problems and a mentor
Abrami et al. 2015: 341 effect sizes, generic critical thinking g = 0.30; content-specific critical
thinking g = 0.57; dialogue, authentic problems and mentoring combined g = 0.57 (19 studies); teacher
questioning 0.38; guided discussion 0.41 to 0.42; role play 0.61 (5 studies); best when principles are
taught explicitly and then applied to real content [M]
(https://www.clearinghouse.edu.tum.de/wp-content/uploads/2023/12/CHU_KR18_ENG_Abrami_2015.pdf). For
him: the AI can be the dialogue partner and the questioner; the mentor role (judging his work against
expert standards) needs outside expert material; the authentic problems are real company decisions.

### 3h. Metacognition and calibration
- Offloading decisions are driven by metacognitive feelings that are often wrong (Risko and Gilbert) [S].
- AI raises confidence faster than competence: Bastani, Lehmann, Prather, Kumar above [M].
- Forecasting and calibration training (Good Judgment Project) improved accuracy and cut
  overconfidence [M]; confidence-interval training evidence is mostly vendor self-report [R]. Details
  and sources are in `reading-evidence.md` (method 7) and `business-judgement.md` (section 2).
- Practical consequence: the one metacognitive habit worth building from day one is predicting his own
  score before every check and seeing the gap (the shared layer's "one confidence measure",
  `../structures/INTEGRATED.md` section 2 item 2).

### 3i. Deliberate practice, honestly sized
Deliberate practice explained 26% of performance variance in games, 21% in music, 18% in sports, 4% in
education and under 1% in professions [M] (Macnamara, Hambrick and Oswald 2014,
`private/research-base/learning-methods/macnamara-2014-deliberate-practice-meta.md`). In knowledge work,
feedback from an outside standard matters more than hours.

---

## 4. Formats that demand deep cognitive work, graded

Grades: **Strong** = measured effect on learning in a comparable setting. **Moderate** = measured, but
in a different population or only on a proxy. **Practice** = long-standing use by experts, no outcome
study found. Every format was checked for what the learner must produce alone before anyone helps.

| Format | What the learner produces alone, before help | Then | Evidence | Grade |
|---|---|---|---|---|
| **Oxford tutorial / Cambridge supervision** | A week of reading (guidance: "at least two moderately substantial texts by scholars with opposing views") and an essay of about 2,000 to 5,000 words that argues to a conclusion | Reads it aloud or the tutor reads it; the tutor probes, the student defends, weekly, one to three students | No outcome trial. Beck: admiration "rests on belief only ... not hard evidence" [S]. Ashwin 2005, 28 interviews: students' conceptions range from "tutor explaining" to both "coming to a new understanding" [M, qualitative]. Clark 2001, 40 students: "taught me to argue…about anything, but not how to pass the exam" [R] | Practice |
| **HBS case, individual prep** | Reads a 10 to 30 page case and has a recommendation ready before class; anyone may be cold-called | Small group, then class discussion led by questions | No controlled study of the case method on business judgement found (`business-judgement.md` section 2) [S] | Practice |
| **Amazon six-page narrative** | A memo that "probably should take a week or more", "written and re-written" and edited "with a fresh mind" | Silent reading at the start of the meeting, then questioning | Bezos 2017 letter [S] (https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders); 2004 email: narrative "forces better thought" [S, secondary] | Practice |
| **Columbia Applied Value Investing memos** | Five full investment memos in a semester, long and short | Pitch to outside fund managers | [S] in `business-judgement.md` | Practice |
| **Chess: own analysis before the engine** | Written thoughts and calculated lines for each critical moment | Engine check; "sparring partner, not a god" | Coaching consensus [S]; see section 5 | Practice, with strong theory behind it (generation, retrieval) |
| **Writing to learn with metacognitive prompts** | A written explanation or argument about the content | Feedback | g about 0.22 to 0.30; metacognitive prompts larger [M] | Strong (school) |
| **Retrieval practice with transfer questions** | An answer from memory, in a new form | Elaborated feedback | d = 0.40 for transfer [M] | Strong |
| **Problem first, then expert solution (productive failure)** | An attempt at a novel problem | Instruction built on his attempt | g = 0.36; up to d = 2.00 conceptual in Kapur 2014 [M]; only with consolidation | Strong |
| **Peer Instruction (Mazur)** | A committed answer to a concept question, then a pre-class written response to the reading | Argue with a peer, re-answer, then the explanation | FCI normalized gain up to 0.74 vs 0.23 traditional [M] (Crouch and Mazur 2001, https://web.mit.edu/jbelcher/www/TEALref/Crouch_Mazur.pdf). Peer is a classmate, not a solo setting | Moderate for solo use |
| **One-minute paper** | At the end of a session: the most important thing learned, and the muddiest point | Instructor reads and responds next time | Intro economics, N = 607 reported by a citing source, TUCE pre/post: raised economic knowledge, little variation by instructor or ability [M] (Chizmar and Ostrosky 1998, https://www.tandfonline.com/doi/abs/10.1080/00220489809596436) | Moderate (abstract only read) |
| **Socratic seminar / Paideia** | Reading of the text and a view on the opening question | Open discussion led by questions | Discussion meta-analysis: few approaches raised critical thinking and reasoning; several raised comprehension [M] (Murphy et al. 2009, https://eric.ed.gov/?id=EJ861185); Paideia seminars often slid into teacher-dominated talk [M, observational] (Billings and Fitzgerald 2002) | Weak for critical thinking |
| **St John's College Great Books** | Reads original texts; seminar of 13 to 19; don rag each semester; senior essay | Discussion | No outcome study found [S] (https://www.sjc.edu/academic-programs/undergraduate) | Practice |
| **Pólya, How to Solve It** | Understand (unknown, data, condition), plan, carry out, look back | Teacher helps "not too much and not too little, so that the student shall have a reasonable share of the work" | [S] (https://en.wikipedia.org/wiki/How_to_Solve_It) | Practice; the "look back" step matches self-explanation evidence |
| **Munger's latticework and "iron prescription"** | Models from several disciplines; the other side's argument stated better than its supporters | Decisions | "If the facts don't hang together on a latticework of theory, you don't have them in a usable form" [S] (https://fs.blog/great-talks/a-lesson-on-worldly-wisdom/); iron prescription [S, secondary] (https://fs.blog/the-work-required-to-have-an-opinion/) | Practice |
| **Buffett's reading** | Large volume of primary documents | Own judgement | "Read 500 pages like this every day ... It builds up, like compound interest", reported by Todd Combs years later [S, secondhand] (https://quoteinvestigator.com/2018/10/20/pages/) | Practice |
| **Bridgewater believability** | Independent views, written and argued | Weighted by track record ("at least three successes") and ability to explain when probed | [S] Dalio, Principles (https://www.principles.com/) | Practice; useful as a rule for which sources count as expert |
| **Hamming, You and Your Research** | Work on important problems; Friday "Great Thoughts Time"; deep immersion | Doors open to others | "Knowledge and productivity are like compound interest" [S] (https://www.cs.virginia.edu/~robins/YouAndYourResearch.html) | Practice; about choice of problems, not method |
| **Paul Graham, writing as thinking** | Writing | Revision | "there's a kind of thinking that can only be done by writing" [S] (https://paulgraham.com/writes.html) | Practice, consistent with 3e |
| **Commoncog case library (Cognitive Flexibility Theory)** | Reads many messy real cases on one concept, criss-crossing | Reflection | Alpha test of 8 cases: feedback "decidedly mixed", lessons "tentative" [R] (https://commoncog.com/notes-on-building-a-business-case-library/) | Weak, early |
| **Klein cognitive task analysis, ShadowBox** | Decision at each point of an expert scenario | Compare with expert panel | See `../curricula/judgement-training.md` | Moderate |
| **Math Academy** | An answer to each problem, no hints mid-problem | Full solution after answering; failed lesson paused and retried | 95% first-try pass, 99% within two [R] | Practice, self-report |

### What the strong formats have in common
1. **A complete product made alone**: an essay, a memo, a recommendation, a line of analysis. Not a
   click, not a multiple-choice pick. This is where generation and writing-to-learn effects live.
2. **A delay between product and help**, from minutes (chess) to a week (tutorial, memo).
3. **An expert or opponent who attacks it**, one to one or in a small group. Abrami's dialogue plus
   mentoring is the measured version.
4. **A standard outside the learner**: the tutor's knowledge, the engine, the market outcome, the
   canonical solution. Without it, the attempt becomes his case-01.
5. **Repetition of the whole cycle**, weekly for years (tutorials, memos, chess games), which is the
   spacing and interleaving evidence at the scale of a degree.

One caution: these formats assume the learner already knows the material (Oxford admits on knowledge;
HBS teaches frameworks elsewhere). Open tasks without a frame failed for him (C41 to C43), so the econ
track uses them after the concept is taught with the template, not instead of teaching.

---

## 5. The chess-engine model and other rules for using a powerful tool without losing the skill

Chess is the one field where every serious learner has had a superhuman tool for 25 years, where the
tool is right almost every time, and where the skill it could replace (calculation) is still needed
because the tool is banned during play. It is therefore the closest match to a finance student who will
have AI at work but must still think in the room.

### 5a. What strong players and coaches say

- **Dvoretsky**, the most respected trainer of his era, in his final interview: without engines "we had
  to be very alert about not missing any tactical chances"; now "it finds these resources in an instant.
  Hence, we are not very tactically alert, and this is highly dangerous." Also: "The computer is quite
  essential ... But you need to use it carefully", and trainers must "use the computer to improve the
  quality of their work and not the other way around" [S]
  (https://en.chessbase.com/post/mark-dvoretsky-s-final-interview-part-ii).
- **WGM Dina Belenkaya** (Chess.com, 2025): step 1 analyse without the engine ("What was I thinking
  here?", find the "Point of No Return"), step 2 optionally with a stronger player, step 3 the engine as
  "a sparring partner, not a god"; going straight to the engine "isn't analysis. This is engine
  worship" [S] (https://www.chess.com/article/view/how-to-analyze-your-chess-games).
- **Nate Solon** (Zwischenzug): write down your thoughts before opening the engine, "because once you've
  seen the engine lines you can't unsee them"; full own analysis is optional; blitz gets a quick engine
  check only [S] (https://www.zwischenzug.gg/p/analysis-engine-on-or-off).
- **The counterpoint** (Dan Bock, Chess Improvement Lab): a quick engine review plus flashcards is far
  better than an ideal three-hour analysis you never do [S]
  (https://chessimprovementlab.substack.com/p/its-ok-to-just-run-your-games-through). Workload is not
  his constraint (C46), but the point stands: the rule must be light enough to keep.
- **Go after AlphaGo**: professional decision quality rose, with more novel moves, after superhuman AI
  appeared [M, correlational] (Shin et al. 2023). Top players used the AI to study, then played without it.

No controlled study compares players who analyse before the engine with those who do not; the rule is
coaching consensus, resting on the generation and retrieval evidence in section 3.

### 5b. The rules, translated

| Chess rule | Why it works | Econ-track version |
|---|---|---|
| Record what you thought during the game before any analysis | Preserves the real decision process; engine lines overwrite memory | Before the AI says anything about a case, he writes his call, his reason and the one number that drives it |
| Analyse critical moments yourself first, calculating lines on the board | Generation and calculation practice | He builds his own model, estimate or causal chain before seeing the expert's |
| Find the turning point yourself | Diagnosis is the skill | He names where his reasoning and the expert's first split |
| Then the engine, to check, and ask it specific questions | Feedback from an outside standard | The AI checks his work against the expert answer or the real outcome, one decision at a time, and answers his specific questions |
| Understand why the engine move works, not just what it is | Transfer | He writes, in one line, why the expert's move was better, and it returns on a new company within days |
| Play without the engine | The skill must exist without the tool | Cold tests, memos and estimates with the AI off |
| Engine during play is cheating | Competition protects the skill | Some sessions are AI-free by rule (section 6d) |

### 5c. The same rule from GPS and calculators
- GPS: habitual users navigated worse without it and declined faster over three years [M, small]. People
  who follow route instructions learn less about the route [S, cited in Dahmani and Bohbot]. Rule: when
  building a mental map (the structure of an industry, how a bank makes money), do not follow the AI's
  map; draw yours, then compare.
- Calculators: helped paper-and-pencil skill at every grade except the one where basic arithmetic is
  being formed [M]. Rule: the AI may do the arithmetic he has already mastered (he computes well, B10);
  it may not do the reasoning he is still forming (direction of effects, what a number proves, E11, E12).

### 5d. The general principle
**Use the powerful tool on the parts you have already mastered and to check the parts you are
learning; never to produce the parts you are learning.** What counts as "mastered" is decided by cold
tests, not by feel. This is Pólya's "reasonable share of the work" made measurable.

---

## 6. Design rules for the econ track: what he produces, what the AI may do, per step

These rules apply the evidence above to the session frames already agreed: the shared Commit, Check,
Compare, Close frame (`../structures/INTEGRATED.md` section 2) and the 40-minute business-judgement
session (`business-judgement.md` section 5). They add nothing to the machinery; they fix who writes
what, and when.

### 6a. Standing permissions

**The AI may:**
- set the problem, the protagonist and the job description (C41), with all the dated numbers the
  decision-maker had (C34), taken from sourced records, never invented (postmortem cause 4);
- teach a concept he has not met, using the template, before any question depends on it (B6, E7);
- ask questions: examiner, opponent, devil's advocate, cross-examiner of his memo;
- check his work against the expert answer, the canonical solution or the real outcome, step by step,
  and name the first step where he went wrong;
- give the next rung of the stuck ladder when he asks (section 6c);
- do arithmetic he has already passed cold, and fetch dated facts;
- hold the record, the recall queue and the schedule.

**The AI may not:**
- summarise a source he has been set to read. It may point to the page and the question the page
  answers;
- draft, outline or "improve" his memo, essay, model or causal chain. It may mark where an argument
  fails and ask the question that exposes it;
- give its own answer or the expert's answer before his written attempt;
- put the answer or its key number inside the question (B12, C11, C18);
- decide what he should conclude about a company. It may show what named experts concluded and what
  happened;
- praise the quality of his reasoning in general terms. Feedback names the specific step (Kluger and
  DeNisi, in `../curricula/ai-tutoring.md` 4f).

**Why these and not more.** Every "may not" is a use the trials link to lower unaided performance
(answer-first, text generation, AI-authored reasoning). Every "may" is a use linked to equal or better
learning (hints from an expert key, explanation after attempt, feedback on his steps, questioning).

### 6b. Per step of a session

The steps follow the business-judgement session and the shared frame. Times are for a 40-minute case
session; a concept unit is shorter but follows the same order.

| Step | He produces, unaided, before the AI responds | The AI may | The AI may not | Evidence |
|---|---|---|---|---|
| **0. Before the session: read** | Reads the assigned primary source himself (filing, letter, case pages), with one question to answer from it | Set the question; say where in the source the answer is | Summarise the source; answer the question | Stadler: search users reasoned better than ChatGPT users [M]; Oxford and HBS prep [S] |
| **1. Teach, if the concept is new** | Nothing yet; this is the only step that starts with the AI | Teach one new idea with the template: problem, generic example, picture, paths (A12, B1) | Ask a "why" question on an untaught mechanism | His 80% vs 27% (A12, A13); elaborative interrogation needs prior knowledge [M] |
| **2. Commit** | His call, his reason in one or two sentences, the one number or fact that drives it, and his confidence (0 to 100%) | Accept it and stay silent on its merit | Hint at the right answer, react to it, or rephrase it for him | Kumar attempt-first [M]; Kornell failed attempt [M]; calibration (3h) |
| **3. Build** | His reasoning: the causal chain with both paths (B3), the estimate with units (E3, E10), before-minus-after for any difference (E11) | Give data he asks for; ask "which way does this bend the decision?" as two named options the first time a direction step appears (E12) | Fill in any link of the chain | Productive failure attempt phase [M]; his two-option record [M, his data] |
| **4. Cross-examine** | Answers to the AI's attack: the strongest case against his call, stated by him (Munger's iron prescription), and a reply | Act as opponent and devil's advocate; ask the question a tutor or investment committee would ask | Supply the counter-argument before he has tried to state it himself | Tutorial defence [S]; Abrami dialogue g 0.38 to 0.42 [M]; Chiang devil's advocate [M, perception] |
| **5. Compare** | Reads the expert answer (analyst, case teaching note, what the company did and what happened) and marks where his reasoning first split from it | Show the expert reasoning one decision at a time, with the cues that drove each move; say what the outcome was and warn that outcomes also reward luck | Show the expert answer before step 2 is written; blur his reasoning into the expert's | Loibl consolidation [M]; ShadowBox and guess-the-move (`judgement-training.md`) |
| **6. Explain the gap** | One line: why the expert's move was better (or why his own stands), in his words | Check the line against the key; ask one follow-up at most | Accept "I see" or "makes sense" as an explanation (Graesser, in ai-tutoring.md) | Self-explanation g = 0.55 [M]; illusion of explanatory depth [M] |
| **7. Close** | One-minute paper: the most important thing learned, the muddiest point, and "next time I see X, I do Y" | File the Close line into the recall queue; build a new-surface item for the muddiest point | Write the Close line for him | One-minute paper in economics [M]; writing with metacognitive prompts 0.48 [M] |
| **Weekly: the memo** | A memo on one company decision, argued to a conclusion, in his own words. Starts short (one page) and grows as the rubric bar is met | Read it cold like a tutor or investment committee; mark the three weakest claims and ask the questions; score it on a fixed rubric against an expert memo | Edit sentences, restructure, suggest wording, or write any part | Writing to learn [M]; Amazon, Columbia, Oxford [S] |
| **Recall queue (daily)** | Answers from memory, new numbers and new companies every time | Mark and show the reason after he answers | Show the answer first; reuse the same surface | Pan and Rickard transfer [M]; Dunlosky [M] |

### 6c. When he is stuck: the ladder, unchanged, with one addition
The order already agreed (`../structures/INTEGRATED.md` item 4) keeps his thinking central because each
rung leaves the last step to him:
1. point at his own earlier answer or numbers (D1, 15 of 17);
2. shrink to two named options (D4, E12);
3. one everyday picture (D2);
4. the answer with the reason per line, when he asks after two failed hints (C19), followed by his
   one-line explain-back and a new-surface version due within days (D7: retained only 1 of 3 without it).

**The addition:** a rung is served only after he has written something at the previous rung. "idk" with
nothing written gets rung 1, not rung 4. This is the chess rule applied to hints, and it answers the
Aleven finding that learners skip hint levels in under a second (`../curricula/ai-tutoring.md` 2c).
If a whole part leaves him lost (C43), the fix is still D8: rebuild the part from the template, not
climb the ladder.

### 6d. AI-off sessions
Once a week, one task is done with the AI unavailable until the end: a memo draft, an estimate set, or a
case call. The AI then marks it. This is "playing without the engine" (5b) and it produces the cold
measure in section 7. It also trains the skill he will need where AI is not allowed: exams, interviews,
live meetings.

### 6e. As he improves, and what this is not
The tool's share grows only as cold scores show mastery (5d): arithmetic and look-ups first, reasoning
last; the teaching step shrinks via the placement check (expertise reversal, `../curricula/skill-methods.md`
A2). It is not open investigation (every task has a job description, stages, data and an expert answer),
not withholding facts (new concepts are taught first, B6), and not endless Socratic questioning (one
follow-up "why" at most; 44.3% of expert edits to LearnLM fixed over-questioning).

---

## 7. How to measure that his independent thinking is growing

All measures are taken with the AI switched off, and all go on the one dashboard already specified
(`../structures/INTEGRATED.md` section 7). Thresholds marked "trial" have no research basis for this
exact use and are reviewed after 8 weeks.

### 7a. The measures

| Measure | How | Why this one | Healthy | Alarm |
|---|---|---|---|---|
| **Cold 7-day score** | Same skill, new numbers and new company, no AI, 7 days after the unit | Unaided performance is what the trials found AI can hide (Bastani, Liu) [M] | at or near the skill's bar | 10+ points below the in-session score |
| **Transfer task** | A company or industry he has never studied, same type of decision | Transfer is the aim; testing supports it (d = 0.40) [M] | at the bar | below it for 2 checks running |
| **Weekly memo, rubric-scored against an expert memo** | Fixed rubric: claim, evidence, numbers, counter-argument, conclusion; scored blind where possible; every 4th memo checked against an outside expert answer | Writing quality is the product the formats in section 4 train | rising over 8 weeks (trial) | flat for 4 weeks, or scores rising while the cold score falls |
| **Calibration** | Predicted score vs actual on every cold check; for forecasts, Brier score once they resolve | AI inflates perceived learning (Kumar, Bastani, Prather) [M]; calibration is trainable (`reading-evidence.md`) | gap of 10 points or less after 4 weeks | gap above 20, or always over-predicting |
| **Explanatory depth check** | Rate understanding 1 to 7, write the mechanism, re-rate | Rozenblit and Keil [M] | re-rating falls by 1 point or less (trial) | falls by 3 or more |
| **Commit-before-help rate** | Share of steps where he wrote an attempt before any AI help, from the session log | The condition that separated help from harm (Kumar, Bastani) [M] | 100% by rule; logged to catch drift | any step where the AI answered first |
| **Help depth** | How far down the stuck ladder each question went | Racing to the bottom-out hint predicted lower learning (Baker, in ai-tutoring.md) [M] | most stalls end at rungs 1 to 2 | rung 4 on more than a quarter of questions for 2 weeks (trial) |
| **Answer length and own-word share** | Length of his reasons and memos; phrases copied from the AI's messages | Kosmyna: LLM users could not quote their own essays [M, weak]; Contractor and Reyes automation vs augmentation [M] | reasons lengthen as topics harden | reasons shrink to one word, or wording mirrors the AI's |

### 7b. Warning signs of outsourcing (any two in a week: stop and review the step order, not him)
1. High in-session scores with low 7-day cold scores (the Bastani signature).
2. Asking for the answer before writing anything, or "idk" as the first reply to a question he has the
   pieces for.
3. Reasons getting shorter while scores stay high.
4. Memo wording that echoes the AI's questions or the expert answer he saw last week.
5. Predicted scores rising while cold scores are flat (confidence without competence: Lee, Prather).
6. Sessions that "feel easy" every time (Stadler: ease went with weaker reasoning).
7. Skipping the AI-off task.

His record says requests for answers came from overload (7+ questions, or two failed hints), so first
check message size and any missing teaching step (B6, B8).

### 7c. What not to measure
- How the session felt, or his rating of the AI's help: perceived learning is the variable the trials
  show AI distorts [M].
- In-session accuracy on the AI's own questions as proof of mastery (postmortem cause 5; teacher-made
  tests show about three times the effect of independent ones).
- Hours or pages. Deliberate practice explains under 1% of variance in professions [M]; feedback matters
  more than volume.

---

## 8. Gaps

- **No trial of these rules on an adult self-learner in finance.** Every controlled AI study here is on
  school or undergraduate maths, writing, science or programming. The rules are carried over.
- **The EEG evidence is weak.** Kosmyna et al. is an unreviewed preprint; its key comparison had 18
  people; brain connectivity is not a learning outcome. It should not be cited as proof that AI damages
  thinking.
- **Several AI results are surveys or correlations** (Lee: self-report; Gerlich: cross-sectional;
  Go: before and after). They agree with the trials but cannot establish cause alone.
- **The Google effect is disputed**, and the GPS longitudinal result rests on 13 people.
- **Two key 2026 studies are preprints** (Liu et al.; Contractor and Reyes). Their abstracts were read,
  not the full papers; Contractor and Reyes' sample size was not in the abstract view.
- **No outcome study of the Oxford tutorial, the HBS case method, Amazon memos, Great Books seminars,
  Munger's latticework or Bridgewater's believability** was found. They are graded "practice". The
  measured support for their shared structure comes from writing-to-learn, testing and critical-thinking
  meta-analyses, which are mostly school studies.
- **No controlled study of "analyse before the engine" in chess** was found; it is coaching consensus
  backed by generation and retrieval theory.
- **Devil's-advocate AI** has been tested for perceived quality in group decisions, not for its effect on
  an individual's later unaided reasoning.
- **The Chizmar and Ostrosky sample (N = 607) and Crouch and Mazur figures** came from search-result
  text and citing sources; the full papers were not read.
- **Abrami's subgroup numbers** come from the Clearinghouse Unterricht summary of the paper, not the paper.
- **Kumar et al.'s exact effect sizes** were not obtained (the PDF host refused connection); only the
  direction and design are reported.
- **Thresholds in section 7** (explanatory-depth drop, help depth, memo trend) have no research basis for
  this use and are trials.
- **Whether AI-off weeks lower his engagement** is untested; his record has no data on it.

## Pages to open in the browser

These refused automated fetch or returned only binary; they hold numbers this file could not confirm.

- Kumar et al. 2023 full paper (effect sizes): http://jakehofman.com/pdfs/llms-for-math-education.pdf
- Gerlich 2025 (correlation values): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5082524
- Stadler, Bannert, Sailer 2024 full text (effect sizes): https://opus.bibliothek.uni-augsburg.de/opus4/files/114673/114673.pdf
- Murphy et al. 2009 discussion meta-analysis abstract: https://eric.ed.gov/?id=EJ861185
- Abrami et al. 2015 full paper: https://knilt.arcc.albany.edu/images/9/9b/Critical_thinking_.pdf
- Chizmar and Ostrosky 1998: https://www.tandfonline.com/doi/abs/10.1080/00220489809596436
- Bezos 2004 memo email (primary): https://www.cnbc.com/2018/04/23/what-jeff-bezos-learned-from-requiring-6-page-memos-at-amazon.html
- Dalio believability principle: https://www.principles.com/principles/633d5d13-8610-425f-ad62-cd62347d9165/
- Pólya's "reasonable share of the work" passage (primary): https://www.hlevkin.com/hlevkin/90MathPhysBioBooks/Math/Polya/George_Polya_How%20to%20Solve%20It.pdf
- Contractor and Reyes 2026 full paper (sample size, methods): https://arxiv.org/pdf/2607.08849
- Liu et al. 2026 full paper (effect sizes): https://arxiv.org/pdf/2604.04721
