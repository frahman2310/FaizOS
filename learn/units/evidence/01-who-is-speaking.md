id: evidence-01
skill: evidence
shape: first-contact
class: RE label, lean and proves (Pakistani statistics, company and regulator documents)
level: 1
title: Who is speaking: Pakistani statistics, companies and regulators
scored: Label the batch, Label the batch 2, One odd number, Rule them out, What's missing
records: EVID-030, EVID-078, EVID-084, EVID-065, EVID-088, EVID-022, EVID-029, EVID-028, EVID-062, EVID-046, EVID-057, EVID-061, EVID-071, EVID-034, EVID-060, EVID-086, EVID-031, EVID-085, EVID-025, EVID-013, EVID-015, EVID-016
sources: facts.md
runs: runs/ev01-gdprev.json, runs/ev01-gdpup.json, runs/ev01-shaheer.json, runs/ev01-ca.json, runs/ev01-keshare.json, runs/ev01-kegap.json, runs/ev01-remit.json, runs/ev01-exports.json, runs/ev01-groupon.json, runs/ev01-fomc.json
targets: E12 (which way it leans: better, worse or fair), E11 (before, after and the difference in every proves line), E7 (the codebook rule stated before it is tested)
week: 5 (Tuesday sitting; INTEGRATED-ECON section 5)
basis: labels per the codebook of 2026-12-13 (INTEGRATED-ECON section 12), one per item; every sentence verbatim from the evidence item bank with its label stripped; no sentence appears twice in the session; lean stem fixed for every item (review-econ.md 3a item 12); amounts in the units each source prints
built from: reading-evidence.md sections 2, 4b, 5 and 6; review-econ.md 3a items 9 to 12; audit-numbers.md lessons (no answer in the prompt, check against the source, one idea per show); figures from facts.md "Reading-evidence units" rows

## Step: Who wrote it

**Who wrote it, and your guess**

Today's items come from five kinds of document. Facts about the authors only:

1. **Pakistan Bureau of Statistics (PBS)**, Monthly Review on Price Indices: the government's statistics agency.
2. **Pakistan Economic Survey**, published by the Finance Division each June with the budget: the ministry's account of the year. It also quotes statistics measured by others (PBS, the State Bank of Pakistan) and projections made by others (the IMF).
3. **Companies**: a notice to the Pakistan Stock Exchange, audited accounts, a rights issue circular, advertisements. Written by the company, about itself or its products.
4. **Regulators**: the Competition Commission of Pakistan (CCP), the Securities and Exchange Commission of Pakistan (SECP), NEPRA (the power regulator).
5. **The IMF**, quoted inside the Survey.

**The rule for labels: who is speaking, about whom.** One label per item. Label the source document you hold; if it relays another party's figure or finding, the label depends on whose statement you are relying on, and the key says so.
- OBSERVED: measured by an official statistics agency.
- REPORTED: an entity's statement about itself, including its own unaudited estimates.
- RULING: a regulator, court, auditor or rating agency's decided finding about another party.
- ESTIMATE: a named third party's estimate.
- FORECAST: a stated expectation about what will happen.
- ASSUMPTION: a number taken as given to build something on, such as a target.
- CALCULATED: worked out from other figures by a stated formula.
- INFERENCE: a conclusion drawn from evidence.
- HYPOTHESIS: a proposed cause or mechanism not yet tested.
- OPINION: a judgement or characterisation. An undecided complaint, charge or show-cause notice is OPINION too: write "allegation" beside it.

**Lean.** From the batch on, every item also asks which way it leans: as written, does it make its subject look **better** or **worse** than the evidence behind it, or is it **fair**?

Before you start: how many of the next 6 warm-up labels will you get right? And in one line, what kind of mistake do you expect to be most common in these documents?

**Your answer.**

### Key
Kind: show
New: label by whose statement you rely on; an undecided allegation is OPINION; the lean of an item
Not scored. Record his predicted count with engine.py predict. The AI gives no reading of any document here, only these facts.

## Step: Warm-up labels

**Warm-up: label only (one item per message)**

For each: one label, and the word or detail that told you.

1. PBS, August 2026 review: "CPI inflation General, increased by 11.1% on year-on-year basis in August 2026 as compared to an increase of 9.2% in the previous month and 3.1% in August 2025."
2. Economic Survey 2025-26 (WEO is the IMF's World Economic Outlook): "The WEO projects Pakistan's real GDP growth at 3.6 percent for FY 2026, a modest upward revision from 3.2 percent, and a GDP growth of 3.5 percent in FY 2027, down from an earlier projection of 4.1 percent."
3. OGDC notice to the Pakistan Stock Exchange, 4 September 2026: final cash dividend for 2025-26 "@ Rs 6/- per share i.e. 60 percent."
4. CCP order of 11 November 2022 on Berger Paints' "No.1" logo: "No independent study or research to support the nexus for claiming it to be 'No.1' has been placed on record"
5. Economic Survey 2025-26, inflation chapter: "Inflation remained broadly manageable during FY 2026"
6. CCP show-cause notice to Askari Bank about its deposit advertisement, as quoted in the CCP order of 14 January 2010: Rs 100,000 at an effective 16.5% "should be Rs. 460,537 and not Rs. 265,000".

**Your answer.**

### Key
Kind: try
1 OBSERVED (cue: PBS, a measured past month). 2 FORECAST (cue: "projects"; the Survey is quoting the IMF about years not yet measured). 3 REPORTED (cue: the company's own board decision; the 60 percent is of the Rs 10 face value, not the share price). 4 RULING (cue: an order of the Commission, a decided finding about Berger). 5 OPINION (cue: "broadly manageable" is a judgement, the ministry grading its own year; its plain statements of what it did would be REPORTED, and the PBS figures it quotes stay OBSERVED). 6 OPINION, allegation (cue: a show-cause notice opens a case; it has not decided it; the codebook's OPINION line). Not scored. Gate: 5 of 6 and no fact/guess swap (a FORECAST or OPINION labelled as fact); else the two items in Help: Label the batch as extra practice, then continue flagged.
Two options: 2: is the Survey speaking about itself, or quoting someone's expectation? 6: has the regulator decided, or only opened a case?
Worked answer: after each of his labels, give the key's label and the one-line reason above, never "correct" alone. Close negative to show after item 6: item 4 is the same regulator's decided order, so RULING; item 6 is its undecided notice, so OPINION (allegation).
Stuck order: his own label first, then the two options, then the codebook line for the label he chose, then the answer with the reason.

## Step: Label the batch

**Label the batch, part 1 of 2 (three items, no feedback until both parts are done)**

For each item: **(a)** the label; **(b)** lean: as written, does it make its subject look better or worse than the evidence behind it, or is it fair? One line why; **(c)** proves: one line on what it proves and what it does not. Where it gives a change, write before, after and the difference, in that order, with units.

**Item 1.** Economic Survey 2025-26 (June 2026), quoting national accounts figures that its growth table credits to PBS: "The economy posted provisional GDP growth of 3.70 percent in FY2025-26, compared with 3.18 percent last year." A year earlier, the 2024-25 Survey said FY 2025 growth "is recorded at 2.68 percent".

**Item 2.** Crescent Jute Products, audited accounts for the year to 30 June 2014: profit after tax Rs 165,034,786, including a gain on disposal of property, plant and equipment of Rs 214.044 million.

**Item 3.** SECP order of 2 November 2016 on Al Shaheer Corporation, which listed on the PSX on 24 August 2015: "The said understatement of profit prior to listing and overstatement of profit after listing gave a false depiction of improvement of Company's performance post listing." The company's first quarter after listing (to 30 September 2015) had reported profit before tax of Rs 81.541 million, including a reversal of Rs 17.158 million of provision against doubtful trade debts.

**Your answer.**

### Key
Kind: scored
Score: 9 parts, each 1 (label, lean, proves for each item). A fully correct item has all three; the mastery count is fully correct items (11 of 12 over 2 batches). Proves is marked against the key's meaning: it must name the scope limit, and any change must show before, after and the difference. (1) OBSERVED (PBS national accounts, provisional); fair (the sentence says provisional); proves the first estimate of FY2026 growth, not the final rate: FY2025 itself went from 2.68 to 3.18, a difference of +0.5 points, and FY2025 to FY2026 is 3.18 to 3.70, +0.52 points (either change accepted with both sides). (2) REPORTED; better (as a reading of the business): the one-off gain of Rs 214.044 million before tax is larger than the whole profit after tax of Rs 165,034,786; proves the company booked a gain on selling assets, not that the jute business earns a profit (SECP later split the gain: Rs 139.4m realised, Rs 49.3m revaluation surplus, Rs 25.4m a deferred tax reversal). (3) RULING (a regulator's decided finding about the company); fair; proves profit was moved between periods: quarter profit before tax Rs 81.541m as reported, Rs 64.383m as it should have been, difference -17.158m; FY2015 Rs 167.432m to Rs 184.590m; it does not prove intent.
Two options: lean: does the sentence carry its own limit (fair), or does a word or a one-off make it look better than the evidence? Label for item 3: is SECP speaking about itself or deciding about another party?
Worked answer: 1 OBSERVED, fair, first estimate only (2.68 became 3.18). 2 REPORTED, better: the gain alone exceeds the year's profit. 3 RULING, fair: 81.541 to 64.383 in the quarter; intent not shown. Expert addition for item 2, shown only in Check: SECP's order of 17 June 2016 found FY2014 profit after tax should have been Rs 115,756,320, overstated 30%, because a revaluation surplus had been routed through profit.

## Step: Label the batch 2

**Label the batch, part 2 of 2**

Same three parts for each: **(a)** label; **(b)** lean: better, worse or fair, and why; **(c)** proves, with before, after and the difference where there is a change.

**Item 4.** Economic Survey 2025-26, reporting State Bank of Pakistan balance of payments data: "The Current Account posted a surplus of US $ 72 million during July–March FY 2026, compared to a surplus of US $ 1.7 billion in the same period last year."

**Item 5.** Crescent Star Insurance, rights issue circular of 17 December 2015, giving the reasons for raising new share money: "To improve the solvency and liquidity of the Company. To diversify into other businesses which would complement, provide new avenues for earning and will improve the profitability of the Company to benefit all the stakeholders."

**Item 6.** Procter & Gamble Pakistan, Safeguard advertisement, 2014: "Pakistan's No. 1 Rated Antibacterial Soap*", with the fine print "*based on product in use test by AC Nielsen in April 14 amongst 600+ consumers".

**Your answer.**

### Key
Kind: scored
Score: 9 parts, each 1, marked as in part 1. (4) OBSERVED (State Bank balance of payments data, reported in the Survey); fair (both periods given); proves: before US$1,700 million, after US$72 million, difference -1,628 million; still a surplus, nearly gone; nine months only. (5) FORECAST (an intended use and an expected effect); better: "will improve" states an intention as an outcome; proves only what the directors said the money was for. (6) REPORTED (the company about its own product, citing a test it commissioned); better: a rating test among 600-odd consumers stands in for a national rank; proves those consumers rated it well in one test in April 2014, not that it leads the market.
Two options: 5: is "will improve" something measured, or something expected? 6: does the fine print measure rank in the market, or a rating by testers?
Worked answer: 4 OBSERVED, fair, 1,700 to 72, -1,628 US$ million. 5 FORECAST, better, intention stated as outcome. 6 REPORTED, better, a 600-person test is not a market rank. Outcomes for Check: SECP (order of 5 October 2018) found Rs 76 million of the new money routed to Dost Steel on 22 December 2015 and the solvency margin short by Rs 179.949 million at end-2017; Nielsen value shares in the CCP order (20 July 2017): Lifebuoy 21.6%, Safeguard 14.3%.

## Step: Check

**Check against the key: the Pakistani batch**

Your score: [x] of 6 fully correct; your prediction was [y].

Before any reason is shown: for each item where your label or lean differs from the key's, write whose answer is right and why, quoting the words of the item. You may overturn the key if you can quote the source against it.

The key's reasons then come one disagreement at a time, each after your written view.

**Your answer.**

### Key
Kind: try
Not scored. Show his score and agreement, then one reason per disagreement, each after his written view. Accept an overturn only with a quote from the source. Record overturns: more than 1 in 10 across a month means the item bank is re-audited, not him.
Two options: for a label dispute: who is speaking, and is it about itself or another party? For a lean dispute: does the item carry its own limit, or does it claim more than the figure behind it?
Worked answer: item 5, a common split: he writes REPORTED because the company is speaking about itself. The key's reason: it is about itself, but about what will happen ("will improve"), so FORECAST; the outcome (SECP, Rs 76 million routed out the same week) shows why the label matters.

## Step: One odd number

**One odd number: read it yourself**

K-Electric (KE) supplies electricity to Karachi.

Open KE's Annual Report FY2023 yourself: https://ke.com.pk/wp-content/uploads/2025/06/KE-Annual-Report-FY-2023.pdf

In notes 13.1 and 33.2 to the unconsolidated financial statements, find:
1. the amount inside receivables that is recorded as claims for write-off of trade debts;
2. the amount recognised during the year against write-offs of bad debts, how many customers' dues it covers, and on whose authority.

Write both with their units. Then list **at least three** explanations for a claim of that size sitting on the balance sheet: some innocent, some not. No ruling out yet.

**Your answer.**

### Key
Kind: scored
Score: 4 parts, each 1: (a) both figures found with units: Rs 67,901 million in receivables as claims for write-off; Rs 16,264 million recognised in the year, dues of 82,564 customers, as allowed by NEPRA under the MYT decision dated 5 July 2018; (b) at least three explanations; (c) at least one innocent (the tariff lets KE recover bad debts it has written off, and the claim simply awaits NEPRA's decision) and one not (KE books more than NEPRA will allow, so profit and assets are flattered; claims duplicate costs already recovered; weak collection is parked as a claim); (d) each written as a mechanism, not a word ("fraud" alone does not count).
Two options: is a claim on the regulator money KE holds, or money KE expects? Who decides how much of it is paid?
Worked answer: 67,901 and 16,264 (Rs million). Innocent: the tariff allows bad-debt recovery and the claim is waiting for a routine decision. Not innocent: KE booked the full claim knowing part may be refused; part duplicates costs recovered earlier. Expert additions come only after Rule them out.

## Step: Rule them out

**Rule them out**

For each explanation on your list:
1. what evidence would rule it out;
2. **one source KE does not control** where you would look for that evidence.

Name each source as a document (who publishes it, and what it is). When you have named them, you get what the database holds on any source you named.

**Your answer.**

### Key
Kind: scored
Score: 4 parts, each 1: (a) a rule-out test for each explanation; (b) at least one source KE does not control, named as a document: NEPRA's decision on KE's write-off claims; also accepted: the auditor's report on the same accounts, a rating agency report; (c) each test fits its explanation (for "books more than allowed": compare the amount claimed with the amount NEPRA approves); (d) no source named that KE writes itself (its own press release does not count). If he names NEPRA's decision, supply it in What's missing.
Two options: is the source written by KE, or by someone who decides about KE? Would the evidence you named look different if the explanation were false?
Worked answer: Explanation "KE booked more than NEPRA will allow": ruled out if NEPRA approves the full amount; source: NEPRA's decision on the write-off claims. Explanation "routine claim awaiting approval": supported if NEPRA approves most of it on the stated rules.

## Step: What's missing

**Expert additions, then what is missing**

From the source you named (if you named it): NEPRA's decision of 5 June 2025 "approves Rs. 50,013 million ... as full and final claim ... against write off claims of Rs. 76,033 million". The Rs 76,033 million is KE's pending claim of Rs 67,902 million plus additional claims of Rs 8,131 million that KE submitted in March 2025. NEPRA disallowed approximately Rs 24,337 million, for billing before 1 July 2016, as "a clear duplication of cost"; other deductions make up the rest of the gap. KE's FY2023 accounts, two years earlier, carried the claim in full.

1. Write approved against claimed as before, after and the difference, with units, on one basis. Which way did KE's FY2023 balance lean: better, worse or fair?
2. Name one number that should be here and is not, and which way its absence bends your reading.

**Your answer.**

### Key
Kind: scored
Score: 4 parts, each 1: (1) claimed Rs 76,033 million, approved Rs 50,013 million, difference -26,020 million (65.8% approved); (1b) better: the FY2023 balance assumed more than NEPRA allowed; (2) a missing number, any of: how KE booked the disallowed part in its later accounts (a reversal or a provision); how much of the Rs 50,013 million approved belongs to the Rs 67,901 million in KE's FY2023 note, against the later additional claims; (2b) its direction: until it is shown, the balance and past profit read better than the decision supports. A mixed-basis comparison (67,901 against 50,013, ignoring the additional claims) is a set-up error for (1).
Two options: 1: does the Rs 76,033 million include claims that were not in KE's FY2023 note? 2: if a disallowed claim stayed on the books, would profit look higher or lower?
Worked answer: 76,033 to 50,013 Rs million, -26,020; 65.8% approved; the FY2023 balance leaned better. Missing: the later accounting of the disallowed part; without it the reader cannot tell whether past profit has been corrected.

## Step: Close

**Close: who is speaking**

Two lines:
1. Your predicted warm-up score, and your actual score.
2. "Next time I see ___, I do ___."

**Your answer.**

### Key
Kind: close
His own line; record with engine.py close evidence-01. A good line: "a regulator's notice: OPINION (allegation) until the order; a company's 'will': FORECAST; any change: before, after, difference." File his worst miss into the recall queue with a new-surface item due within 3 days.

## Help: Label the batch

**Two items worked in the same three parts**

Colgate Palmolive Pakistan, Max cleaner pack, 2014 to 2016: "It kills 99.9%* bacteria from surfaces, leaving floors and household surfaces, clean, shiny and germ-free" (*"Based on lab test with concentrated usage")

- Label: REPORTED. The company speaks about its own product, citing its own lab test.
- Lean: better. The footnote is a lab test at full strength; "germ-free" claims all germs on floors cleaned at normal strength.
- Proves: in a lab, the undiluted product killed 99.9% of the bacteria tested. It does not prove floors are germ-free in normal use.

Economic Survey 2025-26, reporting State Bank of Pakistan balance of payments data: "Exports stood at US $ 22.7 billion, compared with US $ 24.7 billion in" the same period last year (July to March FY2026).

- Label: OBSERVED. State Bank balance of payments data, reported in the Survey.
- Lean: fair. It gives both periods and does not dress them up.
- Proves: before US$24.7 billion, after US$22.7 billion, difference -2.0 billion; goods only, nine months.

Now write item 2 of the batch again, all three parts, in the same layout.

**Your answer.**

### Key
Kind: show
New: -
Then send Label the batch again, whole and verbatim. Do not mark the Help items; they are worked.

## Retry

**Retry: three new items, same three parts**

1. Economic Survey 2025-26, reporting State Bank of Pakistan data: "workers' remittances increased by 8.2 percent" (July to March FY2026). The same chapter's table gives 28,031 (July to March FY2025) and 30,319 (July to March FY2026), US$ million.
2. Economic Survey 2025-26, reporting State Bank of Pakistan reserve statistics: "Foreign exchange reserves rose to US $ 22.6 billion by 15th May 2026", with the chapter box splitting it as "SBP: US$ 17.1  Banks: US$ 5.5".
3. Hyundai Nishat Motor, launch of 11 August 2020: introductory price of PKR 4,899,000 for the Hyundai Tucson GLS/FWD, with "for a limited period only" in small print.

For each: (a) label; (b) lean: better, worse or fair, and why; (c) proves, with before, after and the difference where there is a change.

**Your answer.**

### Key
Kind: scored
Score: 9 parts, each 1. (1) OBSERVED; fair; before 28,031, after 30,319, difference +2,288 US$ million; nine months, formal channels only (part may be money moving from informal to formal channels). (2) OBSERVED (SBP's reserve statistics, reported in the Survey); REPORTED is also accepted when he gives the reason "SBP reports its own holdings" (SBP speaking about itself); fair (it gives the split); proves total reserves; only the SBP's US$17.1 billion is the state's to use; the banks' US$5.5 billion belongs to banks. (3) REPORTED; better (reads cheaper than most buyers could pay): the small print limits the price to a short window; proves the price was announced, not the car's price afterwards. Expert addition after marking: the window lasted under 24 hours and the price then rose by PKR 200,000 to PKR 5,099,000 (CCP order of 15 April 2025, fine PKR 25,000,000).
Worked answer: 1 OBSERVED, fair, 28,031 to 30,319, +2,288. 2 OBSERVED (or REPORTED: SBP about its own holdings), fair, SBP 17.1 of 22.6. 3 REPORTED, better, the small print limits it.

## Cold

**Cold check (7 days later, AI off): three items from another country**

1. Groupon, IPO registration statement, 2 June 2011: "In 2010, we generated revenue of $713.4 million". Groupon sells vouchers.
2. Kellogg advertising, 2008: "A breakfast of Frosted Mini-Wheats® cereal is clinically shown to improve kids' attentiveness by nearly 20%."
3. US Federal Reserve, March 2021, the middle value of its policymakers' projections: "PCE inflation 2.4" for 2021 (percent; PCE is a US price index).

For each: (a) label; (b) lean: better, worse or fair, and why; (c) proves, with before, after and the difference where there is a change.

**Your answer.**

### Key
Kind: scored
Score: 9 parts, each 1. (1) REPORTED; better: the company chose the measure, and a voucher seller's "revenue" may be the full voucher price, most of which it passes on to merchants ("fair" scores the lean 0 unless his proves line raises gross against net); proves the value of what was recorded as revenue, not what Groupon kept. Outcome: restated revenue $312.9 million; before 713.4, after 312.9, difference -400.5 ($ million). (2) REPORTED (the company's summary of a study it paid for); better: "nearly 20%" is the best case; proves some children in one company-funded study improved; the FTC complaint (20 April 2009; a complaint, so OPINION, allegation, later settled by consent order) alleged about one in nine improved by 20% or more and the average gain was 10.6%. (3) FORECAST; fair (it is labelled a projection); proves what the median policymaker expected in March 2021, not the outcome; the December 2021 projection for the same year was 5.3: before 2.4, after 5.3, +2.9 points.
Worked answer: 1 REPORTED, better, 713.4 to 312.9. 2 REPORTED, better, best case shown as typical. 3 FORECAST, fair, 2.4 to 5.3.

## Cards

- Q: A regulator's show-cause notice says a bank's advertised return is wrong. Label? | A: OPINION (allegation), until an order decides it || Q: The same regulator's final order says the advertisement was deceptive. Label? | A: RULING
- Q: A company's own unaudited estimate of a loss. Label? | A: REPORTED || Q: A named rating agency's estimate of the same loss. Label? | A: ESTIMATE
- Q: FY2025 growth first 2.68%, later 3.18%. Before, after, difference? | A: 2.68, 3.18, +0.5 points || Q: Current account surplus US$1.7 billion, then US$72 million. Before, after, difference? | A: 1,700, 72, -1,628 US$ million
- Q: A company says new money "will improve the profitability". Label and lean? | A: FORECAST; better (intention stated as outcome) || Q: An ad's fine print says a 600-person test. The headline says No. 1. Lean? | A: better (a test stands in for a rank)
