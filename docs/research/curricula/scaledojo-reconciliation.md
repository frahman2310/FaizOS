# ScaleDojo reconciled with the FaizOS curriculum, item by item

Written 2026-10-02 for C50 ("You need to reconcile the exact scaledojo to your own curriculum"). Every ScaleDojo
chapter (356), every lab level (414), the quiz bank (1,085 items) and the weak/strong bank (358 pairs) is mapped to a
FaizOS skill, class or node, unit and week, with how it is used, or marked not used with a reason.

- **The full chapter-level table** is private, because it lists ScaleDojo's titles next to our summaries:
  `private/scaledojo/RECONCILIATION-TABLE.md` (sections A chapters, B lab levels, C the two banks).
- **This file** is the report: method, the counts (section 1), gaps both ways (2), order conflicts (3), the 8-week unit
  plan (4) and facts to fix (5). It quotes no ScaleDojo text; titles and numbers from briefs only.
- **Weeks** count sittings, as `learn/engine.py` does (7 sittings make a week). On 2026-10-02 he is in week 1, sitting 2,
  with code-01 next. Weeks after 8 are estimates: a class moves on only at the mastery bar.
- **No other file was edited.** The fixes in section 5 are proposals with file and line.

## Method

1. **Order.** ScaleDojo's own chapter order was rebuilt from each chapter's previous/next links (the saved index is
   alphabetical). It gave one chain per course; the GenAI chain has two breaks where chapters are missing from the saved
   copy (section 2c).
2. **What each chapter teaches.** For every chapter, its stated objectives, its section headings and its Lab Bridge (the
   levels it points to) were extracted by script; the chapters used by the 8-week plan were read in full. Each got a
   one-line summary in our own words.
3. **Where it goes.** Each chapter was matched against the five structure files (`docs/research/structures/`): code
   patterns T1 to T6, LLM concepts 1 to 10, production classes C1 to C7, evaluation classes 1 to 4 and nodes, design
   classes C1 to C5 and rungs 1 to 6, and against the seven built units. The week comes from the INTEGRATED start order
   and the sitting plan in `engine.py` (code and LLM 2 units a week, production 1 from week 3, evaluation 1 from week 4,
   design 2 from week 6).
4. **How it is used** follows the unit format v3 steps (show, try, scored, Help, Retry, Cold, cards) and the outside-task
   rule (a ScaleDojo lab from the brief: paper first, canvas second, missions third, system-design.md format 8).
5. **Checks.** Every number quoted from a lab brief was compared with the level's own missions and simulation lines in
   `scaledojo_levels_unlocked.json`, and every ScaleDojo fact our files rely on was compared with `learn/facts.md`
   (fetched 2026-09-24 from the providers' pages) and with the chapter itself.

Limits: levels 2 to 50 of the GenAI lab and all but level 1 of the other labs are summaries only in the saved copy, so
their full briefs were not checked. Chapters outside the 8-week plan were mapped from objectives, headings and Lab
Bridges, not read in full.

## 1. Summary of the table

### 1a. Chapters, by course and by use

Use codes: TB toolbox source for a show step, WE worked example, TRY try material, HELP Help block, SUP optional reading
after the unit, LATER deferred, NU not used. A chapter's first listed use is counted.

| Course | Chapters | TB | WE | HELP | SUP | LATER | NU | Used within weeks 1 to 8 |
|---|---|---|---|---|---|---|---|---|
| GenAI | 93 | 44 | 6 | 0 | 11 | 4 | 28 | 29 |
| HLD | 60 | 16 | 0 | 3 | 8 | 9 | 24 | 14 |
| API design | 53 | 7 | 0 | 1 | 6 | 3 | 36 | 8 |
| LLD | 66 | 3 | 0 | 0 | 1 | 1 | 61 | 4 |
| Forge | 84 | 7 | 0 | 10 | 5 | 5 | 57 | 16 |
| **All** | **356** | **77** | **6** | **14** | **31** | **22** | **206** | **71** |

So 150 chapters are used (128 inside a planned unit, 22 deferred) and 206 are not used.

### 1b. Chapters by FaizOS skill (primary skill)

| Skill | Chapters | Main ScaleDojo sources |
|---|---|---|
| System design | 54 | GenAI modules: memory, prompting, model choice, guardrails, RAG, tools, agents, the 7 capstone chapters; HLD components used as twists |
| Code | 40 | Forge Python chapters 4 to 30; HLD and API chapters on HTTP, status codes, retries; LLD relational chapters for SQL joins |
| Production | 27 | GenAI economics, streaming, serving, caching, cost controls, observability, A/B tests, failover; HLD caching, SLOs, circuit breakers |
| LLM behaviour | 19 | GenAI tokenization, temperature, memory, prompting, guardrails, agents, embeddings, grounding |
| Evaluation | 9 | GenAI precision and recall, splits, RAG and agent evaluation, offline and online evaluation |
| None (not used) | 207 | 206 not used plus one deferred general HLD case |

### 1c. Why 206 chapters are not used

| Reason | Chapters |
|---|---|
| Interview algorithm and data-structure drill (Forge 32 to 84 except the few used): no expert AI-engineering curriculum includes it, and he reads and steers code rather than writing it (C24) | 49 |
| LLD class and schema design (patterns, SOLID, concurrency, case studies, schema modelling): outside scope for the same reason | 61 |
| API publishing (GraphQL, gRPC, event-driven contracts, CRUD design): he consumes model APIs, he does not publish APIs yet | 36 |
| ML training internals and classical ML (GenAI Phase 1: networks, optimisers, regression, trees): LLM-behaviour section 8 excludes internals; he builds on existing models | 19 |
| General HLD infrastructure (DNS, TCP, sharding, replication, CAP, microservices) and the HLD welcome chapters: an optional HLD track after design L2 | 24 |
| Orientation, history and platform mechanics (GenAI and Forge), and Python features his code never needs him to read (Forge 18, 19, 24, 25, 27) | 17 |

### 1d. Lab levels (414)

| Lab | Levels | Used | Deferred | Not used | How |
|---|---|---|---|---|---|
| GenAI Systems | 58 | 55 | 3 | 0 | try briefs, scored briefs, completion briefs and outside tasks for design C1 to C5; outside tasks for production; new-case surfaces for 3 LLM units |
| SQL | 50 | 30 | 20 | 0 | code pattern T4: the last hint of each level is a full query, used as a worked example to trace, then the next level as a try |
| HLD | 100 | 5 | 3 | 92 | the five AI levels (50 Enterprise RAG Pipeline, 51 Vector Search, 52 AI Gateway, 54 Agent Platform, 92 AI Moderation) |
| Forge | 76 | 0 | 3 | 73 | 23, 25, 26 as code L3 steering tasks (hidden tests judge the AI's code) |
| API design | 50 | 0 | 2 | 48 | 11 and 15 optional with production-10 |
| LLD | 80 | 0 | 1 | 79 | 47 optional for design C5 |

### 1e. The two banks

| Bank | Items | In chapters used | How |
|---|---|---|---|
| Quiz | 1,085 | 465 | Never scored (70% reachable from the options alone). Wrong options seed `Two options:` lines and concept-inventory distractors; right answers seed recall cards after being rewritten as short-answer questions |
| Weak/strong pairs | 358 | 151 | The dropped option in design worked examples; the 10-minute design drill (write first, then compare); rubric anchors R1 to R7 before rung 3; the wrong idea in LLM refutation steps |

## 2. Gaps both ways

### 2a. FaizOS skills, nodes and units with no or thin ScaleDojo coverage

| FaizOS part | ScaleDojo coverage | What covers it instead |
|---|---|---|
| **Evaluation** classes 1 to 3, nodes label, codebook, count, kappa, judge validation (eval-01 built and all its successors) | None for labelling traces to a rule, open and axial coding, agreement (kappa) or count trees. GenAI chapter 34 has the vocabulary (precision, recall) and 66, 75, 81 are metric-first | Hamel Husain and Shreya Shankar's Recipe Bot homeworks (HW2, HW3, HW5), Cartwheel, HF cookbook `llm_judge` and `rag_evaluation` (evaluation.md 3a) |
| **LLM** concepts 1, 6, 7, 9 (next-token prediction, pretraining, post-training and sycophancy, thinking tokens) and the hallucination causes in concept 8 | Only a one-line idea in chapter 10 (self-supervised) and chapter 63 (grounding). The GenAI module "RL for LLMs" would cover 7 and 9 but is not in the saved copy (2c) | Karpathy's deep dive, Huyen, Hugging Face LLM course, Weng on hallucination, Kalai 2025 (llm-behaviour.md 5) |
| **Code** patterns T1 (read an AI reply), T3 (eval script), T5 (retrieval function), T6 (agent loop); units code-01, code-02 | Forge teaches Python language features only; nothing reads a model reply, logs a call or scores an eval | His own lesson code (`projects/`), CS50P, Anthropic tool-use docs; Forge chapters serve as Help-block surfaces only |
| **Production** C3 burn rate and paging, C5 control-chart rules, provider prompt caching (cache write and read multipliers), estimation as a thread | HLD 49 computes an error budget but not burn rate; GenAI 84 has a z-score detector, not the run rules; GenAI 79 is response caching, not provider prefix caching | SRE book and workbook, Deming and SPC sources, Anthropic and OpenAI prompt-caching docs, `facts.md` (production.md 3a) |
| **System design** rubric R6 (evaluation and trust), R7 (ADR), the mini design doc, and numbers in GenAI designs | ScaleDojo's GenAI worked examples state the hinge decision but carry few numbers and no evaluation plan (method analysis section 4) | Katas 2026 criteria, Google design docs, Nygard ADRs, NALSD bill of materials; production units supply the numbers |
| **Built units** llm-01, code-01, code-02, eval-01, production-01 | No ScaleDojo source (production-01 cites only `facts.md`; chapter 52's formula agrees) | Their listed sources stay |
| Pakistan-specific cost (Urdu and Roman Urdu token counts, PKR) | None | llm-02 runs and `facts.md` |

### 2b. ScaleDojo topics relevant to his goal that FaizOS does not yet teach, and where they go

| ScaleDojo topic (chapters, levels) | Where it goes | When |
|---|---|---|
| **Embeddings and cosine similarity** (GenAI 11, 48; tutorial 0.4, level 2) | new unit llm-16, before any RAG work; feeds design C2, production C4 (semantic cache), eval class 2 | week 8 |
| **Prompt injection as one channel for instructions and data**; layered guards; PII (54, 82; tutorials 0.6, levels 8, 36) | new units llm-13 (mechanism) and design-03 (placement) | week 7 |
| **Prompt structure**: system, few-shot, chain of thought (50; tutorial 0.2, level 5) | new unit llm-14; design-04 brief | week 7 |
| **Tool calling** as "the model asks, the app acts"; schema validation; stop condition (56, 67, 68; level 10) | new unit llm-15, then code T6 and design C3 | week 8; 11 to 16 |
| **Model choice, tiered routing, fallback chains** (52, 55; tutorial 0.7, levels 6, 9) | new units production-02 (levers) and design-02 (decision) | weeks 4 and 6 |
| **Streaming**: time to first token vs total time; SSE vs WebSockets; mid-stream failure (53; HLD 33; level 7) | new units llm-06, production-03, design-03 | weeks 3, 5, 7 |
| **Continuous batching and serving capacity** (77; level 31) | production-04 (one capacity item; deep GPU arithmetic stays out) | week 6 |
| **Provider failover and health-check latency budget** (86; HLD 28; level 40) | production-05, with the SLO and error budget | week 7 |
| **Response caching**, exact and semantic, the similarity threshold, invalidation (79; HLD 16 to 18; level 33) | production-06, next to provider prompt caching; production.md C4 must name both (fact F7) | week 8 |
| **A/B tests: sample size first, significance, auto-rollback** (85; level 39) | new production-08 (class C5 "is it a signal?"); no FaizOS class held it | week 10 |
| **Retries, backoff with jitter, circuit breakers, idempotency keys, timeouts across a chain** (Forge 54, 55; GenAI 74; HLD 19, 43, 44; API 13, 17, 36, 42, 47; level 32) | code T2 units (which errors to retry, how long to wait) and new production-10 (class C6 reliability levers) | weeks 3 to 4; 12 |
| **Per-user and per-org budgets; graceful downgrade** (83; level 37) | production-09 (class C6) | week 11 |
| **RAG stages**: ingestion, chunking, vector index, hybrid search with RRF, reranking, context assembly, citations, conversational rewriting (57 to 65; levels 11 to 20) | design C2 units design-11 to design-14 (toolbox and worked examples), code T5 (RRF and top-k) | weeks 9 to 12 |
| **Agents**: planning graphs, long-term memory, multi-agent, sandboxed code, human gates, error classes, orchestration (69 to 76; levels 21 to 30) | design C3 and C4 (design-21 to design-31), eval classes 3 and 4 | weeks 16 to 21 |
| **Five AI levels inside the HLD lab** (50, 51, 52, 54, 92) | design C2, C3, C4 full-design briefs and production-09; system-design.md lists only GenAI levels | weeks 11 to 22 |
| **The SQL lab** (50 levels with worked queries in the last hint) | code pattern T4 (code-13 to code-16), which until now had only `lab.db` | weeks 7 to 8 |
| **Precision, recall, held-out splits** (34, 32) | eval-02 (accuracy trap) and eval-08 (judge validation); name the mapping: FaizOS catch rate is recall on FAIL | weeks 5 and 11 |
| **Data residency** (HLD 52) | design C5, for an FBR assistant that may need to keep data in Pakistan | week 24+ |

### 2c. Gaps in the saved copy itself

- **GenAI Phase 1 math:** the site lists 7 math chapters; 4 are saved. The navigation links name two of the missing
  ones (similarity, softmax and attention scores; entropy and KL divergence).
- **GenAI Phase 2 after the capstone:** "Transformers under the hood", "RL for LLMs" (PPO and RLHF, reasoning models,
  DPO, test-time compute) and "Diffusion and multimodal generation", 11 chapters, are not saved; the graduation
  checklist links on to the first transformers chapter. **RL for LLMs is the only ScaleDojo source for LLM concepts 7
  and 9**, so saving it (he has Architect access) would close the biggest LLM gap.
- **The AI Lab** (72 levels, coding exercises such as softmax with temperature and top-p) is referenced by Phase 1 and by
  chapter 51 but its level list is not in `scaledojo_paid.json`.

## 3. Order reconciliation

ScaleDojo's own order: the GenAI course runs Phase 1 (44 saved chapters of ML foundations) before Phase 2; Phase 2 runs
tokens, embeddings, memory, prompting, safety and model choice, RAG, tools, agents, serving, evaluation at scale,
guardrails and cost, A/B and recovery, then the capstone frame and worked examples. Its lab unlocks levels in order.
The HLD course and its roadmap teach components first (web basics, tiers, databases, caching, queues) and whole systems
only in the capstone. Each design answer starts with requirements.

| # | Where they differ | Winner | Why |
|---|---|---|---|
| O1 | ScaleDojo: read Phase 1 (ML foundations) before any LLM chapter. FaizOS: start with LLM behaviour and code in week 1 | **FaizOS** | Expert curricula start from model behaviour for people building on existing models (`expert-curricula.md`); internals are excluded because they are not needed to predict behaviour (llm-behaviour.md section 8). Four Phase 1 chapters are kept as toolbox items where a unit needs them (10, 11, 12, 34) |
| O2 | ScaleDojo: tokens, then embeddings, then memory. FaizOS: tokens, temperature, no memory, pricing, latency; embeddings at llm-16 | **FaizOS** | The category shift and the mechanisms every other skill needs come first (llm-behaviour.md section 3, Chi); embeddings are needed only from RAG and semantic caching, so they come just before them (4C/ID: supportive information before the task class that needs it). INTEGRATED section 4 caps new ideas at about one at a time |
| O3 | ScaleDojo and its frames (HLD 3 and 54, GenAI 87): clarify requirements first, then design. FaizOS: worked decisions first; his own scoping only from rung 5, boxed at 5 minutes | **FaizOS until rung 5, then ScaleDojo's frame** | Novices gain nothing from long problem definition and experts' conjectures come from experience of the problem type (Atman 2007; Cross; system-design.md 1b); worked examples before problem solving for novices (Sweller; Renkl and Atkinson; INTEGRATED 2.3). The four-step frame of chapter 87 is shown as the shape of the worked pipeline at rung 3 and becomes his own frame at rung 5 |
| O4 | ScaleDojo teaches evaluation after building (RAG metrics after RAG, agent metrics after agents) and metric-first (faithfulness, relevance). FaizOS starts evaluation in week 4, label-first | **FaizOS** | Evals early (Huyen, Husain, Ng; curriculum-map Part 2 notes); reading and labelling traces before generic metrics (curriculum-map "what not to do"; evaluation.md, Hamel's fixed order label, codebook, count, check, judge). ScaleDojo's metric chapters (66, 75, 81) are used only after the matching evaluation class has labelled traces |
| O5 | ScaleDojo HLD and roadmap: the generic component course first, whole systems last. FaizOS design: GenAI task classes C1 to C5 from week 6, components inside each class | **Both, at different scales** | Inside a unit, ScaleDojo's rule holds and FaizOS already has it: the toolbox step teaches each option before any use (system-design.md section 2, step 2). Across the course, FaizOS wins: 4C/ID orders by whole-task classes, with component knowledge as supportive information per class, and a generic HLD course first would put about 50 chapters of infrastructure before his first AI design. HLD components enter where a class needs them (caching in production-06, queues in design-11, circuit breakers in production-10) |
| O6 | ScaleDojo's GenAI lab: levels in order (1 to 10 in Act 1, then RAG). FaizOS: levels chosen per unit, out of order (level 3 before level 2; level 6 inside production) | **FaizOS** | A level is a brief for a decision he has just studied, and each brief is used once as an unseen scored item (system-design.md section 2 step 4 and 6). The Architect's Sandbox allows any order |
| O7 | ScaleDojo: guardrails early (Phase 2 module 4) and again late (module 15). curriculum-map puts safety at M8 | **ScaleDojo's early placement for the basic guard** | system-design.md C1 already includes "basic guardrail", and prompt injection is a mechanism of the model (one channel for instructions and data), so llm-13 and design-03 come in week 7; production-grade moderation stays with C3 (curriculum-map M8) |
| O8 | ScaleDojo: streaming and latency inside the prompting module (week 1 material). FaizOS: production starts in week 3 | **FaizOS for the numbers, ScaleDojo for the mechanism** | INTEGRATED start order puts production at week 3, after tokens and pricing. The mechanism (time to first token) is an LLM unit in week 3 (llm-06); the latency numbers follow in production-03 (week 5) |
| O9 | ScaleDojo: the weak/strong pair is read after the chapter. FaizOS: he writes first, then compares | **FaizOS, only for taught material** | Contrasting cases work best when the learner commits first (method analysis section 3), but commit-first is used only from the third problem of a studied pattern (INTEGRATED 2.3, Loibl, Roll and Rummel 2017). So pairs are worked examples on first contact (design-01's dead end) and drills only after the unit |
| O10 | ScaleDojo: a chapter passes by reading it or 70% on its quiz. FaizOS: the skill's bar on independent scored steps, then cold at 7 days | **FaizOS** | INTEGRATED 2.5 and 3; the quiz is beatable from the options alone (method analysis section 2) |
| O11 | ScaleDojo labs: the mission checklist is the design, and the last hint gives the answer. FaizOS: paper design from the brief first, canvas second, missions only as an after-check | **FaizOS** | Missions state the answer, so valid alternatives fail and the learner copies (system-design.md section 8 exclusions; Baker 2004 on gaming) |
| O12 | curriculum-map M1 practises tutorial 0.3 and levels 1 to 4 in the first module; design-01 uses tutorial 0.3 as an unseen scored brief and level 1 as its guess-the-move brief | **design-01** | A scored brief must be unseen (system-design.md section 2 step 6); M1's practice list is cut to tutorials 0.1, 0.2, 0.4 (fact F16) |

## 4. The 8-week unit plan (system design, and the ScaleDojo-backed parts of production and LLM behaviour)

Order is fixed; weeks are nominal and slide with mastery (two units in a row at the bar, then cold at 7 days; a second
miss moves to a parallel unit, which takes the next slot). Chapter numbers are ScaleDojo's own order in the GenAI
course (G), HLD (H), API design (A) and Forge (F). "Signal" means the chapter's weak/strong pair; "quiz" means its quiz
items, used only as described in 1e. Every design unit and any unit quoting ScaleDojo stays git-ignored like design-01.

### 4a. LLM behaviour (2 units a week)

| Week | Unit | Mechanism | ScaleDojo chapters | ScaleDojo lab | Quiz and weak/strong sources | Other main source |
|---|---|---|---|---|---|---|
| 1 | llm-01 (built) | It predicts the next token; it does not look up | none (G3 optional after) | none | none | Karpathy deep dive |
| 1 | llm-02 (built) | Tokens, not words; cost by tokens | G47 BPE section | none | G47 quiz as distractor source; G47 signal later as a design drill | HF LLM course 2.4, Karpathy |
| 2 | llm-03 | Temperature reshapes the odds; T 0 is not a guarantee | G51 temperature section and T 0 caveat | tutorial 0.1 as a new-case surface; its "same output every time" line as the refutation exhibit (F2) | G51 quiz | Huyen [1, 3] logits; Thinking Machines; archived v2 llm-03 rebuilt to v3 |
| 2 | llm-04 | The model keeps nothing between calls | G49 opening; H12 as Help surface (shared session store) | none (tutorial 0.3 is reserved for design-01) | G49 quiz | archived v2 llm-04 rebuilt; Anthropic context windows |
| 3 | llm-05 | Output tokens cost more than input; history is re-billed every call | G47 last section; G52 baseline formula | none | G47, G52 quiz | facts.md (5x on current Anthropic and OpenAI prices, F5) |
| 3 | llm-06 | Time to first token vs total time; streaming changes when, not how long | G53; H33 | none | G53 quiz; G53 signal as drill after design-03 | measured runs with `demo.py` |
| 4 | llm-07 | A long window is not read evenly (lost in the middle); bigger is not better | G62 lost-in-the-middle section; G47 window sizes only with facts.md dates (F6) | none | G62 quiz | Lost in the Middle paper |
| 4 | llm-08 | Top-p trims the tail; penalties fight repetition; separate repetition from hallucination | G51 top-p and penalties | none | G51 signal (bland headlines vs invented brands) as a new case | none |
| 5 | llm-09 | Pretraining: what the weights can hold; knowledge cutoff | G10 (one line), G29 optional | none | none | Karpathy |
| 5 | llm-10 | Post-training: assistant persona, sycophancy; fine-tuning does not reliably add facts | G28, G41, G9 optional | none | none | Karpathy, HF, Weng; ScaleDojo's RL module if saved (2c) |
| 6 | llm-11 | Hallucination: confidence is not correctness; a citation is not proof | G63; G12 thresholds | none | G63 quiz | OpenAI logprobs cookbook, Kalai 2025 |
| 6 | llm-12 | Thinking tokens: models need tokens to reason; they are billed | G50 chain-of-thought section | none | none | Karpathy; facts.md |
| 7 | llm-13 | Prompt injection: instructions and data share one channel | G54 | none (tutorial 0.6 reserved for design-03) | G54 quiz; G54 signal as drill | Anthropic and OWASP guidance from the research base |
| 7 | llm-14 | Prompt structure: system prompt, few-shot, chain of thought, and their failures | G50 | tutorial 0.2 as a new-case surface | G50 quiz | Anthropic prompt docs |
| 8 | llm-15 | Tool calling: the model asks, the app acts | G56; G67 contract section | none (level 10 reserved for design C3) | G56, G67 quiz | Anthropic tool-use docs |
| 8 | llm-16 | Embeddings: meaning as coordinates; cosine similarity | G48; G11 | tutorial 0.4 as a new-case surface | G48 quiz | HF course |

Level 1 check (concept inventory items for concepts 1 to 5) after llm-08; level 2 check after llm-12.

### 4b. Production (1 unit a week from week 3)

| Week | Unit | Class | ScaleDojo chapters | Lab level (outside task, paper only) | Quiz and weak/strong sources |
|---|---|---|---|---|---|
| 3 | production-01 (built) | C1 one-formula cost | G52 baseline agrees; not needed | tutorial 0.8 budget line ($5 per 1,000 questions): price one question from facts.md | G52 quiz as distractor source |
| 4 | production-02 | C1 second unit: cost per user, and the three levers (routing, caching, batch) | G52 (its opening case is the worked exhibit), G55 routing section | level 6 The Cost Calculator, after the unit: does routing alone reach the target? | G52 signal ("cut cost by more than half") as the lever step's wrong turn |
| 5 | production-03 | C2 latency: time to first token plus time per token | G53; tutorial 0.7 brief numbers (not its simulation) | level 7 The Stream Weaver brief numbers (8 to 15 s blank screen) | G53 quiz |
| 6 | production-04 | C2 capacity: batching and requests a second | G77; H10, H29 | level 31 The Serving Engine (5 requests a second on one A100) | G77 quiz |
| 7 | production-05 | C3 error budget, burn rate, and provider failover | H49 (note F4), H48, G86, H28 | level 40 The Disaster Recovery | H49 and G86 quiz; G86 signal |
| 8 | production-06 | C4 caching economics: provider prompt cache and response caches | G79, G52 lever 2, H16 to H18 | level 33 The Cache Layer (40% semantically identical) | G79 quiz; G79 signal |

### 4c. System design (2 units a week from week 6; study rungs until passed)

| Week | Unit | Rung and decisions | ScaleDojo chapters (toolbox and worked example) | Lab levels: try, scored, outside task | Quiz and weak/strong sources |
|---|---|---|---|---|---|
| 6 | design-01 (built) | C1 rung 1: what to do with a long chat; when to start summarising | G49 (toolbox, toy window), G47 context section | try: level 1 QuickChat; scored: tutorial 0.3 TalkTherapy; outside: level 3 The Memory Vault | G49 signal (worked dead end, built); G49 quiz |
| 6 | design-02 | C1 rung 2: which model answers which request; routing and a fallback chain | G55 (three axes, routing, fallback), G52 lever 1 | try: tutorial 0.7 BudgetBot (cost part); scored: "Suppose" briefs; outside: level 9 The Model Selector | G55 signal (fastest model for every request) as the dropped option; G52 signal as drill |
| 7 | design-03 | C1 rung 2: streaming transport and a basic guardrail | G53 (SSE vs WebSockets, mid-stream failure), G54 (layered guards, injection, PII); H33; G39 optional | try: tutorial 0.6 HealthBot, tutorial 0.7 (streaming part); scored: "Suppose" briefs; outside: level 8 The Safety Net | G53 and G54 signals; quiz as distractors |
| 7 | design-04 | C1 rung 3 completion (pipeline and numbers given; he writes the choices) | G87 frame shown as the shape of the worked pipeline; G50; H55 as the Help block for the numbers step | brief: level 5 The Prompt Architect; outside: level 4 The Temperature Dial | G50 signal; the C1 pairs as compare anchors |
| 8 | design-05 | C1 rung 3 completion, second brief | G87; G47, G49, G52, G53, G54, G55 as the toolbox tables he keeps open | brief: level 1 QuickChat, whole (numbers from facts.md, never its simulation, F1); outside: level 7 The Stream Weaver | all C1 pairs |
| 8 | design-06 | C1 rung 4 faded (pipeline given; he writes numbers and choices) | as design-05 | brief: level 6 The Cost Calculator (a seen case after production-02, so faded, not scored as unseen); outside: the same brief built on the canvas, first try | G52 signal |

Drills (format 7, 15 minutes, Friday and Sunday from week 6): pairs from G49 and G47 after design-01, G52 and G55
after design-02, G53 and G54 after design-03. Rubric anchors for rung 3 (system-design.md 5b) come from the same C1
pairs plus G88's pair. If design-01 or design-02 misses twice, the parallel unit uses tutorial 0.1 or 0.2 with a
"Suppose" brief; design-04 then waits.

After week 8 (estimates): design-07 to design-10 finish C1 (rung 4, rung 5 twice, rung 6 variation on level 6 with one
fact changed), weeks 9 to 10; C2 RAG from week 11 (design-11 chunks: G57, G58, tutorial 0.5, levels 11, 12;
design-12 retrieval: G59 to G61, levels 2, 13 to 15; design-13 assembly and citations: G62, G63, levels 16, 17,
tutorial 0.8; design-14 follow-ups and checks: G65, G66, levels 19, 20); week 9 is the first Saturday "ScaleDojo design
lab from the brief" whole task (INTEGRATED 5).

## 5. Facts to fix

**5a. Our files against ScaleDojo's own material, or wrong about the saved copy**

| # | File and line | Ours | ScaleDojo | Fix |
|---|---|---|---|---|
| F4 | `docs/research/structures/production.md:261` | anchor card "99.9% = 43.2 min a month" | HLD chapter "SLIs, SLOs and Error Budgets" gives about 43.8 minutes a month (an average month); 43.2 is for 30 days | "99.9% = 43.2 min per 30 days (43.8 in an average month)"; line 221 already says 30 days |
| F7 | `docs/research/structures/production.md:145` | C4 caching economics lists only provider prompt caching (break-even hit rate, what breaks the prefix) | GenAI chapters 52 and 79 teach response caching (exact and semantic) and call a hit free; a semantic cache still pays an embedding call and a lookup on every query, and HLD 17's "above 90%" is a target, not a break-even | Add "response caches (exact, semantic): cost per query including the embedding call, similarity threshold"; units say which cache and which question (break-even vs target) |
| F12 | `docs/research/structures/system-design.md:97` | toolbox for C1 from ScaleDojo modules 2 and 3 | C1's model choice and basic guardrail are taught in module 4 (safety, model choice, first agents), whose Lab Bridge is levels 8 and 9, both C1 levels | "C1: modules 2, 3 and 4 (not 'What Is an Agent', which is C3)" |
| F13 | `docs/research/structures/system-design.md:143` | C1 lab levels 1, 4, 5, 6, 8, 9 | level 3 The Memory Vault (sliding window, token budgeting) and level 7 The Stream Weaver (streaming, a C1 decision) are C1 levels; tutorials 0.3, 0.6, 0.7 are C1 briefs | "1, 3, 4, 5, 6, 7, 8, 9 and tutorials 0.3, 0.6, 0.7" |
| F14 | `docs/research/structures/system-design.md:144` | C2 levels 11 to 17, 19, 20 | tutorials 0.5 and 0.8 are RAG briefs; the HLD lab has level 50 Enterprise RAG Pipeline and 51 High-Scale Vector Search | add tutorials 0.5, 0.8 and HLD levels 50, 51 (and HLD 52, 54, 92 to C5, C4, C3) |
| F15 | `docs/research/structures/system-design.md:317` | "levels 2 to 58 are locked except level 1 and the tutorials" | the GenAI lab numbers tutorials 0.1 to 0.8 (internal ids -8 to -1) and levels 1 to 50; 58 is the count | "levels 2 to 50 are locked in the saved copy; level 1 and the 8 tutorials are complete" |
| F16 | `docs/research/curricula/curriculum-map.md:69` | M1 practice "Act 0 levels -8 to -5; Act 1 levels 1-4"; capstone level 6 | -6 is tutorial 0.3 and level 1 is QuickChat, both used by design-01 (scored and guess); level 6's numbers are chapter 52's own worked case | M1 practice: tutorials 0.1, 0.2, 0.4 only; write ids as 0.1 to 0.8; level 6 moves to production-02 and design-06 |
| F17 | `docs/research/curricula/curriculum-map.md:71` | M3 reads "SD mod 8 and 14" | those modules are metric-first (faithfulness, relevance, offline and online evals); the same file at line 56 forbids generic metrics before reading traces | read SD modules 8 and 14 only after eval class 2 has labelled RAG traces (O4) |
| F18 | `docs/research/curricula/curriculum-map.md:81` | optional SD "Transformers under the hood" and "RL for LLMs" | neither is in the saved copy (section 2c) | mark "not saved; fetch first" |
| F19 | `docs/research/curricula/curriculum-map.md:100` | Forge: "Python from variables to decorators, 84 chapters" | Python is Forge chapters 4 to 31 (28); the other 53 are algorithms | "28 Python chapters of Forge's 84" |
| F20 | `docs/research/curricula/curriculum-map.md:101` | "every chapter has a quiz" | 353 of 356; the three "How This Course Works" chapters have none | "353 of 356 chapters" |
| F21 | `docs/research/curricula/scaledojo.md:22` and `:31` | Phase 1 "47 chapters"; Phase 2 "55 chapters" | Phase 1: 47 on the site, 44 saved. Phase 2: the file's own module list adds to 60; 49 saved (modules 18 to 20 missing) | "47 (44 saved)"; "60 (49 saved)" |
| F9 | `docs/research/curricula/scaledojo.md:15` | "chapters of 2 to 4 minutes' reading" | that is ScaleDojo's welcome-chapter claim; its own labels give a median of 6 minutes, and 46 of 356 chapters are 4 minutes or less | "labelled 2 to 13 minutes, median 6" |
| F11 | `learn/units/design/01-long-chats.md:331` | "ScaleDojo's own setting for this level is to start summarising after 30 turns" | tutorial 0.3's mission text says 30, its check accepts any value up to 30, and its simulated session starts compressing after turn 20 | "ScaleDojo's check accepts any start at or before turn 30; its own simulated session starts at turn 20". The Score range (from about turn 20) already agrees |

**5b. ScaleDojo internally inconsistent (keep these out of any Key)**

| # | Where | The inconsistency | What our files do |
|---|---|---|---|
| F1 | GenAI level 1, QuickChat | Budget $5 per 1,000 requests at 10K daily users x 5 messages = 50,000 requests, so $250 a day, but its cost simulation calls $50 the budget (users counted as requests) and reports about $47 a day; the mission caps summarising at turn 20 while the simulation summarises at turn 15; the brief averages 800 tokens a conversation (about 160 a message) while the simulation uses about 400 a turn; the brief names GPT-4, the simulation gpt-4o-mini, and the hint a 128K window that would hold the 15K-token chats | design-01 never uses the simulation lines and states the window as a "Suppose" line (`01-long-chats.md:199`): correct. design-05 must compute cost from the brief and facts.md |
| F2 | GenAI tutorial 0.1 | its simulation says the same output every time at temperature 0.2; GenAI chapter 51 says even temperature 0 is not guaranteed | llm-behaviour.md:52 already flags chapter 51 as an understatement; llm-03 may show the 0.1 line only as the wrong idea it refutes |
| F3 | GenAI tutorial 0.7 | $50 per 1,000 requests at 500 users x 10 queries = $250 a day, but the simulation treats $50 as the daily budget (same slip as F1) | design-02 uses the brief, never the simulation |
| F5 | GenAI 47 and 52 | output tokens "3 to 5 times" input, code uses 3x; facts.md (2026-09-24) shows 5x on every listed Anthropic and OpenAI model, 6x on Gemini 3.5 Flash, 8.3x on Flash-Lite | units take the ratio from facts.md with its date |
| F6 | GenAI 47, level 1 hint | window sizes (128K "budget", 200K Claude) and about 750 words per 1,000 tokens, undated | facts.md: 1M window at standard price on Claude 4.6 and later; the newer Claude tokenizer makes about 30% more tokens. production.md:258 already names the model |
| F8 | GenAI 47 vs 49 | chapter 47 blames the mid-sentence cut-off on silently dropping the oldest history; chapter 49 and level 1's hint place it in the reply budget | design-01's honest note (`01-long-chats.md:55`) already handles it |
| F10 | GenAI 51 | its code (5 candidates) gives the top token 58% at T 1, its interactive demo (7 candidates) shows 53% | quote one list only, and say which |
| F22 | GenAI level 6 vs chapter 52 | the level's brief is chapter 52's opening worked case, so it is never an unseen brief once the chapter is read | system-design.md:185 uses it as a changed-fact variation (format 6), which is fine; never as an unseen scored brief |

## Decisions only he can make

1. **Fetch the missing ScaleDojo chapters** (Transformers under the hood, RL for LLMs, Diffusion, three Phase 1 math
   chapters) and the AI Lab level list, with his login. RL for LLMs would give llm-10 and llm-12 a ScaleDojo source.
2. **Apply the fixes in section 5a** (11 edits in five files). Nothing was edited here.
3. **Use the five AI levels inside the HLD lab** as design C2 to C4 briefs (they are not in system-design.md yet).
4. **The optional HLD track** (about 24 general HLD chapters and 92 HLD levels): after design L2, or never.
