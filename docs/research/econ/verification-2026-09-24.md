# Verification pass on the econ research, 2026-09-24

Done by the main session after the eight research agents finished. Agents used WebSearch and WebFetch
(both hit limits: 200 searches per session, publisher 403s). This pass used Claude in Chrome and open
scholarly APIs (Europe PMC, Semantic Scholar, Crossref) on the claims that decide design choices.
Source texts saved under `private/research-base/econ/`.

## Changes that override the research files

| Claim in the research files | Check | Verdict | Effect on the design |
|---|---|---|---|
| Good Judgment Project training raised forecasting accuracy 6 to 11% a year (econ-reasoning.md, business-judgement.md, reading-evidence.md, curriculum-design.md) | Europe PMC: Mellers et al. 2014, Psychological Science, doi 10.1177/0956797614524255 (abstract confirms training improved calibration and resolution); **reanalysis** Psychological Science 2025, doi 10.1177/09567976241266481: once extraneous variables were controlled, the models "substantially eliminated, reduced, and, in some cases, even reversed the effects" of teaming and training | **Disputed.** Downgrade from strong to contested | Forecasting and calibration stay in the design because the *measurement* (Brier score, predicted vs actual) is sound and fits his record (prediction gap). The claim that a short training module makes him more accurate is not relied on |
| Bastani et al.: unrestricted GPT-4 access harmed later unaided performance (cognitive-development.md, curriculum-design.md) | Europe PMC: PNAS 2025, doi 10.1073/pnas.2422633122. Nearly 1,000 high-school maths students; GPT Base +48% while using it, **-17%** when access was removed; GPT Tutor +127% while using it, harm "largely mitigated" by its safeguards | **Confirmed** | Supports the governing rule: AI with guardrails, learner attempts first, cold unaided tests as the measure |
| Camuffo et al.: a scientific approach to entrepreneurial decisions improves outcomes (business-judgement.md, expert-curricula.md) | Semantic Scholar: Management Science 2020 (116 Italian startups, RCT: better performance, more pivots, no more dropout); SMJ 2024 replication (759 firms, four RCTs: more idea termination, few rather than zero or many pivots) | **Confirmed**, with the replication's narrower claim | Use "state the hypothesis, the test and the kill criterion" in founder and judgement units. Cite the replication's effect (termination, pivots), not revenue |
| Halabi 2005: worked examples more efficient in accounting (business-numbers.md) | Semantic Scholar abstract: more efficient for students with no prior accounting knowledge, **equally efficient** for those with prior knowledge | **Confirmed**, and it supports expertise reversal | Placement check before worked examples; he is a finance student |
| Sedlmeier and Gigerenzer 2001: natural frequencies taught in under two hours (reading-evidence.md) | Semantic Scholar: J. Exp. Psych: General 2001, "Teaching Bayesian reasoning in less than two hours", computerised tutorial training frequency representations | **Confirmed** (title and method; effect sizes not re-read) | Keep "turn percentages into counts out of 1,000" as a Reading-evidence drill |
| Plumlee, Rixom and Rosman: divergent then convergent thinking training for auditors (reading-evidence.md) | Crossref/SSRN abstract (2011 working paper; published Accounting Review 2015): divergent-only training raised number and quality of explanations; divergent + convergent gave the greatest likelihood of generating and choosing the correct explanation | **Confirmed** | Keep "list explanations, then rule them out" as the step order for an odd number in a filing |
| Brandts et al. refutation texts on economics misconceptions (econ-reasoning.md) | Crossref: published as "Dispelling misconceptions about economics", Journal of Economic Psychology 2022, doi 10.1016/j.joep.2021.102461 (the file's citation says 2021). Full text behind a CAPTCHA, not completed | **Citation corrected; numbers not re-verified** | Keep the method (name the misconception, then refute it), mark the effect sizes as unverified |
| Damodaran's valuation class design (teaching-structure-and-craft.md, expert-curricula.md) | Syllabus and project PDFs, spring 2025, fetched directly (saved: `private/research-base/econ/teaching/damodaran-*.md`) | **Confirmed, with detail** | See below |

## Damodaran's valuation class, from his own documents (spring 2025)

- **Weekly rhythm:** Monday valuation of the week, class sessions, a project update, Friday topical newsletter,
  weekend weekly challenge due. Weekly challenges each have a posted solution (firm vs equity value,
  implied equity risk premium, measuring earnings, fundamental growth, terminal value, options, consistency
  in multiples, relative valuation, a "mystery project", intrinsic vs relative, valuing a patent).
- **Grading:** valuation project 40% (numbers into a shared spreadsheet 5%, report 35%), three quizzes of 10%
  each, a cumulative open-book final 30%. Quizzes are taken **without laptops**, individually, graded by him
  with partial credit: "please show all work".
- **The project:** each person values one real company, and the group must include one company with negative
  earnings, one with high growth, one non-US company in its local listing, and one service company. The
  learner writes the **narrative first** ("your story of how you see your company evolving"), then ties it
  to the key numbers, then a DCF, then comparables and a sector regression. The DCF draft is due midway,
  **reviewed and returned with comments, not graded**.
- **What transfers to the econ track:** learner-built narrative before numbers; no-tool quizzes with shown
  work; a midway draft reviewed without a grade; a required mix of company types (for him: a loss-maker, a
  high-growth firm, a Pakistani or Indian firm in its local listing, a service firm).

## Could not be checked

| Page | Reason | Status of the claim |
|---|---|---|
| zerodha.com/varsity | Cloudflare blocked automated access; not bypassed | Varsity module structure stays **[U] unverified** in teaching-structure-and-craft.md |
| sciencedirect.com (Brandts et al.) | CAPTCHA; not completed | Effect sizes unverified; he can open it himself |
| journals.sagepub.com, pubmed.ncbi.nlm.nih.gov | Bot check and cookie wall | Abstracts obtained through Europe PMC instead |
| About 70 further pages listed in each file's "Pages to open in the browser" | Mostly publisher paywalls; low decision value | Left as listed; none of the design choices below rests on them alone |
