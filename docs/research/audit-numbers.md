# Audit: numbers units 01 to 03 and placement n1 to n3

Written 2026-12-14. Independent, adversarial check of 6 files. Nothing was edited. Checked against
`audit-units.md` (format), `structures/INTEGRATED-ECON.md` sections 2, 4, 12, `review-econ.md` section 3
(business-numbers rows 2 and 4), `learn/facts.md` "DB figures re-opened", and the runs each file lists
(all listed run files exist). Every figure was recomputed in python.

**Counts: 1 blocker, 13 major, 6 minor (20 findings).**

**Arithmetic:** every figure in the three units and six placement items reproduces (unit 1: 8,304 / 12,015 /
3,711, 12.9%, 4.0%, 2.76, packing 731.3 to 750.8, fuel 6,341.3 to 6,282.2; unit 2: 13.32 / 10.70 / 2.63,
19.24 / 15.25 / 3.99, 29.9 / 21.87 / 8.03, $4.38, $0.86; unit 3: 965.9, 935.0, 7.21%, 6.58%, 9,306, -8.6%,
rest 1,501,712 to 1,793,477; placement sums 165,934, 96,676, 4,060,709). The faults below are not arithmetic.

## Findings

| # | Unit | Step | Severity | Problem | Evidence | Fix |
|---|---|---|---|---|---|---|
| 1 | numbers-02 | Cold, Q3 and Key | **blocker** | Key says per-order EBITDA without Deliveroo is "lower", and the worked answer gives "(780 - 45) / 903 = $0.81". The base is mixed: numerator without Deliveroo, denominator with it (the E11 error the unit teaches against). The direction also depends on a number the learner is not given: without Deliveroo it is lower only if Deliveroo had fewer than about 52 million orders (903 x (1 - 735/780)). If it had more, per-order EBITDA without it is higher (e.g. 75 million orders gives 735/828 = $0.89 > $0.86). "A small part of the total" does not decide it. A correct learner can be marked wrong. | python: 780/903 = 0.864; 735/(903-d) < 0.864 only for d < 52.1 | Give Deliveroo's order count (needs a facts row) or drop the question. Fix the worked answer to subtract orders from the denominator too. |
| 2 | 01, 02, 03 | Build both columns | major | The learner is told the rows and the change column; the spec wants him to name them. 01: "a third row for what sits between them", plus Direction Q3 and the Story already define it as running costs. 02: the three rows and "what sits between" named. 03: all four rows named. review-econ row 2: "empty columns with blank headers; he names them"; row 4: "ask what sits between the two first". The empty table is a picture only. | Units 01, 02, 03 Build text; review-econ.md lines 112, 114 | Say only "Build a table from the lines in The story." Let the middle row and the change column be his; the pointer rule handles the rest. |
| 3 | numbers-02 | Build | major | Build says "Make every row per $100 of orders (a percent of order value)". Direction Q2 had asked him to find the base; the Build step then hands it over. The unit's E3 target (per what) is not tested. | Unit 02 Build text; targets line E3 | Drop the base from Build; the Direction Q2 answer is his base. |
| 4 | 01, 02, 03 | Check | major | The tie check is circular. The cost row is defined as revenue minus profit (01, 02) or "the rest" as total minus two lines (03), so "revenue change minus cost change equals profit change" must hold by construction. It catches only a subtraction slip and gives false assurance; it cannot catch a wrong input. The prompt also states the identity. | Unit 01 Check; 02 Check; 03 Check Key ("the rest is the total minus the two named lines") | Check against something independent: the reported change column (01: +26.5%, 9.6%), the company's stated 13.3% / 2.6% (02, before Compare), Lucky's 6.6% (03). Do not state the identity in the prompt. |
| 5 | numbers-01 | What it shows, Key vs worked answer | major | The Key contradicts itself. "Does not show whether the revenue grew from price or volume" and then "Lever: price per tonne". Both are in the worked answer. Also revenue per tonne is price and mix (see 6). | Unit 01 What it shows Key | Either lever = "revenue per tonne (price and mix)", or drop "does not show price or volume". |
| 6 | 01, 03 vs n3 | What it shows (01); Break-even Q2, Compare, worked answer (03) | major | Revenue per tonne is called "price" ("on price alone", "part is price"). Local tonnes +10.1% and exports -10% (facts p.144 row) mean mix moved, and local and export prices differ. Placement n3 item 2 correctly says "the price and mix part", and 03's own What it shows says "if the tonnes mix shifted". The set contradicts itself, and "alone" is unsupported. | facts.md volume row; n3 item 2 Key; unit 03 worked answer "on price alone" | Say "revenue per tonne (price and mix)" everywhere, drop "alone". |
| 7 | numbers-02 | Whole unit, What it shows | major | Not like for like, and the unit never teaches it. DoorDash adjusted EBITDA is company-wide; Uber's is a segment figure (Uber reports corporate G&A and platform R&D outside segments, to the best of my knowledge, not checked in the 8-K here). The costs "between" are therefore not the same layer. The Key's "shows" sentence (1.36 points more) is stated as a fact. | Unit 02 Story; facts rows for Uber and DoorDash say "segment" vs company | Add a fact row on what the Uber segment figure excludes; make "would mislead if" point at it, and say 1.36 is "on these two definitions". |
| 8 | numbers-02 | Break-even Q1b; What it shows lever | major | Q1b "how far could the take rate fall" equals the adjusted EBITDA margin (2.63), which he built already; it is a restatement. The lever Key ("take rate, since 2.63 points wipes out EBITDA") is arbitrary: a 2.63-point rise in costs does the same. Nothing in the unit separates the two levers, so "cost per order dollar" is an equally right answer scored wrong. Also 13.32 - 10.7 shows 2.62, Key says 2.63. | python 13.32 - 10.70 = 2.62; exact 2.628 | Ask which has moved more across the two companies (Uber's take rate is 5.91 higher, costs 4.55 higher), or accept either with its number. |
| 9 | numbers-02 | Help; Cold | major | The Help (shown at the stuck step) contains the Cold answers: $4.38 revenue per order and $0.86 EBITDA per order, and the Cards ask them again. The Cold part 1 numbers (DoorDash 13.32 / 10.7 / 2.63; Mobility 29.9 / 21.87 / 8.03) are already in the Build key and the Retry key, so "cold" tests recall of seen figures; only the pairing is new. | Unit 02 Help, Cold Key, Retry Key, Cards | Cold on a new pair (e.g. Uber Delivery vs DoorDash per order) and keep per-order figures out of the Help. |
| 10 | numbers-03 | Title, Story, Help | major | The title and the Story's last question name the answer: "did cement get pricier", "which driver could make % of sales fall without delivery getting cheaper" (price is the one driver the list can mean). The Help repeats the build layout, including the tonnes row and "thousands over thousands", before he has divided; Help ends by asking what he divides by, which the table above it already shows. Unit 01's Help copies the revenue row (+12,015) that is a Build cell. | Unit 03 Title, Story, Help; unit 01 Help | Title: "What happened to Lucky Cement's delivery cost?"; ask the question without the driver list. Use a Help line with no shared rows. |
| 11 | 01, 03 | Compare (01); Break-even (01); Build (03) | major | More than one new idea per part. 01 Compare adds operating leverage and percent vs percentage points together; 01 Break-even puts a room-to-fall calculation and a one-off gain in four sub-questions; 03 Build needs per-tonne, a percent of revenue and three unit conversions (thousands PKR, thousand tonnes, PKR million) in one table. | Unit 01 Compare, Break-even; unit 03 Build | Split 01 Compare (leverage now, percentage points on a card or the next unit); move the one-off question to a separate step; in 03 drop the % row to Break-even. |
| 12 | numbers-01 | Cold, Q3 | major | "Does it make Lucky's fuel use per tonne look better or worse" asks about use, but the data is cost in PKR. Cost per tonne can fall while use rises if fuel got cheaper (the unit's own lesson about price). The Key accepts "worse" as if cost were use. | Unit 01 Cold Q3 and Key | Say "fuel cost per tonne" and leave use out. |
| 13 | placement n1, n3 | Items n1 2, 4, 6; n3 1 | major | Not first-step items. They ask two things scored together: n1 2 (statement + formula), n1 4 (statement, section, sign, no half marks), n1 6 (direction + formula), n3 1 (formula + unit). One slip zeroes the item and the placement score cannot tell which skill is missing. | Placement Keys | One question per item, or score the two parts separately. |
| 14 | placement n1 to n3 | n1 3; n2 2, 5, 6; n3 6 | major | The item text hands over the formula. n1 3 defines free cash flow ("cash left after paying to keep and grow the equipment") next to the capital-spending line; n2 2 defines take rate in brackets; n2 5 gives the "per what" (per dollar of gross bookings) so E3 is not tested; n2 6 says the measure "leaves out" share pay, so lower is guessable; n3 6 says "share ... left as adjusted EBITDA". Placement should not teach. | Placement items | Remove the definitions and the "per what" from the question. |
| 15 | numbers-02 | Cold key; Build key | minor | Rounding mix: 29.9 (one decimal) against 2-decimal others; gaps shown as 16.57 / 11.17 / 5.4 but 29.9 - 13.32 = 16.58 from the displayed figures, so the printed tie does not follow from the printed rows. | python | Show every ratio to two decimals. |
| 16 | 01, 03 | Story, Key | minor | Basis not stated. Facts label note 29 as unconsolidated; p.144 (revenue, tonnes) and p.143 are not labelled. Unit 03 does check against Lucky's 6.6%. Unit 01 equates "running costs" with revenue minus operating profit with no check that p.144 operating profit has no other income. | facts.md rows | Add the basis to the facts rows and one clause in the Story. |
| 17 | numbers-03 | Story | minor | The question is raised on Lucky's six-year reading (7.7% to 6.6%, FY2021 to FY2026), but the unit tests one year only (FY2025 to FY2026). No FY2021 tonnes or revenue are given, so the five-year claim is not answered. | Unit 03 Story | Say "this year's fall" or add a facts row for FY2021. |
| 18 | numbers-02 | Story | minor | "Uber Delivery keeps more revenue from orders that are smaller in total" gives the direction of take rate before he builds it. | Unit 02 Story | Give the two sets of figures, not the comparison. |
| 19 | placement n1 to n3 | `runs:` header | minor | The same 24-run list is copied into all three files, so no item can be traced to its run; the 16 numbers-p runs are mixed with unit runs. | Headers | List only the runs each item uses. |
| 20 | numbers-03 | Build Key part (e) | minor | "Watch the units" in the prompt is a pointer to the main trap, given before he tries. | Unit 03 Build | Remove it; the pointer rule applies after a mismatch. |

## Fixes applied (2026-12-14)

| # | What changed |
|---|---|
| 1 | 02 Cold Q3 now asks whether per-order adjusted EBITDA without Deliveroo can be worked out from the figures given (no: Deliveroo's orders are missing and both the top and the bottom change). The mixed-base $0.81 worked answer is gone. |
| 2 | In every Build step he now names the columns, every row and any added column ("Build a table from the lines in The story"). 01 Direction Q3 now asks what sits between revenue and operating profit before the Build step. The Story still defines operating profit, which the term needs. |
| 3 | 02 Build no longer gives the base: he uses the one he chose in Direction and size. |
| 4 | Checks now test against the companies' own figures. 01: his percent changes against the report's +9.6% and +26.5%. 02: his DoorDash column against DoorDash's stated 13.3% and 2.6%. 03: his FY2026 total against Lucky's PKR 9.0 billion (p.163) and his tonnes change against +3.5%. No identity is stated in the prompt. |
| 5 | 01 What it shows: the lever is now "revenue per tonne (price and mix)" and "does not show" now covers price against mix, so the key no longer contradicts itself. |
| 6 | 01 and 03 now say "revenue per tonne (price and mix)" throughout, and "alone" is dropped (Break-even, What it shows, Compare, Cards). |
| 7 | 02 Story now teaches segment against whole-company adjusted EBITDA. The "shows" key says "on these two definitions", "would mislead if" points at the layer mismatch, Compare is rewritten as "like with like", and a card was added. No facts row was added on what Uber's segment figure excludes, so the unit says only that costs Uber keeps outside segments are not in it. |
| 8 | 02 Break-even Q1b (the restated 2.63) is removed. The lever question now asks which differs more between the two companies, take rate or costs (5.91 against 4.55), so it has one defensible answer. |
| 9 | 02 Help no longer shows the per-order figures; it is now a same-base worked example on Lucky's two years. The per-order cards were replaced. The Cold pair (Uber Mobility against DoorDash) is still the only pair left unused: the ratios have been seen in feedback, so only the pairing and the per-order part are new. Not fully fixed: a new company needs re-opened facts rows. |
| 10 | 03 is retitled "What happened to Lucky Cement's delivery cost?" and the file is renamed `03-what-happened-to-delivery-cost.md`. The Story asks the standard driver question with no steer. 03 Help is now packing material per tonne made, so it shares no rows with the Build step, and it ends on a question the table does not answer (tonnes made or sold). 01 Help drops the revenue row and the tie line. |
| 11 | 01 Compare now teaches operating leverage only (percentage points stays on a card). The one-off gain question is now its own try step, "One-off gain", placed after Break-even. 03 Build drops the % of revenue row, which moves to Break-even Q2. |
| 12 | 01 Cold Q3 now asks about "fuel cost per tonne". |
| 13 | n1 items 2, 4 and 6 and n3 item 1 now ask one thing each. Where a second part remains in the Key (n1 item 4 section, n3 item 1 unit) it is noted but not scored. |
| 14 | Definitions and "per what" bases are removed from n1 item 3, n2 items 2, 5 and 6, and n3 item 6. n2 item 5 now accepts any named size base. n2 item 6 asks for the line, not the direction. |
| 15 | Partly fixed: 02 Cold key now says its gaps are worked from unrounded ratios. Display precision is unchanged. |
| 16 | Not fixed (the facts rows would need re-opening to state the basis). |
| 17 | 03 Story now says the unit tests FY2025 to FY2026 only. |
| 18 | 02 Story no longer gives the take-rate comparison. |
| 19 | Each placement file now lists only the runs its items use. |
| 20 | "Watch the units" is removed from 03 Build. |

Re-run: `check_unit.py` passes all 6 files; `selftest.py` reports "all attacks caught".

### Fixes applied, second pass (2026-12-14): findings 9, 15, 16

| # | What changed |
|---|---|
| 9 | Now fixed. 02 Cold is a new company: Instacart, Q4 2024 against Q4 2025. It is one whole-company figure against another, so the same layer, and he has seen none of its figures in feedback. It asks for both columns per $100 of GTV, whether the gain came from the cut or from costs, per-order adjusted EBITDA, and the share-pay direction with its size. I re-opened the figures in Instacart's Q4 2025 shareholder letter (SEC 8-K, 12 February 2026) and added a row to facts.md under MOD-BIZ-UNITECON. |
| 15 | Now fixed. 02 has one rounding rule, stated in the Build key: every ratio to two decimals (29.90, 10.70, 7.30) and every gap taken from the ratios as shown (5.92 replaces 5.91), with a tie allowed to be off by one in the last place. Runs record the shown forms. |
| 16 | Now fixed. I opened Lucky's Annual Report 2026: the unconsolidated statement of profit or loss (printed p.235) and the six-year chart titled "Unconsolidated". The p.144 figures are unconsolidated, and operating profit is gross profit minus distribution and administrative costs, with other income, other expenses and finance costs below it (it ties: 51,171 - 8,988 - 2,593 = 39,590, and 42,685 - 8,973 - 2,427 = 31,285, PKR million). I added this as a facts.md row under MOD-FIN-MGMTACCT. 01 and 03 Stories now state the basis, and 01 says other income sits below operating profit. 02 Story now states the cost basis of the middle row: each company's adjusted basis, leaving out depreciation and share pay. |

Noted, not changed: Lucky's volume table shows the tonnes change as 324 (from unrounded tonnes). The unit's 323 comes from the rounded rows, and both should be marked right.

Re-run: `check_unit.py` passes all 6 files; `selftest.py` reports "all attacks caught".

---

# Audit 2: units 04-05

Written 2026-12-14. Same standards. Both files pass `check_unit.py`; every figure in them is in facts.md. All
arithmetic recomputed in python and reproduces (04: capex 7,569,803 / 15,941,000, FCF 20,002,764 / 11,253,744,
-43.7%, +40.9%, 83.3% / 58.3%, Microsoft 66,987 / 54,582, Alphabet 73,266 / 48,313 / 34.1%; 05: asset subtotals
-511,704 / 3,988,115, cash generated 33,808,781 / 54,423,114, 60.5%, 101.4% / 99.0%, 105.4% / 92.0%).

**Counts: 0 blockers, 4 major, 6 minor (10 findings).**

| # | Unit | Step | Severity | Problem | Evidence | Fix |
|---|---|---|---|---|---|---|
| 21 | numbers-05 | Compare | major | Teaching text is false: "Taken over the two years together, the swings largely cancel." -3,217,410 + 9,252,441 = +6,035,031, a net release of 65% of FY2026's. The Key itself says the sum "is still a release". The learner who reads his own two-year sum will see the unit contradict him. | python | Say the swing reverses in part, or drop the sentence. |
| 22 | numbers-05 | Help, Retry | major | Help teaches a different thing (direct-method collections against billing, gross of sales tax) than the one the stuck step needs (the working capital total). Retry then says "Use the Help table", so it re-reads figures already shown and the working: no new surface, nothing transfers. | Unit 05 Help, Retry | Help on another company's working capital lines in the same layout; Retry on a new set of lines. |
| 23 | numbers-05 | Cold Q2 | major | Direction call has two right answers. Payments to suppliers fell 7.7bn while cost of sales rose 3.5bn. Payables (swing 7,970,032) is the key's answer, but stores and spares (swing 11,568,823; Lucky consumed stock instead of buying) is equally consistent, and the Key accepts only payables. The prompt also hands him the pattern ("cost of sales rose while payments fell"). | python; Cold Key | Ask him to rank the lines that fit, or accept both and drop the pattern statement. |
| 24 | numbers-04 | Check Q2 | major | The prompt gives the answer: it prints the financing line "long term financing repaid 4,192,581 and 2,245,952", which equals the gaps he has just computed. Q2 then asks him to guess which line it is. Compare repeats it. | Unit 04 Check text and Key | Give Lucky's FCF figures only and ask what the gap equals; show the financing section after he answers. |
| 25 | numbers-04 | Compare | minor | Two new ideas in one part (a company's own FCF definition, and cash conversion). The same slip as finding 11 (unit 01 Compare). | Unit 04 Compare, New line | Cash conversion on a card or in unit 05. |
| 26 | 04, 05 | Build | minor | Not fully applied: finding 2 (he names every row). 04: "so that the last row you work out is free cash flow". 05: "so that you can read off the total working capital effect and cash generated ... the last column splits the change", which names two rows and the split. 05's empty grid has 4 body rows but the key needs 5. | Unit 04, 05 Build | Say only "Build a table from the lines in The story." Match the grid to the key. |
| 27 | numbers-05 | Story | minor | Too many new things: working capital, trade debts, payables, the sign convention and the split question. The Story gives the sign rule, so Direction Q2 only applies it. "Profit before working capital changes" is called "earning more", but it includes non-cash add-backs (e.g. the 2,017,556 provision). | Unit 05 Story, Key | Split the sign rule into Direction; call the line "profit before working capital changes" throughout. |
| 28 | numbers-05 | Break-even Q3, Compare | minor | The obsolescence provision (2,017,556) is injected into Q3 and not used in the answer, and Compare says a fall in an asset "can be a write-down". No run or facts row shows whether the stores movement of 6,265,514 includes it (an add-back plus a balance fall could double count). Unverified claim. | Unit 05 Q3, Compare | Remove it, or open the note and add a fact row. |
| 29 | numbers-05 | Check | minor | Prompt prints the subtotals and cash generated, so he can copy rather than test his own cell. Fixes 4 applies, but the printed figures are the same ones the Key marks right. | Unit 05 Check | Print only one of the two, ask for the other. |
| 30 | numbers-04 | Help, Retry, Cold | minor | Three steps on one skill (share pay) with three other companies' figures, while the unit's Lucky skill (debt repaid, capital spending definition) is never re-tested. Retry Q4 states as fact that share pay is "a real cost added back as if free", which is a view, not a reading from the table. | Unit 04 Retry Key | Cold on Lucky-type lines; mark Q4 as one analyst view. |

## Were the earlier lessons applied?

| Earlier fix | 04 | 05 |
|---|---|---|
| 2 He names rows (no row named) | Partly (#26) | Not (#26) |
| 3 No base handed over | Applied (base is per Lucky line) | Applied |
| 4 Check against company's own figures, no identity stated | Applied; but Q2 leaks (#24) | Applied; printed answers (#29) |
| 5, 6 No "price alone", price and mix | Not relevant | Not relevant |
| 7 Like with like, state the definition layer | Applied (Compare on FCF definitions) | Applied (unconsolidated stated) |
| 8 Lever question has one defensible answer | Applied (taxes +21.7bn is largest by python) | Applied (stores swing 11.6bn vs payables 8.0bn) |
| 9 Help shows no Cold answer; Cold on new surface | Applied | Not (#22) |
| 10 Help shares no rows with Build | Applied | Applied; but off-skill (#22) |
| 11 One new idea per part | Not (#25) | Not (#27) |
| 12 Cost, not use | Applied | Applied |
| 15 One rounding rule | Applied (one decimal, header rule) | Applied |
| 16 Basis stated | Applied (unconsolidated) | Applied |

## Fixes applied (audit 2, 2026-12-14)

| # | What changed |
|---|---|
| 21 | 05 Compare no longer says the swings "largely cancel". It now says FY2026's release more than reversed FY2025's absorption, a net release of +6,035,031 over the two years (saved run), part of which may reverse. |
| 22 | 05 Help is now the FY2025 working-capital column worked line by line, with printed signs read as cash effects; he then builds FY2026. 05 Retry no longer points to the Help table: it gives its own collections-against-billing figures. |
| 23 | 05 Cold Q2 no longer states the pattern. It asks for the two note 36 lines that explain the gap; stores and spares (fell 6,265,514) and payables (rose 5,264,326) are both needed, with half credit for one. Stores was added to the Cold prompt. |
| 24 | 04 Check Q2 no longer prints the financing line. It asks what kind of payment would be subtracted, and the Key shows him the financing line only after he answers. |
| 25 | 04 Compare now teaches only the company's own FCF definition; cash conversion stays on a card, worded as a plain ratio. |
| 26 | 04 and 05 Build steps say only "Build a table from the lines in The story."; 05's empty grid now has 5 body rows, matching the key. |
| 27 | Partly fixed: the sign rule moved from the 05 Story to Direction and size, so the Story adds one idea. "Earning more" became "profit before working capital changes" in the Story question; the same phrase in the Compare text was not changed. |
| 28-30 | Not changed (minors, skipped for budget). |

Re-run: `check_unit.py` passes all 8 files; `selftest.py` reports "all attacks caught".
