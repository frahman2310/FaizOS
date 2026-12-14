id: numbers-03
skill: numbers
shape: first-contact
class: N3 margins, splits and operating leverage
level: 1
title: What happened to Lucky Cement's delivery cost?
scored: Build both columns, Break-even, What it shows
records: MOD-FIN-MGMTACCT
sources: facts.md
runs: runs/numbers-03-bn.json, runs/numbers-03-tpctchk.json, runs/numbers-01-pk25t.json, runs/numbers-01-pk26t.json, runs/numbers-01-dpkt.json, runs/numbers-01-dpk.json, runs/numbers-03-betons.json, runs/numbers-03-d.json, runs/numbers-03-dload.json, runs/numbers-03-dloadt.json, runs/numbers-03-dlog.json, runs/numbers-03-dlogt.json, runs/numbers-03-drest.json, runs/numbers-03-drestt.json, runs/numbers-03-ds.json, runs/numbers-03-dt.json, runs/numbers-03-dtons.json, runs/numbers-03-load25s.json, runs/numbers-03-load25t.json, runs/numbers-03-load26s.json, runs/numbers-03-load26t.json, runs/numbers-03-loadtpct.json, runs/numbers-03-log25t.json, runs/numbers-03-log26t.json, runs/numbers-03-logpct.json, runs/numbers-03-logtpct.json, runs/numbers-03-pct.json, runs/numbers-03-rest25.json, runs/numbers-03-rest25t.json, runs/numbers-03-rest26.json, runs/numbers-03-rest26t.json, runs/numbers-03-rpt25.json, runs/numbers-03-rpt26.json, runs/numbers-03-rptpct.json, runs/numbers-03-s25.json, runs/numbers-03-s26.json, runs/numbers-03-sfall.json, runs/numbers-03-t25.json, runs/numbers-03-t26.json, runs/numbers-03-tpct.json
targets: E11 (both columns), E12 (which way "% of sales" leans), E3 (per what)
week: 2 (second sitting of the week; INTEGRATED-ECON section 7)
built from: business-numbers.md sections 2 and 5; review-econ.md section 3 rows 1 to 5; figures from facts.md "DB figures re-opened" (Lucky Cement Annual Report 2026, notes 29 and p.144, p.163)

## Step: The story

**The story: Lucky Cement's delivery bill**

Lucky Cement's Annual Report 2026 gives its **distribution costs**: what it spends getting cement and clinker from its plants to buyers, such as freight and loading. Note 29 (p.266, unconsolidated: Lucky Cement alone, not its wider group), in thousands of PKR:

- total distribution costs: 8,972,815 for the year to 30 June 2025 (FY2025); 8,987,914 for the year to 30 June 2026 (FY2026)

From the financial summary (p.144, on the same unconsolidated basis): net revenue PKR 124,512 million (FY2025) and PKR 136,527 million (FY2026); cement and clinker sold 9,290 and 9,613 thousand tonnes.

Lucky's own six-year analysis (p.163) reads its distribution cost this way: PKR 4.9 billion in FY2021 to PKR 9.0 billion in FY2026, and "as a percentage of sales" from 7.7% to 6.6%.

This unit looks at the last year of that run only, FY2025 to FY2026. The question: did Lucky get better at delivering cement over that year?

One word first: **cost per tonne** means the cost divided by the tonnes it was spent on, so years with different volumes can be compared.

Write one sentence: what story is Lucky's reading telling, and which driver (price, volume, cost per unit, or capital) does the question touch?

**Your answer.**

### Key
Kind: show
New: distribution costs are the cost of getting cement to buyers; cost per tonne is cost divided by tonnes; a cost as a percent of sales has revenue underneath it
Not scored. Acceptable: Lucky says delivery is a smaller share of sales; the question touches cost per unit (and he may add that sales are underneath the percent). Do not name a driver for him.

## Step: Direction and size

**Direction and size, before any working**

No calculator yet.

1. Total distribution costs, FY2025 to FY2026: **up or down**, and roughly by how much?
2. Distribution cost per tonne sold: **up or down**?
3. Which two states would you compare, and per what?

**Your answer.**

### Key
Kind: try
1 = up, by very little (exact: +15,099 thousand PKR, +0.17%). 2 = down (tonnes rose 3.5% while the total barely moved). 3 = FY2025 and FY2026; per tonne sold. Not scored; count his first-try results.
Two options: 1: up or down? 2: up or down? 3: per tonne, or per PKR of revenue?
Worked answer: 1: 8,972,815 to 8,987,914, up a hair. 2: down: the same money spread over more tonnes. 3: both years, cost per tonne sold.
Stuck order: point at his own two totals first (D1), then the two options, then Help: Build both columns.

## Step: Build both columns

**Build both columns (pen and plain calculator)**

An empty table. You name the columns, every row, and any column you add.

|  |  |  |  |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

Build it from the lines in The story, on the "per what" you chose in Direction and size, so the two years can be compared.

Write the sum next to every cell you work out, with its unit and its "per what".

**Your answer.**

### Key
Kind: scored
Score: 6 parts, each 1: (a) columns FY2025, FY2026, change; (b) rows total distribution cost, tonnes sold, cost per tonne; (c) total +15,099 thousand PKR (+0.17%); (d) tonnes +323 thousand (also mark right the figure one higher in the company's own volume table, which rounds differently); (e) cost per tonne 965.9 and 935.0 PKR per tonne, change -30.9 (-3.2%); (f) units and per what on every number. One column only = set-up error.
Two options: is cost per tonne the cost divided by tonnes, or tonnes divided by cost? Is the change FY2026 minus FY2025, or FY2026 alone?
Worked answer: per tonne 8,972,815 / 9,290 = 965.9 and 8,987,914 / 9,613 = 935.0 PKR per tonne (thousands over thousands); change -30.9 (-3.2%).
Pointer rule: name the row and column of his first mismatch from his own numbers, never the fix.

## Step: Check

**Check**

Predict your score on the table, 0 to 100.

Then check two of your cells against the report, not against your own table:
- Lucky's six-year analysis (p.163) puts FY2026 distribution cost at PKR 9.0 billion. Turn your FY2026 total into PKR billion. Does it match?
- The volume table (p.144) gives tonnes sold as +3.5%. Work out the percent change of your tonnes row. Does it match?

**Your answer.**

### Key
Kind: try
8,987,914 thousand PKR = PKR 8.99 billion, which rounds to 9.0; tonnes 323 / 9,290 = 3.5%. If not, name his first cell that breaks. Record his prediction with engine.py predict.
Two options: is PKR thousand to PKR billion a division by 1,000,000 or by 1,000? Is the percent change divided by the earlier year or the later one?
Worked answer: 8,987,914 / 1,000,000 = 8.99 PKR billion, matching 9.0; 323 / 9,290 = 3.5%, matching the report.

## Step: Break-even

**Break-even: what would make the claim false?**

1. At how many thousands of tonnes sold in FY2026 would distribution cost per tonne have been the same as in FY2025 (the FY2026 total held as reported)?
2. Work out distribution cost as a percent of net revenue in each year (mind the units). By how much did it fall in relative terms, against your cost per tonne?
3. Revenue per tonne (price and mix) went from PKR 13,403 (FY2025) to PKR 14,202 (FY2026). When revenue per tonne rises, does "cost as % of sales" **overstate or understate** how much cheaper delivery got? One line on why.

**Your answer.**

### Key
Kind: scored
Score: 4 parts, each 1: (1) 8,987,914 / 965.9 = 9,306 thousand tonnes (actual 9,613); (2a) 7.21% and 6.58%; (2b) about -8.6% against -3.2%; (3) overstates, because revenue under the percent rose with revenue per tonne; direction without reason = half.
Two options: 1: total divided by the old cost per tonne, or the old total divided by the new tonnes? 3: when revenue per tonne rises, does the bottom of the percent get bigger or smaller?
Worked answer: 1: 8,987,914 / 965.9 = 9,306: below that tonnage the claim would flip. 2: (8,972,815 / 1,000) / 124,512 = 7.21% and (8,987,914 / 1,000) / 136,527 = 6.58%, a relative fall of 8.6% against 3.2% per tonne. 3: overstates: revenue per tonne (price and mix) rose 6.0%, so the percent falls even with delivery cost per tonne unchanged.

## Step: What it shows

**What it shows**

Write three sentences, in your own words:
"This shows ___. It does not show ___. It would mislead if ___."

Then say which measure you would put in a report on delivery efficiency, cost per tonne or % of sales, and the number from your work that tells you.

**Your answer.**

### Key
Kind: scored
Score: 4 parts, each 1, against the key's meaning: shows = delivery cost per tonne fell 3.2%; does not show = why (which lines of the note moved, or a change in the export mix), or cost per kilometre; would mislead if = "% of sales" is read as efficiency when revenue per tonne (price and mix) rose, or if the tonnes mix shifted to cheaper-to-ship buyers; measure = cost per tonne, because % of sales fell 8.6% partly on revenue per tonne. "Makes sense" is not accepted.
Two options: does % of sales have revenue per tonne inside it, or only delivery? Which fell more: % of sales or cost per tonne?
Worked answer: This shows delivery cost per tonne fell 3.2%. It does not show why or per what distance. It would mislead if read as efficiency when revenue per tonne (price and mix) rose 6.0%. Use cost per tonne: the % of sales fell 8.6%, more than twice the real gain.

## Step: Compare

**Compare with Lucky's own reading**

Lucky's report (p.163) reads distribution cost as a percentage of sales, 7.7% (FY2021) to 6.6% (FY2026). Your FY2026 figure, 6.58%, matches its 6.6%, so your set-up matches the company's.

An analyst reading this would split it in two: part of the fall is real (cost per tonne down 3.2%), part is revenue per tonne (price and mix, up 6.0%). A cost shown as a percent of sales always has revenue underneath it, so it leans toward "better" when revenue per tonne rises and "worse" when it falls. The company's reading is not wrong; it answers a different question (how big is delivery next to sales) from the one asked here (is delivery cheaper).

Look back at your own work. Mark the first place your reasoning split from this reading, and write one line on why.

**Your answer.**

### Key
Kind: show
New: a percent of sales leans with revenue per tonne; split a fall into its cost part plus its revenue-per-tonne part
Not scored. Do not blend his words into this reading.

## Step: Close

**Close**

Two lines:
1. Your predicted score from Check, and your actual score.
2. "Next time I see a cost as a percent of sales, I ___."

**Your answer.**

### Key
Kind: close
His own line; record with engine.py close numbers-03. A good line: "work out the cost per unit in both years and check what the price did before calling it efficiency." File any miss into the recall queue with new numbers.

## Help: Build both columns

**Another cost, worked line by line: Lucky's packing material**

Lucky's cost of sales note (p.265), in thousands of PKR: packing material consumed 5,238,476 (FY2025) and 5,822,269 (FY2026). Cement made (p.143), in thousands of tonnes: 7,163 and 7,755.

| Packing material | FY2025 | FY2026 | Change (FY2026 minus FY2025) |
|---|---|---|---|
| cost (thousands of PKR) | 5,238,476 | 5,822,269 | +583,793 |
| cost per tonne of cement made (PKR) | 731.3 | 750.8 | +19.5 |

Why each line: two columns because a change needs both years. Packing is used when cement is made, so its "per what" is tonnes of cement made; thousands of PKR over thousands of tonnes leaves PKR per tonne. The change is the later year minus the earlier one, on every row.

Now your own cost: is delivery spent on tonnes made or on tonnes sold, and why?

**Your answer.**

### Key
Kind: show
New: -
Tonnes sold: delivery happens when cement goes to a buyer. Then send Build both columns again, whole and verbatim.

## Retry

**Retry: the logistics line**

Lucky Cement, note 29, in thousands of PKR: logistics and other distribution related charges 4,104,919 (FY2025) and 4,372,239 (FY2026). Tonnes sold, in thousands: 9,290 and 9,613.

1. Build both columns (you name them): cost, tonnes, cost per tonne, change.
2. Percent change of the total, and of cost per tonne.
3. Does the total's change **overstate or understate** the rise per tonne? One line on why.
4. Units and per what on every number.

**Your answer.**

### Key
Kind: scored
Score: 5 parts, each 1: (1) total +267,320 thousand PKR; per tonne 441.9 to 454.8 PKR, +13.0; (2) +6.5% and +2.9%; (3) overstates, because tonnes rose too; (4) both columns, not one; (5) units and per what. One column only = set-up error.
Worked answer: 4,104,919 / 9,290 = 441.9 and 4,372,239 / 9,613 = 454.8 PKR per tonne, +13.0 (+2.9%); the total rose 6.5%, overstating the per tonne rise.

## Cold

**Cold check (7 days later, AI off): loading and others**

Lucky Cement, note 29, in thousands of PKR: loading and others 3,366,184 (FY2025) and 2,822,198 (FY2026). Tonnes sold, in thousands: 9,290 and 9,613. Net revenue, PKR million: 124,512 and 136,527.

1. Build both columns (you name them): cost, cost per tonne, cost as % of net revenue, change.
2. Which fell more in relative terms, cost per tonne or % of revenue, and why?
3. Units and per what on every number.

**Your answer.**

### Key
Kind: scored
Score: 5 parts, each 1: (1) total -543,986 thousand PKR; (1b) per tonne 362.3 to 293.6 PKR, -68.8 (-19.0%); (1c) % of revenue 2.7% to 2.07%; (2) % of revenue fell more, because revenue rose with price; (3) units and per what. One column only = set-up error.
Worked answer: 3,366,184 / 9,290 = 362.3 and 2,822,198 / 9,613 = 293.6 PKR per tonne (-19.0%); % of revenue 2.7% to 2.07%, a larger relative fall, since revenue grew with price.

## Cards

- Q: Distribution 8,972,815 thousand PKR on 9,290 thousand tonnes. Per tonne? | A: PKR 965.9 per tonne || Q: 8,987,914 thousand PKR on 9,613 thousand tonnes. Per tonne? | A: PKR 935.0 per tonne || Q: 4,372,239 thousand PKR on 9,613 thousand tonnes. Per tonne? | A: PKR 454.8 per tonne
- Q: Revenue per tonne (price and mix) rose 6.0%; a cost as % of sales fell. Does the percent overstate or understate the efficiency gain? | A: overstates (sales grew with revenue per tonne) || Q: Revenue per tonne fell; a cost as % of sales rose. Does the percent overstate or understate the efficiency loss? | A: overstates
- Q: Total cost up 0.17%, tonnes up 323 thousand. Cost per tonne up or down? | A: down (-3.2%) || Q: Logistics total up 6.5%, tonnes up 323 thousand. Per tonne up by more or less than 6.5%? | A: less (+2.9%)
