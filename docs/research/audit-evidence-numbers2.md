# Audit: evidence placement e1, evidence units 01 to 02, numbers units 06 to 07

Written 2026-12-14. Independent, adversarial check. Nothing in the units was edited. Checked against
INTEGRATED-ECON section 12, `reading-evidence.md`, `review-econ.md` 3a, `audit-numbers.md`, `learn/facts.md`,
and the runs. All arithmetic recomputed in python.

**Counts: 3 blockers, 13 major, 11 minor (27 findings).**

**Arithmetic:** every unit figure reproduces except the sales-tax figure in finding 1 (PIA 15.594, 36.977, 71.967,
34.99, -19.396, 359.1%, 30.648 / 25.5%, 47.2%; Infosys 19,874.6 / 597.6 / 283.4 / 32.2%, 20,460.4, 20,762.7,
-302.4; Instacart 1,338.6 / -131.6 / 1,207; Wipro 3,533.3 / -3,335.3 / +198; Satyam 321, 94.0%, -588; HDFC 904.51;
Al-Abbas 31.68% / 46.4%). The E11 keys are right. Two keys rest on a rounded input (finding 22).

**Figures re-opened 2026-12-14 (facts.md dates updated on these rows):** PIA H1 2023 revenue, gross profit,
loss before tax, "359%", "good financial results", exchange loss and finance cost (OCR of the PSX scan);
Infosys FY2026 (20,158 / 19,277 / 4.6% / 3.1%, April guidance 1.5-3.5%, constant currency definition);
Infosys Q1 FY27 (5,082 / 4,941 / 2.4% / 2.8%, July guidance 1.5-3.0%); HDFC note 8 quote; Wipro quarter;
Instacart Q4 (already 2026-12-14); Satyam letter and release; PBS August 2026 CPI (11.1 / 9.2 / 3.1; rural
12.2 / 9.9 / 2.5); Economic Survey chapter 8 (remittances 28,031 / 30,319, 8.2%, exports 22.7 / 24.7, reserves
22.6 with SBP 17.1 and banks 5.5, current account surplus US$72 million). NEPRA TRF-362 was re-opened but
NOT date-updated (finding 1).

**Unverified (fetch refused or unreadable, logged not worked around):** SECP orders (Crescent Jute, Al Shaheer,
Al-Abbas, Crescent Star): HTTP 403. KE Annual Report FY2023: file over the fetch size limit. SEBI orders
(sebi.gov.in): host not reachable. Economic Survey Highlights (GDP 3.70 / 3.18; fiscal deficit): over size limit.
CCP and CCPA orders, FTC and SEC 2020-21 orders, Groupon, FOMC, BLS: not opened.
**SEBI status check (press only, not the order text):** Rajesh Exports: SEBI issued a confirmatory order on
14 October 2026 that says it is not a final determination, so the 3 June 2026 order is still OPINION
(allegation) territory. Zee: no final order found; the 12 June 2023 interim order was confirmed and the SAT
upheld it. Neither has a final order. Re-check before use.

## The three contested label calls

| Call | Ruling |
|---|---|
| Economic Survey statistics OBSERVED | Defensible, not safe. Codebook says "measured by an official statistics agency", and the measuring agency is not the Survey's author (Finance Division). But the units never name the measurer in the stem, and the same units call the Survey "the ministry's account" and label its other sentences by the Survey as speaker (OPINION, FORECAST). A learner writing REPORTED has a quotable reason and the keys have no accepted-alternative line. Findings 4 and 5. |
| NSO estimate for an unfinished year FORECAST | Defensible by "stated expectation about what will happen", but it is a new codebook branch not recorded in section 12, and the cue "is estimated" appears in both FORECAST and OBSERVED items. Accept only if recorded in section 12 and the stems carry the date. Finding 7. |
| HDFC relaying RBI REPORTED | Correct under "who is speaking, about whom" (HDFC about its own book; quote verified). But the general rule written for it ("the one who passes it on is the speaker") contradicts unit 01, where relayed IMF and PBS figures keep their originator's label. Keep the label, fix the rule. Finding 6. |

## Findings

| # | Unit | Location | Severity | Problem | Fix |
|---|---|---|---|---|---|
| 1 | evidence-01 | What's missing (text and Key); facts EVID-034 | **blocker** | States the sales tax in the Rs 76,033 million claim as "about Rs 8,431 million". NEPRA TRF-362 table (OCR, page 4) prints 8,131 (67,902 + 8,131 = 76,033; 8,431 gives 76,333). A learner who checks the claim basis is told a wrong number, and facts.md carries it. Also Rs 76,033m less 24,337 disallowed is 51,696, not 50,013; the 1,683 gap is unexplained. | Change to 8,131 in unit and facts row, then re-open and date the row. Add that other disallowances make up the rest of the 26,020. |
| 2 | evidence-01 | Cold item 1 stem | **blocker** | "Groupon sells vouchers for merchants' goods and passes most of each voucher's price on to the merchant" hands over the lean (better) and the proves line (value of vouchers, not what Groupon kept). The Cold measures nothing. | Give only the sentence and "Groupon sells vouchers". |
| 3 | numbers-06 | Direction and size, rule line | **blocker** | "write a loss with a minus, so a gross loss of 4.342 is -4.342 and a loss before taxation of 41.319 is -41.319" gives the unit's own E11 trap away before he commits. The Build key then scores dropping the minus as a set-up error. | Delete the rule; keep the pointer rule for after a mismatch. |
| 4 | evidence 01, facts | Batch item 1 and 4, Retry 1 and 2; Who wrote it | major | Survey statistics are OBSERVED but the stems never name the measuring agency; the key adds "PBS national accounts" and "State Bank balance of payments data" from outside the item. Provisional GDP is approved by the National Accounts Committee, not PBS alone (unchecked here). The unit also teaches the Survey as "the ministry's account". | Name the measurer in the stem (or accept REPORTED with the reason) and record the "official statistic relayed in the Survey" rule in section 12. |
| 5 | evidence-01, facts | Retry item 2 (reserves); facts EVID-085, EVID-056, row 75 | major | Same figure, two labels: facts row 75 labels SBP reserves REPORTED (SBP speaking about itself), EVID-085 and the Retry key label SBP's US$17.1 billion OBSERVED. Fiscal deficit (EVID-056) is the government's own accounts, also OBSERVED. By the codebook both are an entity about itself. | Relabel REPORTED, or write the exception in section 12 and teach it. |
| 6 | evidence-02 | Who wrote it, third bullet; warm-up item 6 | major | "When a company passes on what a regulator told it, the company is still the one speaking" overgeneralises, contradicts unit 01 (Survey relaying IMF is FORECAST, relaying PBS is OBSERVED), and states warm-up item 6's answer before he labels. | Say only that a bank's note about its own RBI assessment is the bank speaking about itself; drop the line from the pre-test show. |
| 7 | evidence-02 | Who wrote it, second bullet; warm-up 2; Help; item 3 | major | Rule "estimate for a running year is FORECAST even from a statistics agency" is not in section 12, and warm-up 2 and batch item 3 both say "is estimated" with opposite labels; only the date separates them, and the stem does not say the year ends in March. It also states warm-up 2's answer first. | Record in section 12; state fiscal-year end in the stems; do not put the rule in the pre-test text. |
| 8 | evidence-01, 02 | Cold item 2 (unit 01) key; "found" wording | major | "The FTC complaint (20 April 2009) found about one in nine ..." presents an undecided complaint as a finding, against the codebook the unit teaches (complaint = OPINION, allegation). Same wording risk in warm-up 6 outcome lines. | Say "alleged", or cite the settled order. |
| 9 | numbers-06 | The story, last question | major | "between gross profit and loss before taxation, what changed" names the middle row, and "Below it sit the rest of the costs" defines it; audit-numbers finding 2 required him to name it. The Story also says "Two words first" and gives one. | Ask only what changed between the two half-years; fix the count. |
| 10 | numbers-06 | Build key (b), (f) | major | Key scores a gross-margin row and margin points (-6.1%, 9.4%, +15.5) that no prompt asks for ("the lines in The story" has no margin). A correct learner loses 2 of 6. | Ask for gross profit as a percent of revenue, or drop (b)/(f) margin. |
| 11 | numbers-07 | Direction Q3 | major | "what third column would let you split the change?" announces that a third column exists. Key answer is that column. | Ask only which two states to compare. |
| 12 | numbers-07 | Retry, Cold | major | Both hand over the recipe ("more orders at the old GTV per order, and ..."; "more revenue at the old margin, and ...") and test a price-volume split the unit never teaches. The unit's own skill (constant currency split) is not tested after a miss or at 7 days. | Retry and Cold on another company's constant-currency figures (needs facts rows), or move the volume split to its own unit. |
| 13 | evidence-02 | Retry item 3 | major | Satyam's revenue sentence was already in the odd-number stem (38.8%) and the key says "given what the odd-number step showed". Not a new surface; the answer is carried from the unit. | Replace with an item from another company. |
| 14 | evidence-02 | One odd number | major | Links the 17 October 2008 release, which has no balance sheet and no cash figure (checked); Rs 5,361 crore comes from the later confession letter. The stem also states why the number is odd ("rather than paying it out or using it"), which is his job. The learner "reads the source" and cannot find the number. | Link the document that holds it, or give the figure from a source that does not reveal the fraud; drop the "is the odd number" reason. |
| 15 | evidence-01 | One odd number intro | major | "NEPRA, the power regulator, sets the tariff KE may charge" names the outside source that Rule them out then scores as the accepted answer. | Remove NEPRA from the intro; state only that KE is a regulated utility. |
| 16 | placement e1 | Item 4 stem | major | "Hindenburg is a short seller: it held positions that pay off if Adani shares fall" supplies the stake cue the key cites. Header claims "no cue in the stem". | Name only the author and title. |
| 17 | evidence-01, 02 | Who wrote it | major | Both shows contain the codebook text that answers warm-up items (show-cause notice versus order; interim versus final), so the warm-up gate measures recall of the preceding screen. | Keep definitions, drop the item-specific contrasts (they belong in the close negative after the item). |
| 18 | evidence-01 | Batch item 3 key, "proceedings ended with a warning" | minor | Not in facts.md; SECP fetch refused. Unverified. | Add a facts row or remove. |
| 19 | evidence-01 | Batch item 2 key | minor | Gain Rs 214.044m versus proceeds 228.2 less book value 88.8 = 139.4m: the printed numbers do not reconcile and the key does not say why (revaluation surplus 49.3m, per the facts row). SECP order unverified. | Show the reconciliation or drop the proceeds comparison. |
| 20 | evidence-01 | Retry item 3 key | minor | "proves some cars were booked at that price" is not in facts. | Say "proves the price was announced". |
| 21 | evidence-01 | Retry item 2 and batch item 4 stems | minor | Quoted sentences ("rose to US $ 22.6 billion by 15th May 2026"; "during July-March FY 2026, compared to ... 1.7 billion") are not in chapter 8 as fetched (box and "posted a surplus of US $ 72 million, supported by..."). May be in Highlights (unreadable here). | Re-open Highlights and quote exactly. |
| 22 | numbers-07 | Build key, What it shows | minor | 3.1% is a rounded input, so 597.6 / 283.4 / 32.2% are good to about +/-10 million; unit header says so, learner text and key do not. A learner using 3.05% is marked wrong. | Accept a range and say "about". |
| 23 | evidence-02 | Satyam What's missing | minor | SEC 2011 action on the auditors' affiliates ("let the company control the bank confirmations") has no facts row. Unverified. | Add the SEC release to facts. |
| 24 | evidence-01, placement e1 | Warm-up 1; e1 item 1 key | minor | e1 key reveals general CPI 11.1%, the unit 01 warm-up 1 answer; same document family repeats. | Use another month in the warm-up. |
| 25 | placement e1 | how: line | minor | "skip the codebook show in Who wrote it" is impossible: that step is one block holding authors and codebook. | Split the step or reword the branch. |
| 26 | placement e1 | Item 6 | minor | Tests the label ASSUMPTION for a "target" given only ten names with no definitions; vocabulary, not reading. FORECAST/OPINION are arguable. | Add an accepted-alternative note or drop. |
| 27 | numbers-06 | Check Q2 / facts EVID-064 | minor | Taxation 902,088 and net loss 61,617,444 not re-opened (OCR did not reach the statement); row not date-updated. | Re-open the reviewed statement page. |

## Notes on the other checks
- **Step spec / difficulty:** step order matches the econ spec; weeks 5 and 6 difficulty is fair except where findings 12 and 14 change what is tested. Retry and Cold are new surfaces in unit 01 (except none) and numbers-06 (Al-Abbas, fiscal deficit); unit 02 Retry 3 and numbers-07 Retry/Cold: findings 13 and 12.
- **E11 and E12 traps:** keys correct (before minus after with the minus kept; "359%" and "net loss" lean toward looking bigger and smaller respectively). The trap is undermined by finding 3.

## Fixes applied (2026-12-15, by the evidence-track writer)

Blockers
- 1 KE: the unit now says Rs 76,033m = pending claim 67,902m + additional claims 8,131m (submitted March 2025); about 24,337m disallowed for billing before 1 July 2016; other deductions make up the rest. "Sales-tax inclusive" wording removed from the key; the missing-number option is now the split of the approved amount between the FY2023 claim and the later claims. facts EVID-034 rewritten from the NEPRA decision (re-opened 2026-12-14; the decision's total cell prints 8431 but its rows sum to 8,131).
- 2 Groupon Cold stem cut to "Groupon sells vouchers."; the gross-versus-net reason now lives only in the key.
- 3 numbers-06 Direction: the minus-sign rule line deleted ("No calculator yet." only).

Majors
- 4, 5 Survey stems now name the measuring agency (batch 1: PBS national accounts; batch 4, Help exports, Retry 1 and 2: State Bank of Pakistan). Who wrote it says the Survey quotes others' statistics. facts row 75 (SBP reserves) set to OBSERVED, consistent with EVID-085; EVID-056 (ministry's own fiscal figure) set to REPORTED. W5 key notes ministry judgement = OPINION, its own claims = REPORTED, quoted PBS figures = OBSERVED.
- 6, 7, 17 Unit 02's three "things to carry" bullets removed; replaced by the general relay rule (ruling 3 wording) plus "a word such as 'estimated' never decides a label". The same relay rule is in unit 01's codebook line. Unit 01's show-cause/order contrast removed from Who wrote it (W6 key now points to the codebook's OPINION line). Fiscal-year end dates added to unit 02 W2, batch item 3 and Help; keys rest on who speaks and when. One line added to INTEGRATED-ECON.md §12 recording the branches.
- 8 Kellogg: key says the FTC complaint "alleged" and labels it OPINION (allegation); facts EVID-015 description marked likewise (row label stays REPORTED for Kellogg's own claim).
- 9 numbers-06 Story: "One term first", the "Below it sit..." sentence dropped, question now "what changed between the two half-years, and how big was each change?".
- 10 numbers-06 Build key: margin row and margin points removed from (b) and (f); margins left to What it shows.
- 11 numbers-07 Direction Q3 now "Which two states would you compare?"; key and hints adjusted.
- 12 numbers-07 Retry and Cold replaced with constant-currency splits (Uber Q4 2025 revenue, a tailwind; Uber FY2025 gross bookings, a headwind), no recipe in the stem. Source re-opened 2026-12-14 (SEC 8-K exhibit); facts row MOD-BIZ-UNITECON and runs numbers-07-ur*/ug* added. Last card switched to a headwind case.
- 13 Unit 02 Retry item 3 replaced with ICICI FY2016 standalone profit (facts EVID-040 added; outcome Rs 97.3bn to 90.3bn per the FY2017 20-F; run ev02-icici).
- 14 Satyam odd number: cash given as the books' figure as later quoted by the chairman; the "is the odd number" reason removed.
- 15 NEPRA tariff sentence removed from the KE intro.
- 16 e1 item 4: short-seller sentence moved from stem to an after-marking note in the key.

Minors fixed
- 18 "proceedings ended with a warning" removed.
- 19 proceeds/book-value comparison replaced with SECP's split of the 214.044m gain (139.4 realised, 49.3 revaluation surplus, 25.4 deferred tax), all from the facts row.
- 20 Hyundai key: "proves the price was announced".
- 22 numbers-07 Build and What it shows say "about" and accept each part within 9.6 ($ million; half a hundredth of 19,277, run numbers-07-irange).
- 23 SEC 2011 auditor sentence removed.
- 24 e1 item 1 key no longer mentions general CPI 11.1%.
- 25 e1 how: line now says send Who wrote it as a reference card.
- 26 e1 item 6: FORECAST with the right reason is recorded as a near miss (still 0).

Left open
- 21 Survey Highlights quotes (reserves, current account) not re-opened: the Highlights PDF was unreadable in the earlier audit and I did not fetch again. The figures are in facts rows; only the exact wording is unverified.
- 27 PIA taxation 902,088 and net loss 61,617,444 not re-opened (statement page not reachable by OCR before); rows unchanged.
- SECP Al Shaheer and SEBI orders remain at item-bank verification (2026-09-25), not re-opened.
- Unused Instacart and Wipro runs left in learn/runs and the numbers-07 header; harmless.

Checks: `python3 learn/check_unit.py learn/units/*/*.md learn/units/*/placement/*.md` 25/25 PASS; `python3 learn/selftest.py` all attacks caught. Not committed.

## Re-audit 2026-12-15

Scope: only what changed. `check_unit.py` on all units and `selftest.py`: all PASS, all attacks caught.

**(a) Blockers and majors: all 3 blockers and all 13 majors are resolved.**
- 1 KE: I was wrong about the cause. Re-read NEPRA TRF-362: 8,131 is the additional claims KE filed on 18 March 2025, not sales tax (67,902 + 8,131 = 76,033; sales tax is a separate Rs 6,619 million, para 11.3, confirmed in the OCR). The unit's new wording is correct, and the basis trap now has a sound key (50,013 is below even the FY2023 note's 67,901, so "better" holds).
- 2, 3 Groupon stem and the minus-sign rule line: gone.
- 4, 5 Survey stems name PBS or SBP; section 12 now records "labelled by the agency that measured them" (INTEGRATED-ECON, 2026-12-14 line); relay rule in both units is general and gives no warm-up answer.
- 6, 7, 17 pre-test bullets removed; fiscal-year ends are in the stems.
- 8 Kellogg "alleged"; 9, 10, 11 numbers-06 Story, margin scoring, numbers-07 Direction Q3: fixed as described.
- 12 numbers-07 Retry and Cold are now constant-currency splits with no recipe in the stem. 13 ICICI replaces repeated Satyam. 14, 15, 16: fixed.

**(b) New material, new issues (none above minor):**
- N1 minor: numbers-07 Cold title "the other way round" announces the headwind. Retitle "Uber's year".
- N2 minor: SBP reserves are SBP's own holdings; OBSERVED stands only through the section 12 "labelled by the measuring agency" line. Defensible, but the same learner who writes REPORTED has a quotable reason; accept it with the reason, as for the Survey.
- N3 minor: Cold part 3 "which would you set guidance against" repeats a Compare idea in the stem. Fine; ask "which would you set guidance against" only after he writes the lean.
- Rounding tolerances (+/-60 and +/-814 $ million) recomputed: half a point of 11,959 and 162,773. Currency signs survive them. Arithmetic: 11,959 x 1.19 = 14,231.2, +2,272.2 / +134.8 / +2,407; 162,773 x 1.20 = 195,327.6, +32,554.6 / -1,873.6 / +30,681; ICICI 97.3 to 90.3 = -7.0 billion. All correct.

**(c) Sources traced 2026-12-15.** Uber 8-K exhibit 99.1: Q4 revenue 14,366 and 11,959 (20% reported, 19% constant currency), full-year gross bookings 193,454 and 162,773 (19% and 20%), definition and the Q1 2026 tailwind of about 4 points all match. ICICI 6-K: Rs 9,726 crore, US$1.5 billion (and the prior year Rs 11,175 crore) matches; 20-F: 97.3 to 90.3 billion, gross NPAs +51.0, net +40.3, provisions +10.7 match. facts EVID-040 re-opened date set to 2026-12-15 (small Edit). Still unverified: Survey Highlights wording, PIA taxation line, SECP and SEBI orders (item-bank date only).

**Uber reuse ruling: no contamination of the Retry or the Cold.** Unit numbers-02 showed only Q4 2025 segment gross bookings, revenue and adjusted EBITDA (Mobility, Delivery), never total revenue, annual gross bookings, growth rates or currency. The skills differ (cost layer per order dollar against a currency split), and nothing in 02's feedback gives an answer to either item. The cost is familiarity with the company and release, so the Cold does not meet "another company"; acceptable, but a different company is better if a facts row can be opened.

**Verdict: PASS.** No new blockers or majors; 3 new minors (N1 to N3). Open from before: 21, 27 and the SECP/SEBI order re-opens.

## Closed 2026-12-18

- N2: evidence-01 Retry item 2 key accepts REPORTED for SBP reserves when he gives the reason "SBP reports its own holdings" (OBSERVED stays the main answer; worked answer notes both).
- N3: numbers-07 Cold part 3 now asks only which growth figure looks better; "which would you set guidance against" is a follow-up sent after he writes the lean. N1 was already done (title "Uber's year").
- Re-opened 2026-12-18: Economic Survey 2025-26 Highlights PDF (finance.gov.pk). Matches: GDP 3.70 / 3.18, current account surplus US$72 million against US$1.7 billion (July-March FY2026), reserves US$22.6 billion with SBP 17.1 and banks 5.5, and the sentences quoted in evidence-01 (finding 21 closed). facts EVID-057 and EVID-085 re-opened dates set to 2026-12-18. EVID-029 date not changed: FY2024 2.62 is not in Highlights (3.70 and 3.18 match).
- Not re-opened (blocked): PIA statements (dps.psx.com.pk, HTTP 403; taxation 902,088 and net loss 61,617,444 still unverified, finding 27); SECP orders Crescent Jute, Al Shaheer, Crescent Star (secp.gov.pk, HTTP 403); SEBI orders Milestone/Rehvar, Zee, IndusInd, Rajesh Exports (sebi.gov.in, host unreachable). No workaround tried. Item-bank dates unchanged.
