# ScaleDojo's method, teaching and questions, reconciled with the FaizOS teaching system

Written 2026-10-02 for C50 ("The methods, the way of teaching, the questions, all need to be reconciled").
Scope: how ScaleDojo teaches, explains, asks, marks, gates and reviews, set element by element against how
FaizOS does the same thing, with a decision for each: **ADOPT** ScaleDojo's way, **KEEP** ours, or **MERGE**.
Content (which chapter maps to which unit) is in `scaledojo-reconciliation.md` and is not repeated here.

**Sources read for this file.**
- ScaleDojo (private study copy, licensed to Faiz): `private/scaledojo/INDEX.md`; chapters in full from all
  five courses: GenAI (all 3 welcome chapters; temperature and sampling; economics of LLM calls; function
  calling; evaluating RAG faithfulness; error handling and retries for agents; accuracy, precision and recall;
  how to approach any GenAI design; worked example enterprise RAG), HLD (client-server model; how to structure
  any design answer; worked example URL shortener), LLD (the LLD interview framework; Strategy), API design
  (status codes; how to approach any API design interview), Forge (editor and grading; variables and types;
  how to approach any algorithm problem); `scaledojo_paid.json` (all 1,085 quiz items and 358 weak/strong
  pairs, measured with python3; items and pairs read in full for 12 chapters; the 58 GenAI lab levels);
  `scaledojo_levels_unlocked.json` (GenAI level 1 and all 8 tutorial levels in full); `pages/` (roadmap,
  lab, cheatsheet, home). The earlier analysis `scaledojo-method-analysis.md` was checked against the raw
  files: its quiz counts (1,085 items, all 4 options, correct answer at B in 406, median explanation
  28 words) reproduce exactly.
- FaizOS: `.claude/skills/faiz-teach/SKILL.md`, `docs/research/structures/INTEGRATED.md` and the five structure
  files, `learn/check_unit.py`, `learn/engine.py`, `docs/research/audit-pedagogy.md`, the gap audits, all 7
  units in `learn/units/` (all pass the checker today), and `docs/learning-evidence.md` (A1 to A13, B1 to B14,
  C1 to C50, D1 to D8, E1 to E12).

**Licence.** ScaleDojo text is never copied here. Quotes are under 15 words and attributed; everything else
is paraphrase with the file it comes from. Numbers are ScaleDojo's own stated figures (attributed) or rows of
`learn/facts.md`.

---

## 0. The decisions at a glance

| # | Element | ScaleDojo | FaizOS | Decision |
|---|---|---|---|---|
| 1a | Order inside a lesson | objectives, define the concept, 2 or 3 sections, summary card, optional demo, then pair and quiz after the text | problem first; show (worked example), try together, then alone; close | **KEEP** ours |
| 1b | "How to approach any X" frameworks | a 4 or 5 step procedure per course (GenAI, HLD, LLD, API, Forge) | code has subgoal labels (`pattern:`); design has rung steps; no shared GenAI procedure | **ADOPT** as subgoal labels, from the first worked example |
| 1c | Tutorial scaffolds (analogy, traced data flow, break it, ghost nodes) | GenAI tutorial levels, faded away by level 1 | pictures, path tracing, label items, completion rungs, spread across skills | **MERGE**: use the four as named show and try elements; fade them the same way |
| 1d | Worked examples | 24 full expert walk-throughs, only at the end of each course, never faded | worked examples first in every unit, faded by rung | **KEEP** ours; ScaleDojo's are source material |
| 2a | Explanation length and voice | about 580 words a chapter, median sentence 21 words, interview voice | at most 2,600 characters a step, median sentence 12 words, plain words, glossary checker | **KEEP** ours |
| 2b | Code explanation | one caption line before, one paragraph after on what it prints | "How this code works" line by line plus why it is built that way (C48) | **KEEP** ours, **ADOPT** the one-line purpose caption |
| 2c | Summary tables ("matching settings to the task", "reading the signals") | one per chapter | tables inside show steps, not always a closing summary | **ADOPT** as the last block of the last show step, and as card source |
| 3a | Multiple choice | 3 items a chapter, 4 options, recall, flawed lures, optional | open answers; lettered options only in try steps, lures mapped to his errors (code-01) | **MERGE**: options allowed in practice with real lures; scored items need a reason |
| 3b | Explanation after answering | says why the right option is right (median 28 words) | a prepared reframe, `Two options`, `Feedback if` per wrong option, `Worked answer` | **KEEP** ours |
| 3c | Weak vs strong answer pairs | 358, read after the chapter | used as a worked example (design-01); the write-first drill exists only on paper (no session file) | **MERGE**: write first, then compare on four moves; build the drill |
| 3d | "A colleague claims X" prompts | 35% of pairs | already used: llm-02 New cases 1 and 3, production-01 item 8 | **KEEP** and make it a standard item shape |
| 3e | Lab missions and checklists | each mission states the answer; pass = all ticked | the design is written before any checklist | **KEEP** ours; missions are the after-check only |
| 3f | Lab hints | concept, insight, then ACTION (the answer) | own earlier answer, two options, Help block, worked answer said back | **KEEP** ours; ScaleDojo hints are raw material for Help and Key lines |
| 3g | Lab simulations | three fixed outcome lines; numbers can contradict the brief | real runs only | **KEEP** ours; ScaleDojo outcomes become What-if items only after a numbers check |
| 4 | Difficulty and unlocking | tiers by topic; labs unlock on completion; Act 0 tutorial then a steep jump | rungs, mastery bar on 2 units, 7-day cold, retry, parallel unit | **KEEP** our gating; **ADOPT** the per-level scaffold fade |
| 5 | Marking and gating | quiz 70% or just reading passes a chapter; XP; certificates by completion | Score lines, mean of scored steps at the skill's bar, hints count half, cold at 7 days | **KEEP** ours |
| 6 | Review | none: no spacing, no flashcards (the cheatsheet page saved empty), mixing only in capstones | FSRS queue, cards with second surfaces, Retry and Cold | **KEEP** ours; **ADOPT** ScaleDojo's block-then-mix order for the first two weeks (audit M6) |
| 7 | Gamification | XP, leaderboard, stickers, certificates, detective and film costume | none | **SKIP** (keep the named client and stakes only) |

The rest of this file gives the evidence for each row, then the ordered changes (section 8), the template
(section 9) and one unit built with it (section 10).

---

## 1. Sequence of a lesson

### How ScaleDojo does it
- **Every chapter has one shape** (`scaledojo-method-analysis.md` section 1, rechecked on the 18 chapters read):
  a "You'll learn to" list; an opening that defines the concept (72% of chapters) or links to the last one
  (24%); two or three sections; a takeaway card or table; in GenAI sometimes an interactive demo; then, after
  the text, the weak/strong pair, three quiz items ("Check Yourself") and in half the chapters a "Ready to
  Build This?" link to a lab level. Chapters are "usually two to four minutes each"
  (`learn/genai/welcome/how-this-course-works.md`).
- **The problem-first opening exists but is rare.** The economics chapter opens on a CEO who must cut a
  $52,000 monthly bill to $15,000; the retries chapter on a ten-step DevOps workflow killed by one DNS timeout.
  Most open with a definition (precision and recall: "Accuracy ... is the most intuitive metric").
- **Worked examples come last.** In GenAI, the whole-system worked examples sit in module 17 of 20, after a
  framework chapter (`how-to-approach-any-genai-system-design.md`): clarify (scale, latency, budget, safety),
  name the core capability (generation, retrieval, agency, multi-modality), compose the pipeline from known
  patterns, layer in safety, cost, resilience, observability and evaluation. HLD gives its 5-step loop in
  module 0 and reuses it in every worked example; LLD, API design and Forge each have their own 5-step
  procedure. Worked examples are never faded and only 1 of 30 asks the reader to predict anything.
- **Analogies live in the lab, not the chapters.** All 8 GenAI tutorial levels carry an `analogy` (a
  plain-words version and a one-line picture, for example memory as a notebook the AI reads before every
  reply), a `data_flow_example` (one request traced through each stage with real example values), a
  `break_it_challenge` (remove a part and say what happens) and `ghost_nodes` (the components pre-placed,
  faded, for the learner to fill). The last tutorial level drops the analogy; standard level 1 drops all four
  and keeps only hints and outcome lines (`scaledojo_levels_unlocked.json`, genai -8 to 1). That is a real,
  if steep, fading sequence.

### How FaizOS does it
Every unit opens with a show step that states the problem first, then shows (worked example or worked
demonstration), then tries with feedback, then scored items, then the Close line
(`check_unit.py` lines 123 to 131 enforce show first, close last, scored only after a show and a try). Each
show step adds at most 3 new ideas (`MAX_NEW`, line 35). Each skill has its own shape: LLM behaviour (Goal and
odd result, How it works, Predict, Run and compare, Wrong idea fixed, Checks, New cases); code (Goal with
subgoal labels, Show and Try with me five times, Your turn); design (Toolbox, Worked example per decision,
Guess the move, Your move); evaluation (rule, two worked examples, finish the expert's work, warm-ups,
batch); production (worked example and your turn, three times, Lever, Quick sets).

### Decision
- **KEEP our order.** Show, try, then alone is Rosenshine's sequence (2012) and the worked-example effect for
  novices (Sweller; Renkl and Atkinson on fading). His own record is the strongest single argument: the same
  day, problem-first parts with a tiny example scored 80% and parts without them 27% (A12 vs A13, B1, B4).
  ScaleDojo's concept-first opening and passive reading are the format that failed him (A8, A11). Chapters
  with up to 9 new ideas (precision, recall, F1, ROC, AUC, weighting, SMOTE, undersampling and the confusion
  matrix in one 10-minute chapter) are the overload he named in C49 (B5: about 8 new things got 0 answers,
  twice).
- **KEEP whole-task-first for design.** ScaleDojo teaches parts first and composition last; our design ladder
  starts with a whole, simple task (class C1) and grows it (4C/ID, `gap-audit-system-design.md` line 55).
- **ADOPT the "how to approach" procedures as subgoal labels**, given in the first worked example of a class
  and labelled on every worked example after it. Labelled subgoals help novices transfer procedures
  (Catrambone 1998; Margulieux and Catrambone 2016, already cited in `structures/code.md`), and code-01 already
  does this with its four-step `pattern:` header. ScaleDojo's own mistake is giving the GenAI framework only at
  the end; we give the labels at first contact and fade the prompting.
- **MERGE the four tutorial scaffolds into named step elements**, faded the way ScaleDojo fades them:
  - *analogy one-liner* = our one everyday picture per idea, plus "where it breaks" (B2: 24 of 30; D2: 8 of 10);
  - *traced data flow* = one request traced through each stage with example values, a show-step element for
    design and LLM units (B3: paths spelled out fixed 3 of 5 that were unanswered);
  - *break it* = a label item (which failure appears: crash, quietly wrong, fine, or which symptom), as a try
    step, never a simulation he must run in his head (B11: label only 5 of 6; simulate broken code 0 of 4);
  - *ghost nodes* = a completion problem (the pipeline given, his part blank), which is design rung 3 already
    (`system-design.md` 3b).
  Rung 1 and 2 units carry all four; from rung 3 the picture goes; from rung 5 only the brief remains.
- **ADOPT the "Ready to Build This?" bridge** as a unit header line `outside:` naming the matching ScaleDojo
  level, served by the engine once the unit and its cold check pass (section 8e).

---

## 2. Explanation style

### How ScaleDojo does it
- About 580 words a chapter (median; `scaledojo-method-analysis.md` section 1). Measured here over all 93 GenAI
  chapters: median sentence 21 words, mean 27, and 27% of sentences over 30 words. The voice is an
  experienced engineer speaking to an interview candidate ("the exact thing an interviewer is actually
  screening for", how-to-approach chapter).
- Jargon is handled unevenly. Some terms are defined in brackets ("raw output scores (logits)", temperature
  chapter); others arrive bare: softmax in the same chapter, "OpenAPI spec" in function calling, "anaphora" as
  a level concept. The Forge Python chapter introduces int, float, str, bool, None, dynamic typing, `type()`
  and the REPL in one 5-minute read.
- Code: one caption line before the block naming its purpose ("A simple, stdlib-only cost calculator",
  economics chapter), then one paragraph after saying what it prints. No line-by-line reading. Forge marks some
  blocks "Try it yourself" (runnable in the browser).
- Each chapter ends its body with a summary card or table: settings matched to tasks (temperature), what each
  low score points at (RAG evaluation), stacked cost levers (economics).
- Numbers are often marked illustrative ("the ratio between tiers is the point here", economics chapter code
  comment). The ones checked are consistent with their own code: the temperature chapter's 98% at T=0.2 and
  1.3% at T=2.0 reproduce when its program is run.

### How FaizOS does it
Each step is at most 2,600 characters with code (`MAX_BODY`), one step per message, plain words; any watchlist
term must be explained right after it (`check_unit.py` lines 194 to 207); every code block has a **How this
code works** block of at least 200 characters (lines 154 to 156, 218 to 219); every number comes from a saved
run or a verified `facts.md` row (lines 83 to 100). Measured over the 7 units: median sentence 12 words, 4%
over 30 words.

### Decision
- **KEEP ours.** He rejected long and jargon-heavy text more than any other feature (C1 broken 5 times, C5,
  C21, C33; A8; B8). Segmenting and plain wording are moderate-to-strong evidence (Mayer's segmenting and
  coherence principles). ScaleDojo's length per idea is fine; its sentence length and undefined terms are not,
  for him.
- **KEEP "How this code works" line by line** (C48; C24: he reads and judges code, so reading is the skill).
  ScaleDojo's after-paragraph tells him what the code printed, which is the read-back question type he
  complained about (C36).
- **ADOPT the one-line purpose caption above each code block** ("This program: ..."). It is signalling (Mayer;
  moderate), costs one line, and answers the "why is this here" question before he reads. It does not replace
  the How block.
- **ADOPT the closing summary table** as the last block of the last show step of a unit, built only from the
  unit's own runs or facts, and use its rows as card sources. Signalling and dual coding (moderate); his
  record: tables of his own numbers recovered him 15 of 17 times (D1).
- **MERGE ScaleDojo prose as source text.** A show step may quote ScaleDojo (under 15 words) or adapt it
  closely with the chapter named (llm-02 does: the merge toy from the tokenization chapter, line 38), but it is
  rewritten to our sentence length and glossary rule. Its numbers are used only after a saved run or a
  `facts.md` row confirms them (section 3g shows why).

---

## 3. Question types

### 3a. Multiple-choice quizzes

**ScaleDojo.** 1,085 items, 3 per chapter (22 chapters have 4), every item 4 options. About three quarters ask
for a fact or an explanation of what the chapter just said; under 10% ask him to apply or judge. Lures are
built by stacking absolute words ("every single", "regardless", "no matter") or by padding: for example the
top-p item's lure says the two settings are "exactly identical mechanisms ... for no real technical reason at
all" (`scaledojo_paid.json`, temperature chapter). An options-only strategy that never reads the question
scores 70% (`scaledojo-method-analysis.md` section 2). New finding: 40 items share under 30% of their key words
with their own chapter, and 20 of those match the chapter before better (for example, the first item under
"Evaluating RAG: Faithfulness" asks about follow-up questions, the previous chapter's topic). Whether this is
ScaleDojo's fault or the scrape's, any item reused must be checked against the chapter it claims to test.
Passing needs 70%, and reading the chapter also counts as passing, so the quiz is optional
(`how-this-course-works.md`).

**FaizOS.** Answers are open (a number, a label, a line of reason). Lettered options appear only inside
practice: code-01 Try with me 1 (lines 83 to 118) offers four options, and its Key maps every wrong option to
a known error ("A = E4, the dict vs the value inside it"); design-01 Guess the move offers the four real moves
with a `Feedback if` line for each wrong pick. `Two options` is the second move of the stuck order, prepared
in every try and scored Key (`check_unit.py` lines 145 to 148).

**Decision: MERGE.**
- Multiple choice is good practice when the lures are real competitors: practice tests with MC gave g = 0.70
  in Adesope et al. 2017, no worse than short answer (g = 0.48), and Little, Bjork and colleagues 2012 showed
  competitive lures make the learner retrieve why each is wrong. So lettered options stay allowed in **try**
  steps, with lures taken from his error list (E1 to E12) or from ScaleDojo's four weak-answer types
  (hand-wave, accepts a flawed proposal, wrong mechanism, naive fix), never from absolute-word padding.
- A **scored** item never rests on picking a letter alone: with four options a guess scores 25% and ScaleDojo
  shows option cues push it to 70%. A scored item with options must award part of its marks for the one-line
  reason, as llm-02's Score lines already do (0.5 answer, 0.5 reason). This is a measurement rule, not a
  learning claim.
- A ScaleDojo quiz item is reused only as (1) an open Check question on the same point, (2) its single most
  competitive lure becomes the `Two options` partner, (3) a card. Absurd lures are dropped. Recognition is
  never mastery evidence (`system-design.md` line 305 already says so).

### 3b. Feedback shown after an answer

**ScaleDojo.** Every item has an explanation, median 28 words, that restates why the right option is right;
only about 18% touch any wrong option. The weak/strong pair is shown in full whatever the learner thought.

**FaizOS.** Right: one line naming what was right. Wrong: say so, one reframe, one hint (SKILL.md lines 53
to 58), then the stuck order, every line prepared in the Key.

**Decision: KEEP ours.** Elaborated feedback that addresses the specific error beats a bare correct answer
(Wisniewski, Zierer and Hattie 2020, d = 0.48 overall, larger for high-information feedback; Shute 2008). Our
`Feedback if` and `Wrong options` lines do this; ScaleDojo's explanations do not. Make it a checker rule
(section 8d, rule 1).

### 3c. Weak vs strong answer pairs (interview signals)

**ScaleDojo.** 358 pairs, one per chapter, shown after the text to be read. 77% put the reader in a situation
(42% a scenario, 35% "a colleague or stakeholder claims X"). The strong answer is about 6 times longer and adds
a trade-off (39% vs 1%), an alternative (38% vs 1%) and a check or metric (39% vs 8%). Two problems for a
novice found here: (1) strong answers can rest on ideas the chapter never taught. The client-server chapter's
strong answer turns on idempotency, which it says is covered later; the Python variables strong answer turns
on runtime versus compile-time checking. A crude word check: for 152 of 358 pairs, more than half the strong
answer's long words do not appear in its chapter. (2) Strong answers carry numbers that need checking: the
tokenization pair's strong answer converts characters to tokens with a ratio that `facts.md` (line 45 to 49)
says overstates characters per token for the newest Claude models.

**FaizOS.** `system-design.md` format 7 already specifies the right use: prompt only, he writes 2 to 4
sentences, names the weak answer's type, marks which of four moves (mechanism, consequence, alternative with
its cost, check) he had. But it never runs: `engine.py` line 139 lists the design drill only if
`learn/sessions/design-drill.md` exists, and `learn/sessions/` does not exist. Inside units, design-01 uses
the memory pair as its first worked example (lines 124 to 162), which is a sound use on first contact.

**Decision: MERGE.**
- First contact: a pair may be the worked example (as in design-01): he studies the strong answer as a model.
- After the idea is taught: **write first, then compare**. He answers the prompt; then the weak answer (he
  names its type and the one thing it misses); then the strong answer (he marks his four moves and rewrites
  the missing one). Comparing correct with erroneous examples beats correct ones alone (Durkin and
  Rittle-Johnson 2012; Alfieri et al. 2013, d = 0.50; McLaren et al. 2016 on delayed tests), and writing first
  is Constructive where reading is Passive (Chi and Wylie 2014). This is generation after instruction, so it
  does not break the "nothing asked before it is taught" rule.
- **Only taught moves are scored.** If the strong answer uses an idea he has not had, that part is cut from
  the compare, or the pair waits for the unit that teaches it (`gap-audit-system-design.md` S13; his E7: 6
  misses traced to untaught rules).
- **Every number in a strong answer is checked** against `facts.md` or a run before it is shown.
- The weak answer is the refutation target in the LLM "Wrong idea fixed" step (refutation texts, Schroeder
  and Kucera g = 0.41, cited in `llm-behaviour.md`).

### 3d. "A colleague claims X" items

ScaleDojo's commonest prompt shape (35% of pairs) is already ours: llm-02 New case 1 ("The provider charges
more per token for Roman Urdu", line 162) and New case 3 (the length rule, line 196); production-01 Quick set 2
item 8 ("saves $0.0115 a call"). **KEEP**, and name it in the structures as a standard scored shape: the claim,
then "right or wrong, and why", marked on the verdict and the reason. It trains exactly his weak point, judging
what a number or claim proves (E11, E12), and it is the form judgement takes at work.

### 3e. Lab missions, checklists and the pass rule

**ScaleDojo.** GenAI level 1 (QuickChat) has 7 missions; each states the move ("Add Conversation Memory",
"Enable summarization after 20 turns"). Every mission seen is a presence or threshold check. The level passes
when they are ticked; HLD passes on closeness to one reference design.

**FaizOS.** Design format 8: he writes the design and its numbers from the brief alone, then builds, and only
then reads the missions as an after-check; a valid alternative that meets every brief number passes.

**Decision: KEEP ours.** A checklist that states the answer invites copy-and-tick, the gaming pattern most
linked to low learning (Baker et al. 2004), and it leaves no decision to make (his C35, C39: decisions must
be real). ScaleDojo's missions remain useful as the Key's "expert move" (design-01 does this, paraphrased).

### 3f. Lab hints

**ScaleDojo.** 3 to 5 per level in a fixed ladder: a concept line ("CORE CONCEPT" or "STATELESS MEANS"), an
insight line, then "ACTION", which is the answer (GenAI level 1 and tutorial -6). Forge's hint system, the
Blacksmith, adds hints written for the learner's own attempt.

**FaizOS.** Stuck order: his own earlier answer or the show step it uses; two options; the step's Help block
(a second worked example on a new surface); the worked answer, which he says back. After a hint a right answer
scores 0.5; after the worked answer, 0 (SKILL.md lines 40 to 41, 59 to 63).

**Decision: KEEP ours, use theirs as raw material.** Our first move works for him 15 of 17 times (D1) and a
second worked example is better evidenced than a bottom-out answer (Aleven et al. 2016 on hint ladders: they
help when the learner explains the last hint, and fail when he races to it). ScaleDojo's concept hint maps to
our stuck move 1, its insight to `Two options`, its ACTION to `Worked answer`. When he does an outside
ScaleDojo level and opens an ACTION hint, the rule is the same as ours: he says it back with the reason, and
the outside score notes the hint.

### 3g. Lab simulations

**ScaleDojo.** GenAI `simulation_scenarios` are three fixed outcome lines per level; the tutorial
`break_it_challenge` asks him to imagine the failure. The numbers can contradict their own brief: QuickChat's
mission says summarise after 20 turns while its outcome line says memory summarises at turn 15; its brief sets
$5 per 1,000 requests for 10K daily users at 5 messages each (50,000 requests, so $250 a day), while the outcome
line calls about $47 a day "within $50 budget" (`scaledojo_levels_unlocked.json`, genai 1;
`gap-audit-system-design.md` R2 found the same). Murphy's Lab and the AI review could not be inspected.

**FaizOS.** Every output shown comes from `learn/runs/` with its command, or `facts.md` (SKILL.md "Honesty";
`check_unit.py` lines 225 to 230).

**Decision: KEEP ours.** A simulation helps when the learner acts in it (D'Angelo et al. 2014, g = 0.67);
reading three canned outcome lines is not a simulation, and contradictory numbers teach the wrong
arithmetic to someone whose strength is arithmetic. A ScaleDojo outcome line becomes a What-if item only after
its numbers are checked against the brief.

---

## 4. Difficulty progression and levels

**ScaleDojo.**
- Courses run in tiers from foundations to a capstone tier, topic by topic; "read in order the first time
  through" (`how-this-course-works.md`). Chapter difficulty is not marked.
- Labs: GenAI has 8 tutorial levels (unscored, scaffolded) then 50 standard levels in 5 acts. Difficulty is
  steep and skewed: 7 Tutorial, 5 Easy, 2 Easy-Medium, 7 Medium, 4 Medium-Hard, 14 Hard, 18 Expert, 1 Legendary;
  roles from fresher to staff. Each level unlocks when the previous one is cleared ("Complete Level 3 first to
  unlock Level 4"), with an "Architect's Sandbox" option to skip the order (`pages/lab.md`).
- Scaffolds fade from tutorial to standard (section 1), but in one jump: tutorial -1 has 21 missions, ghost
  nodes and a traced data flow; level 1 has none of them.

**FaizOS.** Per skill, units at rungs; up one rung after 2 units at the bar, down one after 2 below the floor
(bar minus 20); mastery = the bar on 2 units in a row plus the same bar cold at 7 days; a miss gets the Help
blocks and a Retry on a new surface; a second miss moves to a parallel unit (`engine.py` lines 149 to 195;
INTEGRATED 2.5). Design climbs study, completion, faded, full design (`system-design.md` 3b).

**Decision: KEEP our gating; MERGE their fade.**
- Unlock by completion lets him advance on a misunderstanding; mastery learning with a corrective loop is one
  of the best-evidenced methods there is (Bloom 1984; Guskey; Kulik, Kulik and Bangert-Drowns 1990). Keep the
  bar, the Retry and the cold check.
- ScaleDojo's tutorial-to-standard jump is the expertise-reversal problem in reverse: support removed all at
  once. Our rungs fade one support at a time (Kalyuga). ADOPT ScaleDojo's scaffold list as the named supports
  that fade, rung by rung (section 1 decision).
- ScaleDojo's difficulty labels are not used; our rung and the skill's bar say where he is. A ScaleDojo level
  is an outside task matched to the class he has mastered, not to its label: a "Hard" level for a class he has
  mastered is fine; an "Easy" level for an untaught class is not.

---

## 5. Feedback and assessment

**ScaleDojo.** A chapter is passed "by reading it or by passing its quiz at 70% or higher"
(`how-this-course-works.md`). Labs pass when every mission is ticked; an AI review gives a second opinion; Forge
runs hidden test cases in a sandbox, marking on whether every case passes, with a target complexity shown
separately (`forge-editor-and-grading.md`). XP per chapter and level; a global leaderboard; certificates count
levels completed. No delayed check exists anywhere.

**FaizOS.** Each scored step has a `Score:` line (0 to 1, parts named); a right answer after a hint scores 0.5;
the unit passes at the skill's bar on the mean of scored steps (code, LLM, production 90; evaluation 80;
design 70); he predicts his score first (calibration only); try steps are unscored with a first-try alarm under
70%; the 7-day cold check is calendar-based; the dashboard shows main score, cold score and prediction gap,
with an alarm when cold falls 10 or more points below the session score.

**Decision: KEEP ours, ADOPT Forge's hidden tests.**
- Reading as passing measures nothing; a 3-item quiz gettable at 70% without reading measures little. Delayed
  tests are what predict retention (Cepeda et al. 2006; Rawson and Dunlosky on successive relearning), and his
  record shows why the cold check matters: answers he was given ended the stall 6 of 6 times but were kept only
  1 of 3 times (D7).
- Forge's hidden tests are the best check ScaleDojo has: objective, step-level, and they catch "passed the
  visible example" (his E1, code that runs and is quietly wrong). `code.md` already plans hidden tests for the
  specify-for-an-AI tasks; also use a Forge level with hidden tests as the code skill's outside task once code
  level L1 is mastered.
- XP, leaderboard and completion certificates: skip (Sailer and Homner 2020: effects come mostly from fiction
  and social play; a leaderboard helps top ranks and hurts low ranks; he is one learner).

---

## 6. Practice and review

**ScaleDojo.** No spaced review, no flashcards, no scheduled re-quiz. The cheatsheet page saved with 52 bytes
(empty). Review happens only by reuse: later chapters and the capstone tier recombine earlier patterns, and
the HLD capstone gives a coverage checklist (module by module) to run over any design.

**FaizOS.** One FSRS queue, at most 20 cards a day, round-robin across skills from day 1 (`engine.py` lines 204
to 215); number and code cards must carry a second surface (`check_unit.py` lines 236 to 242); the Close line
joins the queue; Retry and Cold items are new surfaces.

**Decision: KEEP ours; ADOPT ScaleDojo's block-then-mix order early.**
- Spacing and retrieval practice are among the strongest findings in learning research (Dunlosky et al. 2013;
  Cepeda et al. 2006). ScaleDojo has neither; nothing to adopt there.
- ScaleDojo blocks a topic while it is new and mixes only once all parts are known (capstones). Interleaving
  helps tell apart types already learned (Rohrer); with nothing learned yet, mixing adds load. Our own audit
  said the same (`audit-pedagogy.md` M6: block within a skill for the first 2 weeks, then interleave), and the
  engine still mixes from day 1. Implement M6 (section 8e).
- ADOPT the coverage-checklist idea as a card type for procedures: "the 4 steps of any GenAI design, in
  order" and "the 5 cross-cutting concerns", added once the design class that teaches them has run.

---

## 7. What must not be copied, and what of ours is friction

### ScaleDojo practices that research or his record says hurt a novice
1. **Passive reading as the lesson, and reading as a pass.** ICAP: Passive is the lowest level (Chi and
   Wylie 2014); the doer effect is about 6 times the effect of extra reading (Koedinger et al. 2015). His A8:
   long reading rejected.
2. **Concept-first openings and many new ideas per chapter** (up to about 9). His B4, B5, A11.
3. **Long sentences and terms used before they are defined** (median 21 words; softmax, OpenAPI). His C1, C33.
4. **Quiz items with absolute-word lures, padded correct options and position bias** (LLD answer at B in 183
   of 198). Standard item-writing flaws that reward test-wiseness (Haladyna, Downing and Rodriguez 2002).
5. **Quiz items attached to the wrong chapter** (about 1 in 27 under the 30% word-overlap check).
6. **Interview signals that test ideas not yet taught** (client-server, Python variables). His E7, B6.
7. **Missions that state the design, and a last hint that gives the answer**, with pass on closeness to one
   reference. Baker et al. 2004; his C35.
8. **Canned simulation lines whose numbers contradict the brief.** His strength is arithmetic; wrong
   arithmetic in the source teaches it.
9. **Gamification and costume** (detective agency, film characters, stickers, XP for reading): seductive
   details and completion rewards, not skill.
10. **Whole-system worked examples only at the end, never faded.** Worked examples help most at first contact
    and should fade (Renkl and Atkinson).

### Things we do that ScaleDojo shows to be unnecessary friction
ScaleDojo moves faster because it skips practice, retrieval and delayed checks; those are not friction. Three
things of ours are:
1. **A separate "How the scored part works" step** (design-01 lines 241 to 262). It costs a whole message to
   explain marking. ScaleDojo states its pass rule in one line. Fold it: put the reveal of the last guess and
   the marking rule into the Key's feedback for Guess the move 2, and ask the score prediction as the first line
   of the first scored step.
2. **A score prediction before every Retry**, on top of the unit and cold predictions (SKILL.md lines 44 to 47;
   `engine.py` lines 341 to 343). The calibration number the dashboard uses is the session and the cold
   prediction. A third prediction, right after a miss, adds a message and measures mostly disappointment. This
   is a measurement change, so under the change rule it goes to the 8-week review, not now.
3. **Reading ScaleDojo chapters is nowhere in the plan, so he either ignores what he paid for or reads it at
   random.** Make it explicit (section 8a): the matching chapter is offered as optional reading after the unit's
   Close, as a second explanation and a spaced re-exposure, never before or instead of the show steps. (Reading
   before could act as pre-training of terms, Mayer's pre-training principle, but ScaleDojo's undefined terms
   are the opposite of pre-training for him; our Goal step does the pre-training.)

---

## 8. Concrete changes, in priority order

Priority is by expected effect on his learning, then by cost. "Teaching change" items apply at once (C49 and
SKILL.md "How this file changes"); "measurement change" items wait for the 8-week review.

### 8a. SKILL.md (`.claude/skills/faiz-teach/SKILL.md`)
1. **After line 51 (Outside tasks), add a ScaleDojo paragraph** (teaching change):
   - ScaleDojo chapters: offered as optional reading after the unit's Close, never instead of a show step.
   - ScaleDojo interview pairs: never shown before he writes his own answer, except when the unit uses the pair
     as its worked example; he names the weak answer's type and marks the four moves; only taught moves count.
   - ScaleDojo lab levels: only after the unit and its cold check pass; paper first from the brief, then the
     canvas, then the missions as an after-check; an ACTION hint is said back with its reason and noted in the
     outside score.
   - ScaleDojo quiz items: never used as scored evidence.
2. **Feedback section, after line 58, add:** "When a step offers lettered options, a wrong pick gets that
   option's prepared `Feedback if` line; a scored pick earns full marks only with its reason."
3. **Words and delivery section, add:** "Each code block has a one-line purpose caption above it, then the How
   this code works block below."
4. Line 45 to 46 (predict before Retry): leave as is; logged for the 8-week review (section 7, item 2).

### 8b. INTEGRATED.md (`docs/research/structures/INTEGRATED.md`)
1. **Section 2, add point 10, "ScaleDojo in the frame":** chapter = source for show steps (quoted under 15
   words or closely adapted, numbers confirmed by run or `facts.md`); quiz item = Check question, `Two options`
   partner and card; weak/strong pair = worked example on first contact, write-first-then-compare after; lab
   level = outside transfer task after mastery, paper first. Cite this file.
2. **Section 2.3 (one frame), add the faded scaffolds**: picture, traced data flow, break-it label item,
   completion; named, and dropped one per rung.
3. **Section 5 (the week), add a note under the table:** the design drill (Fri, Sun) and the whole task (Sat)
   run only when their session files exist in `learn/sessions/`; until then the weak/strong drill, the best
   evidenced ScaleDojo element, does not happen.
4. **Section 6 (trials), add:** "write first, then weak vs strong, outside design (in LLM, production and
   evaluation units)": evidence moderate in classrooms, untested for one learner; measured by the cold score of
   the units that use it.

### 8c. Structure files
1. **`system-design.md`**: section 2 (the rung table, lines 96 to 101): name the four scaffolds and their fade;
   format 7 (line 186): add "only on a chapter already taught; numbers in the strong answer checked"; section 3b:
   give ScaleDojo's GenAI 4-step procedure as subgoal labels from the first worked example of class C1 (label
   each step of each worked example: clarify, name the capability, compose, cross-cutting concerns), not only
   from rung 5.
2. **`llm-behaviour.md`**: step 5 (Wrong idea fixed, line 81): the wrong idea may be a ScaleDojo weak answer,
   paraphrased; step 7 (New case): name the "colleague claims X" shape; add an optional show step
   "Compare with two engineers" after a write-first New case, when a pair on the taught mechanism exists.
3. **`evaluation.md`**: section 4c (contrasting cases): add ScaleDojo's RAG "reading the signals" pattern (which
   low score points at which stage) as a "what this number points at" item type for E12, once retrieval metrics
   are taught (evaluation class 2).
4. **`production.md`**: section 4f (question bank): name the "colleague claims X" shape (production-01 item 8 is
   the model); section 2c: purpose caption above code.
5. **`code.md`**: section 4 and 5: a Forge level with hidden tests as the outside task for code L1; Forge
   chapters are not used as show material for him (5 to 9 new ideas each, runnable snippets without tracing).

### 8d. `learn/check_unit.py` rules (each a few lines; add after line 153 unless stated)
1. **Options need per-option feedback.** If a try or scored body has lettered options (lines matching
   `^\s*[A-D][.)] ` or `A. ... B. ...` on one line), its Key must have a `Wrong options:` or `Feedback if` line.
   (code-01 and design-01 already pass.)
2. **No absolute-word lures.** Flag an option line containing two or more of: always, never, every single,
   guarantee, no matter, regardless, entirely, at all. Item-writing flaw (Haladyna 2002).
3. **Scored options need a reason.** A scored step with lettered options must have a `Score:` line that awards
   part of the marks for a reason (the word "reason" in the Score line).
4. **ScaleDojo quote length (licence).** In `check_numbers` (lines 91 to 97) the quoted strings are already
   found; add: a quoted string of 15 or more words that appears in a listed `private/scaledojo/` source fails
   ("quote under 15 words or paraphrase").
5. **Write first, then compare.** A step whose Key has `Pair:` (a ScaleDojo interview signal) and whose body
   shows a strong answer must come after a try or scored step with the same `Pair:` tag, unless the step is a
   show step whose Key says `Pair use: worked example`.
6. **Optional `outside:` header.** If present, it must name a level id that exists in
   `private/scaledojo/scaledojo_paid.json` labs (for example `genai 4`), so the engine can serve it.

### 8e. `learn/engine.py`
1. **Make the drills real** (content, not code): create `learn/sessions/design-drill.md` (the name `plan()` at
   line 139 looks for) with pairs, each tagged with the unit after which it may be used. Do the same for
   `evaluation-rapid-round.md` when evaluation starts. Without these files the INTEGRATED week's drills never
   appear.
2. **Serve `outside:`**: in `meta()` (line 73) read an `outside` header; in `cmd_today` (after line 268) print
   "Outside task ready: ScaleDojo <level>: paper first, missions last; record with outside" for any unit whose
   session and cold check both passed and that has no outside record yet.
3. **Link outside records to units**: `cmd_outside` (line 418) takes an optional `--unit`, stored on the
   record, so (2) knows it is done and the dashboard can compare outside scores with the unit's.
4. **Audit M6, block then mix**: in `due_cards` (lines 204 to 215), for the first 2 weeks of a skill serve that
   skill's cards in blocks (one skill's due cards together) instead of round-robin; from week 3 interleave. This
   matches ScaleDojo's block-then-capstone order and Rohrer's finding.
5. Measurement items for the 8-week review only: drop the Retry prediction requirement (`cmd_done` lines 341 to
   343 for `:retry`).

### 8f. The 7 units (all pass the checker today; these are teaching changes unless stated)
1. **design-01** (`learn/units/design/01-long-chats.md`):
   - lines 241 to 262, "How the scored part works": fold into the Key of Guess the move 2 (lines 218 to 240)
     and the first scored step's opening (section 7, item 1). Saves one message.
   - Cold (lines 499 to 550): add one write-first pair item on the tokenization pair's prompt (a user pastes a
     very long document; what decides whether it fits). Every idea is taught by then (llm-02 tokens; design-01
     the window shared by system prompt, history and reply room). Paraphrase the prompt; take the
     characters-per-token figure from `facts.md` lines 45 to 49, not from the strong answer.
   - header: add `outside: genai 1` (QuickChat; its brief is already used as Guess the move 1) and note that the
     lab's outcome lines are not used (they contradict the brief).
   - Guess the move 1 and 2 already follow the merged MC rule (four real moves, `Feedback if` lines): keep.
2. **llm-02** (`learn/units/llm/02-tokens.md`):
   - keep New case 1 (line 162) and New case 3 (line 196): they are the "colleague claims X" shape.
   - Run and compare (lines 82 to 105): end with a closing summary table (text, words, tokens, why) built from
     the unit's runs, and use its rows for cards.
   - header: `outside: genai 1` is not right here (it is a design brief); leave `outside:` empty until the
     content map names a token-counting level he can do on paper.
3. **llm-01** (`learn/units/llm/01-it-predicts-it-does-not-look-up.md`):
   - Cold (lines 375 to 391): add a write-first item from the prompt-engineering pair (a support bot contradicts
     the stated refund policy; what do you check first). The taught move is "is the source text in the prompt
     at all" (step "One piece at a time", lines 103 to 125); the strong answer's few-shot move is untaught and is
     cut from the compare.
4. **production-01** (`learn/units/production/01-what-one-call-costs.md`):
   - keep Quick set 2 item 8 (the "colleague claims X" shape).
   - add the one-line purpose caption if any code block is added; none today.
   - the economics pair (cut costs by half: routing, caching, batching) belongs to the later levers unit, not
     here: its moves are untaught.
5. **eval-01** (`learn/units/evaluation/01-does-the-recipe-fit-the-diet.md`):
   - no ScaleDojo pair fits the labelling node yet. The "classical evaluation transfers to a chatbot" pair
     (bridge-to-generative-ai chapter) goes into the evaluation drill bank, tagged "after eval-01": its taught
     move is "judge against a written rule, not an exact match".
6. **code-01 and code-02** (`learn/units/code/`):
   - code-01 Try with me 1 (lines 83 to 118) is the model for the merged MC rule: lures mapped to E4 and other
     errors in a `Wrong options:` line. Keep.
   - add a one-line purpose caption above each code block (for example, above Show 1's block at line 46:
     "This program: one bank row as a dict, printed two ways"). Teaching change, small.
   - Forge pairs on these chapters (set membership speed; a broad `except`) test ideas the units do not teach;
     do not use.
7. **llm-01, llm-02, design-01, production-01**: any future `outside:` line is filled from
   `scaledojo-reconciliation.md` (the content map), not chosen here.

---

## 9. Template: one ScaleDojo chapter, its quiz, its pair and its lab level, made into one FaizOS unit

Use the structure of the unit's skill (LLM behaviour shown; the mapping is the same for the others). Before
writing: (1) read the chapter, its 3 quiz items, its pair and its lab level; (2) list the chapter's ideas and
cut to at most 3 per show step, splitting or moving the rest to a later unit; (3) check each quiz item matches
the chapter; (4) mark which strong-answer moves are taught in this unit; (5) re-run or look up every number.

| ScaleDojo piece | Becomes, in the unit | Rules |
|---|---|---|
| The chapter's problem opening, or the lab brief's problem line | **Goal and odd result** (show): the problem first, what he can decide by the end, one contrasting result | numbers from a saved run of the chapter's own program or of `demo.py`; under about 150 words before the optional pre-question |
| The chapter's mechanism paragraph and toy example | **How it works** (show): the mechanism in 3 to 5 lines, adapted from the chapter (named), on the same run's numbers | at most 3 new ideas (`New:`); picture from the tutorial analogy, plus where it breaks; quotes under 15 words |
| Chapter code | code block from a saved program, a one-line purpose caption above, **How this code works** below | the output from the run file, never the chapter's prose |
| The lab level's problem plus the pair's scenario | **Predict** (try): a direction, a rough number, a reason | all data he needs is in the message (C39) |
| The run | **Run and compare** (show) | answer shown at once |
| Further chapter sections (more than 3 ideas) | an extra show step | one `New:` list each |
| The chapter's summary table | the last block of the last show step | rows from runs or facts; rows become cards |
| The pair's weak answer | **Wrong idea fixed** (try): the wrong idea, "this is wrong", the evidence, the right idea, one priced decision | made-up scale on a "Suppose" line |
| The 3 quiz items | **Checks** (try): each as an open question; its most competitive lure as `Two options`; per-option feedback | drop absurd lures and mismatched items |
| The pair's prompt (taught moves only) | one **New case** (scored): he writes first | Score on the taught moves |
| The pair's strong and weak answers | **Compare with two engineers** (show), after that New case | he names the weak type and marks the four moves |
| "A colleague claims X" (from the pair or the quiz's best lure) | one **New case** (scored): right or wrong, and why | verdict half, reason half |
| The tutorial `break_it_challenge` | a try label item: which failure appears | labels defined in the question (B11b) |
| The tutorial `data_flow_example` | a traced request in a show step (design, LLM) | example values from a run or the brief |
| The lab hints | concept hint: stuck move 1 wording; insight: `Two options`; ACTION: `Worked answer` | never sent as hints outside the stuck order |
| Lab missions | the Key's "expert move" (paraphrased), after-check only | never shown before his answer |
| Lab outcome lines | What-if items only if their numbers agree with the brief | check first |
| The lab level | header `outside:`; served after the unit and its cold check pass | paper first, canvas, missions last |
| Nothing in ScaleDojo | **Help** blocks (a second worked example per try and scored step), **Retry** (about 10 marks, new surfaces), **Cold** (about 10 marks, 7 days), **Cards** (4 to 6, second surface for numbers) | only content from steps always sent |

---

## 10. Worked example: the temperature chapter made into one unit

Built from `learn/genai/prompting-and-model-behavior/temperature-and-sampling-controls.md` (Phase 2, module 3),
its 3 quiz items and its pair (`scaledojo_paid.json`, same key), and GenAI lab level 4, "The Temperature Dial"
(client CreativeForge; only its list entry is saved: concepts temperature, top-p, frequency and presence
penalty, determinism versus creativity; problem: an AI content generator whose output is bland and repetitive,
and which goes wrong in another way when the setting is turned up). The chapter's opening describes the same
two symptoms (repetitive, or inventing brand names), and the pair's prompt is the same case. So chapter, quiz,
pair and lab all teach one decision, which makes this a clean first build.

**What was cut.** The chapter has 6 ideas (the chance list, temperature, top-p, frequency penalty, presence
penalty, temperature 0 is not a guarantee) plus the softmax formula. The formula is cut (he needs the
direction, not the algebra; it can be a later code unit). The 6 ideas go across two show steps and the Wrong
idea fixed body, at most 3 per `New:` line.

**What was dropped from the quiz.** Item 1 (lowering temperature) is kept: its competitive lure is "it
flattens the distribution toward uniform", the exact reversed direction, so that becomes `Two options`. Its
other lures ("increases the vocabulary", "no effect") are dropped. Item 2 (top-p versus temperature) is kept;
its padded lure ("identical mechanisms with different marketing names") is turned into a "colleague claims"
item, where it is a fair claim to refute. Item 3 (penalties) is kept; its absolute-word lure is dropped.

**Numbers.** Every number below is a figure stated in the chapter (98% for "sunny" at T=0.2, 1.3% for "purple"
at T=2.0, the setting ranges in its summary table, p of 90%), or arithmetic on those figures. The chapter's
figures were checked by running its own program in a scratch folder: they reproduce. **Before this unit is
built**, save that run as `learn/runs/llmT-softmax-toy.json` (with its command) and the products (13, 65, 130)
as `calc.py` runs, so `check_unit.py` passes; and optionally add a `demo.py` run of the tiny model at two
temperatures as an extra Run and compare. No model output is written here because no such run exists yet.

**Prerequisites stated in step 1:** llm-01 (every possible next piece gets a chance) and llm-02 (a piece is a
token).

```markdown
skill: llm
id: llm-temp
level: 1
title: One dial, two failures
scored: New case 1, New case 2, New case 3
sources: ../private/scaledojo/learn/genai/prompting-and-model-behavior/temperature-and-sampling-controls.md
runs: runs/llmT-softmax-toy.json, runs/llmT-calc-picks.json
outside: genai 4
wrong idea: temperature is a creativity dial, so one in-between setting fixes both dull and made-up output

## Step: Goal and odd result

**Goal.** By the end you can set an AI writer's sampling settings for a job, and fix two opposite failures
without trading one for the other.

**The problem.** A company's headline generator writes the same bland headlines again and again. The team
turns one setting up to get variety, and now it invents brand names that do not exist.

**What you know.** From unit 1: at every step the model gives every possible next token (unit 2: a piece of
text) a chance, then one is picked. **Temperature** (a setting that reshapes those chances before the pick)
is the setting the team turned.

**The odd result.** ScaleDojo's toy: the sentence "The weather today is ___" with five candidate next words,
sunny, nice, cloudy, rainy, purple. The model's scores never change. At temperature 0.2, "sunny" gets 98 of
every 100 picks.

**Before you read on** (not marked): if the generator ran at that low setting and you asked for 100 headlines
from the same prompt, what would most of them look like? One line.

**Your answer.**

### Key
Kind: show
New: temperature reshapes the chances before the pick; the model's scores stay the same
Expected: nearly all the same, since the top pick wins about 98 of 100 times. That is the team's first
failure. Not scored, no hints. Send the next step whatever he says.

## Step: How it works

**Answer:** almost all the same: the top candidate wins about 98 times in 100 at 0.2.

**How it works** (adapted from ScaleDojo, *Temperature and Sampling Controls*). The model scores each
candidate. Before the scores are turned into chances, each score is divided by the temperature.
- Temperature **below 1** pulls the chances apart: the favourite gets even more.
- Temperature **above 1** pushes them together: long shots get a real chance.
- It **never adds or removes** a candidate. It only changes the shares.

| Setting | What the toy shows (ScaleDojo's figures) |
|---|---|
| 0.2 | "sunny" takes 98% of the chance |
| 1.0 | the chance is spread across the top few |
| 2.0 | to be revealed in the next step |

**A picture.** A raffle where the favourite holds most of the tickets. Low temperature hands the favourite
even more tickets; high temperature hands tickets back to the long shots. Where it breaks: nobody new can
enter the raffle; the names on the tickets were fixed by the model's scores.

**Your turn** (one line): at temperature 2.0, does "purple", a nonsense weather word, get more or less chance
than at 0.2, and why?

**Your answer.**

### Key
Kind: show
New: below 1 sharpens toward the favourite; above 1 flattens toward the long shots; it never adds or removes candidates
Expected: more, because above 1 pushes the chances together and long shots get a share. Not marked.

## Step: Predict

Same toy. At temperature 2.0, ScaleDojo's run gives "purple" a chance of 1.3% (1.3 in every 100 picks).

1. In 1,000 picks at 2.0, about how many are "purple"?
2. The headline generator at a high setting: what does a "purple" pick look like in a headline? One line.
3. So which of the team's two failures does high temperature cause, and which does low temperature cause?

**Your answer.**

### Key
Kind: try
1. About 13 (1.3% of 1,000). 2. A word that should almost never appear, such as an invented brand name.
3. High: made-up words (long shots get picked). Low: the same output again and again (the favourite always wins).
Not scored; feedback at once.
Two options: for 3, (a) high temperature causes the repetition, because the model gets "excited"; (b) high
temperature causes the invented words, because long shots get a real share of the picks.
Worked answer: 1.3 in 100 is 13 in 1,000. Each of those picks is a word that barely fits, the toy's "purple";
in a headline, that is a name nobody wrote before. Low temperature does the opposite: the favourite wins about
98 in 100, so headlines repeat. One dial, two failures, at opposite ends. He says it back in one line.

## Step: Run and compare

The toy's three settings, from ScaleDojo's program (saved run):

| Setting | "sunny" | "purple" |
|---|---|---|
| 0.2 | 98% | close to 0 |
| 2.0 | far below 98% | 1.3% |

**The trade-off.** Turning temperature down fixes the made-up words and brings back the repetition. Turning
it up does the reverse. The team was moving one dial between two failures.

**Compare** (one line): which part of the last message explains why turning one dial cannot fix both?

**Your answer.**

### Key
Kind: show
New: one dial moves both failures in opposite directions
Expected: temperature only reshapes the same chances; sharpening helps one failure and causes the other.

## Step: Two more levers

ScaleDojo names two settings that each target **one** failure.

**Top-p** (keep only the top candidates whose chances add up to p, then pick from those). At p of 90%, the
long shots that share the last 10% are never picked, however flat temperature makes the chances. It cuts the
tail.

**Penalties** (subtract a little from a token's score each time it has already appeared in the output). The
frequency penalty grows with the number of times; the presence penalty is the same once it has appeared at
all. They fight repetition directly; temperature and top-p do not.

ScaleDojo's rule of thumb (its summary table, a starting point, not a law):

| Job | Temperature |
|---|---|
| one right answer: pulling a value out, sorting into labels, code | about 0 to 0.3 |
| general chat | about 0.5 to 0.8 |
| creative writing, brainstorming | about 0.9 to 1.3 |
| top-p, a common default | about 0.9 to 0.95 |

**Your turn** (one line): which lever targets the invented brand names, and which targets the repetition?

**Your answer.**

### Key
Kind: show
New: top-p cuts the unlikely tail; frequency and presence penalties push down tokens already used; a starting range per kind of job
Expected: top-p for the invented names; a penalty for the repetition.

## Step: Wrong idea fixed

**The wrong idea:** "Temperature is the creativity dial, so find a value in between."

**This is wrong.** Any value moves both failures at once: lower brings repetition back, higher brings the
long shots back (your toy: 98% at 0.2, 1.3% for "purple" at 2.0).

**The right idea:** split the two problems. A penalty for the repetition; top-p to cut the tail where the
invented names live; temperature kept moderate. And one more fact: even temperature 0 does not promise the
same output every time. ScaleDojo says the provider's way of batching calls can tip near-tied candidates.

**A decision, priced.**
Suppose the generator writes 10,000 headlines a week at 2.0, and one invented name has the chance "purple" had.
1. About how many headlines a week carry it?
2. The team proposes temperature 0.2 "to be safe". What comes back, in one line?

**Your answer.**

### Key
Kind: try
1. About 130 (1.3% of 10,000). 2. The repetition: the favourite wins about 98 in 100.
Not scored; feedback at once.
Two options: for 2, (a) nothing comes back, low is always safer; (b) the repetition comes back, because the
favourite now wins almost every pick.
Worked answer: 1.3 in 100 of 10,000 is 130 a week. At 0.2 the favourite takes about 98 of 100, so the bland,
repeated headlines return. Neither end of the dial is safe; split the problems. He says it back in one line.

## Step: Checks

Three quick checks. One line each.
1. An app pulls the amount due out of invoices. Low or high temperature, and why?
2. A story bot repeats the same phrase in every paragraph. Why does lowering temperature not fix it?
3. The same prompt at temperature 0, run twice, gives one different word. Is the provider broken?

**Your answer.**

### Key
Kind: try
1. Low, about 0 to 0.3: one right answer, so sharpen toward the favourite.
2. Lowering makes the favourite win even more often, and the repeated phrase is the favourite; a penalty
targets repeats directly.
3. No: temperature 0 lowers the variation a lot but does not remove it; near-tied candidates can flip.
Not scored; feedback at once.
Two options: for 2, (a) lower temperature removes repetition because it removes the extra words; (b) lower
temperature makes the most likely phrase win even more often, so the repeat stays; a penalty works on repeats.
Worked answer: 1: one right number, so sharpen: low. 2: the repeated phrase is the favourite; sharpening
favours it more; a penalty subtracts from it each time it appears. 3: ScaleDojo's note: temperature 0 is not
a guarantee; the provider's batching can tip near-ties. He says each back in one line.

## Step: New case 1

Three new cases, each on its own, each marked: an answer and a one-line reason.

**Case 1.** A teammate says: "Top-p and temperature are the same knob with different names."

1. Right or wrong? 2. Your reason: what does each one change? One line each.

**Your answer.**

### Key
Kind: scored
Right: 1. Wrong. 2. Temperature reshapes the chances of every candidate; top-p keeps only the top candidates
whose chances add up to p and drops the rest.
Score: 0.5 for "wrong" + 0.5 for a reason naming what each changes. A part right only after a hint gets half.
0 for "right", or a reason that only says "they are different".
Two options: (a) the same: both make output more or less random; (b) different: temperature reshapes all the
chances, top-p cuts the tail off the list.
Worked answer: temperature divides every score before the chances are made, so all shares move; top-p leaves
the shares alone and removes the long shots past p. One reshapes, the other cuts. He says it back in one line.

## Step: New case 2

**Case 2.** Your answer first, then you will see two engineers' answers.

A marketing tool writes product taglines. At its current setting, the taglines are repetitive. When the team
raised the temperature, it began naming products the company does not sell. What would you change, and why?
Two to four sentences.

**Your answer.**

### Key
Kind: scored
Pair: genai/prompting-and-model-behavior/temperature-and-sampling-controls (paraphrased, new surface)
Right (the four moves, taught moves only): mechanism (one dial trades repetition for long-shot picks);
alternative 1 (a frequency or presence penalty for the repetition); alternative 2 (top-p to cut the tail where
invented names live, temperature moderate); check (sample a batch at the new settings and count repeats and
invented names).
Score: 0.25 per move present and right. A move right only after a hint counts half. 0 for "pick a value in
between" with no mechanism.
Two options: (a) find the right temperature between the two; (b) split the problems: a penalty for the
repetition, top-p for the invented names.
Worked answer: one dial moves both failures, so no single value works. Add a penalty to push down words
already used; add top-p so the long shots past the top 90% are never picked; keep temperature moderate. Then
check: generate a batch and count repeats and invented names. He says it back in one line.

## Step: Compare with two engineers

Two engineers answered the same kind of question (ScaleDojo, paraphrased).

**Engineer A:** pick a temperature between too low and too high.

**Engineer B:** temperature alone is a blunt tool here, because it trades repetition for invented names along
one dial. Split the problems: a frequency or presence penalty for the repetition, a moderate temperature, and
top-p so the model cannot reach the tail where the made-up names are.

1. Engineer A's answer is which type: a hand-wave, accepting a flawed plan, a wrong mechanism, or a naive fix?
2. Which of the four moves did your answer have: mechanism, alternative, its cost or condition, a check?
   Rewrite the one you missed in one line. (Note: Engineer B has no check; the check is our addition.)

**Your answer.**

### Key
Kind: show
New: the four moves of a strong engineering answer
Pair use: compare after his written answer
Expected: 1. A naive fix (one value, no diagnosis). 2. His own count; the rewrite is marked only as feedback.

## Step: New case 3

**Case 3.** A support bot sorts tickets into four labels (billing, delivery, refund, other) at temperature 1.0.
The same ticket sometimes gets a different label.

1. What setting would you start from, and why? 2. After the change, can you promise the same label every time?

**Your answer.**

### Key
Kind: scored
Right: 1. Low, about 0 to 0.3: one right answer per ticket, so sharpen toward the favourite. 2. No: low
temperature cuts the variation a lot but does not remove it; near-ties can still flip.
Score: 0.5 per part. A part right only after a hint gets half. 0 for a high setting, or "yes, 0 guarantees it".
Two options: for 1, (a) high, so the bot considers more labels; (b) low, because there is one right label and
the favourite should win.
Worked answer: four fixed labels and one right one: a one-right-answer job, so start low. Low pushes the
favourite's share up, so the label repeats far more often; but ScaleDojo notes temperature 0 is not a promise,
because near-tied candidates can flip. He says it back in one line.

## Step: Close

Finish this line: "Next time an AI writer is dull or makes things up, I will ..."

**Your answer.**

### Key
Kind: close
Something like: "... treat them as two problems: a penalty for repeats, top-p for made-up words, a moderate
temperature, then count both on a sample."

## Help: Predict
A worked prediction on the other end of the dial. At 0.2, "sunny" wins 98 in 100. In 1,000 picks: 980 are
"sunny". The rest share 20. So a low setting gives the same word almost every time: the repetition failure.
Now answer the three Predict questions for 2.0 the same way: 1.3 in 100, then 1,000 picks.
**Your answer.**
### Key
Kind: show
New: -
Answers as in the Predict Key.

## Help: Wrong idea fixed
A worked version on another week. Suppose 5,000 headlines at 2.0, with "purple"'s 1.3%: 1.3 x 50 = 65.
At 0.2 the favourite wins about 98 in 100, so repetition returns. Now do 10,000 the same way.
**Your answer.**
### Key
Kind: show
New: -
His answers: about 130; the repetition comes back.

## Help: Checks
A worked check on a new job. A code helper writes one function from a clear spec: one right answer, so low
temperature, about 0 to 0.3. If its output repeats a comment line, that is a repeat problem: a penalty, not a
lower temperature, because lower makes the repeated favourite win even more. Now answer your check the same way.
**Your answer.**
### Key
Kind: show
New: -
He answers the check he was stuck on, as in the Checks Key.

## Help: New case 1
A worked case on a neighbouring claim. A teammate says: "Frequency and presence penalty are the same."
Wrong: frequency grows with each repeat; presence is one fixed push once a token has appeared. Same shape
for your case: say what each setting changes. **Your answer.**
### Key
Kind: show
New: -
Mark against the New case 1 Score line (half marks after this help).

## Help: New case 2
A worked answer on another surface: a slogan brainstormer repeats "unleash your potential" and, turned up,
invents celebrity endorsements. Mechanism: one dial trades the two. Alternatives: a penalty for the repeated
phrase; top-p to cut the invented names; moderate temperature. Check: generate a batch, count both.
Now write yours for the tagline tool. **Your answer.**
### Key
Kind: show
New: -
Mark against the New case 2 Score line (half marks per move after this help).

## Help: New case 3
A worked case: an app pulls the due date out of contracts. One right date, so start low, about 0 to 0.3;
still, temperature 0 is not a promise. Now answer the ticket case the same way. **Your answer.**
### Key
Kind: show
New: -
Mark against the New case 3 Score line (half marks after this help).

## Retry
New cases. One or two lines each.
1. A brainstorm tool at 0.2 gives the same 3 ideas every time. What happens at 1.1, and what new risk appears?
2. A teammate says: "To stop invented names, set temperature to 0." What comes back, and what targets the
   invented names instead?
3. A recipe bot repeats "season to taste" in every step. Which lever targets that, and why not lower temperature?
4. Same prompt, temperature 0, two runs, one word differs. Broken? Why or why not?
5. An app pulls bank account titles out of forms. Which range from the table, and why?
### Key
Kind: scored
Right: 1. More varied (1 mark); long shots get picked, so occasional made-up or off-topic words (1 mark).
2. The repetition (1 mark); top-p cuts the tail (1 mark). 3. A frequency or presence penalty (1 mark); lower
makes the repeated favourite win more (1 mark). 4. Not broken (1 mark); temperature 0 is not a guarantee,
near-ties can flip (1 mark). 5. About 0 to 0.3 (1 mark); one right answer (1 mark).
Score: 10 marks. A mark earned only after a hint counts half. Record Retry = marks / 10.

## Cold
New cases. One or two lines each.
1. A teammate says: "Raising temperature lets the model use words that are not in its list." Right or wrong, why?
2. In the toy, "purple" had a 1.3% chance at 2.0. In 5,000 picks, about how many? Does 0.2 make it more or less likely?
3. A tagline tool at 1.3 invents product features. Name two separate levers and what each one does.
4. A teammate says: "Frequency penalty and presence penalty do the same thing." What do you tell them?
5. A bot sorts emails into spam and not spam. Which starting range, and can you promise the same label every time?
### Key
Kind: scored
Right: 1. Wrong (1 mark); it only reshapes the chances among the same candidates (1 mark). 2. About 65 (1 mark);
less likely (1 mark). 3. Top-p cuts the unlikely tail (1 mark); temperature lowered to moderate, or a penalty if
the issue is repeats (1 mark). 4. Frequency grows with each repeat (1 mark); presence is one fixed push once used
(1 mark). 5. About 0 to 0.3 (1 mark); no promise, near-ties can flip (1 mark).
Score: 10 marks. A mark earned only after a hint counts half. Record Cold = marks / 10.

## Cards
- Q: What does a temperature below 1 do to the chances? | A: Sharpens them: the favourite gets even more. || Q: And above 1? | A: Flattens them: long shots get a real share.
- Q: Temperature or top-p: which cuts the long shots off the list? | A: Top-p: only the top candidates adding up to p stay.
- Q: Output repeats the same phrase. Which lever targets it? | A: A frequency or presence penalty, not temperature.
- Q: Does temperature 0 promise the same output every time? | A: No: it cuts variation a lot; near-ties can still flip.
- Q: At 2.0 the toy's "purple" had a 1.3% chance. In 1,000 picks, about how many? | A: About 13. || Q: In 10,000 picks? | A: About 130.
- Q: Starting temperature for a job with one right answer? | A: About 0 to 0.3 (ScaleDojo's rule of thumb).
```

**After mastery** (unit and cold passed): the engine serves `outside: genai 4`. He reads the CreativeForge brief,
writes his settings on paper (temperature, top_p, frequency_penalty) with a one-line reason each, builds on the
canvas, and only then reads the missions. Any setting the missions do not expect but which meets the brief and
has a right reason passes (`system-design.md` format 8).

**What this example checks against the template.** Show first; no show step adds more than 3 ideas; every
scored answer rests on a show or try body; the pair is used after its ideas are taught, with only taught moves
scored and the missing check added as ours; the quiz's competitive lures became `Two options` and a colleague
claim; absurd lures dropped; every number is ScaleDojo's stated figure or a product of one; the lab is an
after-mastery outside task.

---

## 11. Where this conflicts with the research, and limits

**Conflicts and tensions.**
1. **Multiple choice vs short answer.** `scaledojo-method-analysis.md` section 8 said "short answer first, then
   MC". The meta-analysis it cites (Adesope et al. 2017) found MC practice at least as effective (g = 0.70 vs
   0.48). This file therefore allows MC in practice and requires an open reason only for **scored** items, a
   measurement argument (guessing, option cues), not a learning one.
2. **Reading the ScaleDojo chapter before or after.** Mayer's pre-training principle favours meeting key terms
   before the lesson; this file puts the chapter after. The reason is his record (jargon and long text failed
   him, C1, C33, A8) and the chapters' undefined terms; our Goal step does the pre-training. Untested for him.
3. **Write first on a pair.** Generation before seeing the expert answer is endorsed only after instruction
   (Loibl, Roll and Rummel 2017; INTEGRATED 2.3). Used on an untaught pair, it is a cold why-question, which
   scored 0 of 4 for him (B10). The rule "taught moves only" resolves this; the checker rule 5 enforces order,
   not content, so the tutor still has to check which moves are taught.
4. **Write first outside design** (LLM, production, evaluation) is classroom evidence (contrasting cases),
   untested on one solo learner: logged as a trial (8b, item 4).
5. **Dropping the Retry prediction** reduces calibration data; calibration training evidence is modest, and the
   cold prediction keeps the main signal. Deferred to the 8-week review.

**Limits.**
- 401 of 414 lab levels are locked in the saved copy; lab conclusions rest on GenAI level 1 and the 8 tutorials
  (plus one level 1 in each other lab). Murphy's Lab and the AI review were not inspectable.
- The quiz-to-chapter mismatch count uses a word-overlap check (40 items under 30%; 20 match the previous
  chapter better); it may be a scrape fault rather than ScaleDojo's.
- "Strong answers use untaught ideas" rests on a crude word check (152 of 358 pairs have over half their long
  words absent from the chapter) plus two hand-checked cases; it overstates, since paraphrase also counts.
- Sentence lengths are a rough regex count; the FaizOS figure includes some Key text.
