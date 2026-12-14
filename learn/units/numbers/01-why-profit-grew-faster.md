id: numbers-01
skill: numbers
shape: first-contact
class: N3 margins, splits and operating leverage
level: 1
title: Why Lucky Cement's profit grew faster than its sales
scored: Build both columns, Break-even, What it shows
records: MOD-FIN-MGMTACCT
sources: facts.md
runs: runs/numbers-01-rpct.json, runs/numbers-01-opct.json, runs/numbers-01-becost.json, runs/numbers-01-bepct.json, runs/numbers-01-cos25.json, runs/numbers-01-cos26.json, runs/numbers-01-cost25.json, runs/numbers-01-cost26.json, runs/numbers-01-dclk.json, runs/numbers-01-dcos.json, runs/numbers-01-dcost.json, runs/numbers-01-dfu.json, runs/numbers-01-dfut.json, runs/numbers-01-dgp.json, runs/numbers-01-dop.json, runs/numbers-01-dpk.json, runs/numbers-01-dpkt.json, runs/numbers-01-drev.json, runs/numbers-01-fu25t.json, runs/numbers-01-fu26t.json, runs/numbers-01-fupct.json, runs/numbers-01-futpct.json, runs/numbers-01-gp25.json, runs/numbers-01-gp26.json, runs/numbers-01-lev.json, runs/numbers-01-m25.json, runs/numbers-01-m26.json, runs/numbers-01-mpp.json, runs/numbers-01-pctcost.json, runs/numbers-01-pk25t.json, runs/numbers-01-pk26t.json, runs/numbers-01-pkpct.json, runs/numbers-01-pktpct.json, runs/numbers-01-rough.json, runs/numbers-p-gmpp.json, runs/numbers-p-gmrel.json
targets: E11 (before minus after: both columns), E12 (which way a number leans)
week: 1 (Monday sitting; INTEGRATED-ECON section 5)
built from: business-numbers.md sections 2 and 5; review-econ.md section 3 rows 1 to 5 (blank headers, pointer at his own rows, he names what sits between); figures from facts.md "DB figures re-opened" (Lucky Cement Annual Report 2026, p.144)

## Step: The story

**The story: Lucky Cement, two years side by side**

Lucky Cement is one of Pakistan's largest cement makers. Its Annual Report 2026 (p.144, financial summary, unconsolidated: Lucky Cement alone, not its wider group) gives these lines, in PKR million, for the year to 30 June 2025 (FY2025) and the year to 30 June 2026 (FY2026):

- net revenue: 124,512 in FY2025; 136,527 in FY2026
- operating profit: 31,285 in FY2025; 39,589 in FY2026

Two words first:
- **Net revenue** is what Lucky earned from selling cement and clinker in the year, after sales taxes and discounts.
- **Operating profit** is net revenue minus the costs of running the business: making the cement, moving and selling it, and running the offices. It comes before interest and tax; in Lucky's accounts other income and finance costs sit below it.

The same table's change column reads +9.6% for net revenue and +26.5% for operating profit. So profit grew almost three times as fast as sales.

The decision it feeds: suppose you are an analyst deciding whether this jump is something Lucky can repeat next year. You cannot judge that until you know where the extra profit came from.

Your job in this unit: build both years yourself, find what moved, and say what the numbers do and do not show.

Write one sentence: what story is Lucky's table telling, and which driver (price, volume, cost per unit, or capital) does the question "why did profit grow faster than sales?" touch?

**Your answer.**

### Key
Kind: show
New: net revenue is sales after taxes less discounts; operating profit is revenue minus running costs before interest or tax; profit can grow faster than revenue
Not scored. Acceptable: profit grew much faster than sales, and the question touches cost per unit (costs grew slower than revenue), possibly price. Do not name the driver for him; if he writes "makes sense" or no driver, ask for one of the four by name.

## Step: Direction and size

**Direction and size, before any working**

No calculator yet. Answer in rough numbers.

1. Between FY2025 and FY2026, did Lucky's operating profit go up or down, and by roughly how many PKR million? Give a rough figure and the unit.
2. Which two states would you compare to get that change?
3. What sits between net revenue and operating profit? Name it, then say whether it went **up or down** between the two years, and which part of your answer is the shakiest.

**Your answer.**

### Key
Kind: try
1 = up, roughly 8,000 PKR million (exact: 8,304). 2 = FY2025 and FY2026, the same line in each. 3 = the costs of running the business, up (revenue rose by more than profit did, so costs must have risen too). Not scored; count his first-try results.
Two options: 1: up or down? 2: FY2026 alone, or FY2025 and FY2026 side by side? 3: is what sits between costs or another kind of income? Up or down?
Worked answer: 1: profit went from 31,285 to 39,589, up, about 8,000 PKR million. 2: the two years, the same line in each. 3: up: revenue rose by 12,015 while profit rose by 8,304, so 3,711 more went on costs.
Stuck order: point at his own two profit figures first (D1), then the two options, then Help: Build both columns.

## Step: Build both columns

**Build both columns (pen and plain calculator)**

Here is an empty table. You name the columns and the rows; nothing is filled in.

|  |  |  |  |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

Build a table from the lines in The story. You name the columns, every row, and any column you add.

For every cell you work out, write the sum next to it, with its unit and its period.

**Your answer.**

### Key
Kind: scored
Score: 6 parts, each 1: (a) the two state columns named FY2025 and FY2026 and a change column; (b) rows net revenue, running costs, operating profit; (c) costs FY2025 = 124,512 - 31,285 = 93,227; (d) costs FY2026 = 136,527 - 39,589 = 96,938; (e) changes after minus before: revenue +12,015, costs +3,711, operating profit +8,304; (f) unit PKR million on every number. Only one state column filled = set-up error (engine.py setup_error 1), whatever the rest. Right after a pointer = half.
Two options: is the third row revenue minus operating profit, or revenue plus operating profit? Is the change FY2026 minus FY2025, or FY2026 on its own?
Worked answer: columns FY2025, FY2026, change. Net revenue 124,512; 136,527; +12,015. Running costs 93,227; 96,938; +3,711. Operating profit 31,285; 39,589; +8,304 (PKR million, one year each).
Pointer rule: name the row and column of his first mismatch using his own numbers ("your row 3 does not tie to your rows 1 and 2"), never the fix.

## Step: Check

**Check**

Before you see anything: predict your score on the table, 0 to 100.

Then check your table against the report, not against itself. Lucky's change column (p.144) reads +9.6% for net revenue and +26.5% for operating profit. Work out the percent change of each of those rows from your own table. Do yours match? If one does not, which of your cells is off?

**Your answer.**

### Key
Kind: try
Revenue 12,015 / 124,512 = 9.6%; operating profit 8,304 / 31,285 = 26.5%; both match the report. If one does not, name his row and column that breaks, from his own numbers. Record his prediction with engine.py predict.
Two options: is a percent change the change divided by the earlier year, or by the later year?
Worked answer: 12,015 / 124,512 = 9.6% and 8,304 / 31,285 = 26.5%, the same as the report's change column, so his two input rows and their changes are right.

## Step: Break-even

**Break-even: how much room did costs have?**

Keep FY2026 revenue as reported.

1. By how many PKR million could running costs have risen from FY2025 before operating profit fell below its FY2025 level? Give it also as a percent of FY2025 costs.
2. By what percent did costs actually rise?
3. Was Lucky close to that break-even, or far from it?

**Your answer.**

### Key
Kind: scored
Score: 3 parts, each 1: (1) 12,015 PKR million (costs could reach 136,527 - 31,285 = 105,242), 12.9% of FY2025 costs; (2) 4.0% (3,711 / 93,227); (3) far: costs used about a third of the room. Direction without its numbers = half.
Two options: 1: subtract FY2025 profit from FY2026 revenue, or FY2026 profit from FY2026 revenue? 3: is 4.0% near 12.9% or far from it?
Worked answer: 1: profit stays at 31,285 if costs reach 136,527 - 31,285 = 105,242, a rise of 12,015 from 93,227, that is 12.9%. 2: actual rise 3,711, 4.0%. 3: far from it.

## Step: One-off gain

**Which way does it lean?**

Your cost row was worked as revenue minus operating profit.

Suppose Lucky's FY2026 operating profit included a one-off gain. Would Lucky's true running costs then be **higher or lower** than your FY2026 figure? One line on why.

**Your answer.**

### Key
Kind: try
Higher: a one-off gain inflates profit, so revenue minus profit understates the running costs. Not scored; count his first-try result.
Two options: does a one-off gain make profit look bigger or smaller than the running business earns?
Worked answer: higher: the gain sits inside operating profit, so revenue minus that profit is smaller than the real running costs.

## Step: What it shows

**What it shows**

One more line from the same page: Lucky sold 9,290 thousand tonnes of cement and clinker in FY2025 and 9,613 in FY2026 (+3.5%).

Write three sentences, in your own words:
"This shows ___. It does not show ___. It would mislead if ___."

Then name the one lever (revenue per tonne (price and mix), tonnes sold, or cost per tonne) that moved operating profit the most, and the number from your table or this step that tells you.

**Your answer.**

### Key
Kind: scored
Score: 4 parts, each 1, against the key's meaning (his words, not these): shows = costs grew 4.0% while revenue grew 9.6%, so most of the extra revenue reached profit (operating margin 25.1% to 29.0%); does not show = which cost lines moved, or how much of the rise in revenue per tonne is price and how much is mix (local against export); would mislead if = profit held a one-off item, or the price rise reverses next year; lever = revenue per tonne (price and mix), because tonnes rose only 3.5% against revenue's 9.6%. "Makes sense" is not accepted. One follow-up question if a claim goes past the evidence; never rewrite his sentence.
Two options: does the table tell you how many tonnes were sold, or only money? With tonnes up 3.5% and revenue up 9.6%, did most of the revenue rise come from more tonnes or from more revenue per tonne?
Worked answer: This shows Lucky's costs rose 4.0% while revenue rose 9.6%, so its operating margin went from 25.1% to 29.0%. It does not show which costs moved, or how much of the higher revenue per tonne is price and how much is mix. It would mislead if part of the profit was a one-off. Lever: revenue per tonne (price and mix), since tonnes grew only 3.5%.

## Step: Compare

**Compare with the report**

Lucky's own table (p.144) gives the change column: net revenue +9.6%, operating profit +26.5%. One way analysts sum this up is **operating leverage**: the percent change in operating profit divided by the percent change in revenue. Here 26.5 / 9.6 = 2.8, so each 1% of extra revenue came with about 2.8% of extra operating profit. That happens when a large part of costs does not grow with sales.

Now look back at your own work in this unit, from your story sentence to your three sentences. Mark the first place where your reasoning split from this reading, and write one line on why.

**Your answer.**

### Key
Kind: show
New: operating leverage is percent change in profit divided by percent change in revenue
Not scored. If his work matches, he says so and names the step where he was least sure. Do not blend his words into the report's reading.

## Step: Close

**Close**

Two lines:
1. Your predicted score from Check, and your actual score.
2. "Next time I see a profit change, I ___."

**Your answer.**

### Key
Kind: close
His own line; record with engine.py close numbers-01. A good line names both states: "Next time I see a profit change, I put both years side by side and subtract before minus after on every row, costs included." File any miss into the recall queue with new numbers.

## Help: Build both columns

**Another table, worked line by line: Lucky's gross profit**

Same company, a different pair of lines (p.144), with net revenue as in The story: gross profit as a percentage of net revenue was 34.3% in FY2025 and 37.5% in FY2026. Gross profit is revenue minus the cost of making what was sold (cost of sales).

| Line (PKR million) | FY2025 | FY2026 | Change (FY2026 minus FY2025) |
|---|---|---|---|
| gross profit (revenue x margin) | about 42,708 | about 51,198 | +8,490 |
| cost of sales (revenue minus gross profit) | about 81,804 | about 85,329 | +3,525 |

Why each line: the two columns are the two years, because a change needs both states. Gross profit is worked from the margin (124,512 x 34.3%), so it is "about": the margin is rounded. Cost of sales is what sits between revenue and gross profit. The change column is always the later year minus the earlier one, on every row.

Gross profit (revenue x margin) comes first because it is the line given; cost of sales is what sits between revenue and it.

Now go back to your own table: what sits between net revenue and operating profit, and how would you get it for each year?

**Your answer.**

### Key
Kind: show
New: -
Running costs = net revenue minus operating profit, for each year. Then send Build both columns again, whole and verbatim.

## Retry

**Retry: Lucky's packing material**

Lucky Cement, cost of sales note (Annual Report 2026, p.265), in thousands of PKR: packing material consumed 5,238,476 in FY2025 and 5,822,269 in FY2026. Cement made (p.143), in thousands of tonnes: 7,163 in FY2025 and 7,755 in FY2026.

1. Build both columns (name them yourself): packing cost, tonnes of cement, packing cost per tonne, and a change column.
2. By what percent did total packing cost change?
3. By what percent did packing cost per tonne change?
4. Did the total change **overstate or understate** how much dearer packing got per tonne? One line on why.
5. Give every answer with its unit and "per what".

**Your answer.**

### Key
Kind: scored
Score: 5 parts, each 1: (1) both columns with change: +583,793 PKR thousand; per tonne 731.3 and 750.8 PKR, change +19.5 PKR per tonne; (2) +11.1%; (3) +2.7%; (4) overstate, because tonnes also rose; (5) units and per what on every number. One column only = set-up error.
Worked answer: packing 5,238,476 to 5,822,269, +583,793 PKR thousand (+11.1%). Per tonne: 5,238,476 / 7,163 = 731.3 and 5,822,269 / 7,755 = 750.8 PKR per tonne, +19.5 (+2.7%). The total overstates the rise per tonne: most of it came from making more cement.

## Cold

**Cold check (7 days later, AI off): Lucky's fuel and power**

Lucky Cement, cost of sales note (Annual Report 2026, p.265), in thousands of PKR: fuel and power 49,944,354 in FY2025 and 55,025,764 in FY2026. Clinker made (p.143), in thousands of tonnes: 7,876 in FY2025 and 8,759 in FY2026.

1. Build both columns (you name them): fuel and power cost, tonnes of clinker, cost per tonne, change.
2. Did fuel and power cost per tonne go **up or down**, and by how much (PKR per tonne and percent)?
3. A headline says "Lucky's fuel bill up 10.2%". Does it make Lucky's fuel cost per tonne look **better or worse** than it was? One line on why.
4. Give every answer with its unit and "per what".

**Your answer.**

### Key
Kind: scored
Score: 5 parts, each 1: (1) both columns, total change +5,081,410 PKR thousand; (2a) down; (2b) 6,341.3 to 6,282.2, -59.1 PKR per tonne, -0.9%; (3) worse, because the total rose with tonnes (+883 thousand tonnes) while cost per tonne fell; (4) units and per what. One column only = set-up error.
Worked answer: total 49,944,354 to 55,025,764, +5,081,410 PKR thousand (+10.2%). Per tonne of clinker: 6,341.3 to 6,282.2 PKR, -59.1 (-0.9%). The headline makes it look worse: per tonne, fuel got slightly cheaper.

## Cards

- Q: Lucky's operating profit went from 31,285 to 39,589 PKR million. Change? | A: +8,304 PKR million (after minus before) || Q: Lucky's revenue went from 124,512 to 136,527 PKR million. Change? | A: +12,015 PKR million || Q: Packing went from 5,238,476 to 5,822,269 PKR thousand. Change? | A: +583,793 PKR thousand
- Q: A margin goes from 34.3% to 37.5%. Change in percentage points? | A: 3.2 percentage points (9.3% is the relative change) || Q: A margin goes from 25.1% to 29.0%. Change in percentage points? | A: 3.9 percentage points
- Q: Revenue up 9.6%, operating profit up 26.5%. Operating leverage? | A: about 2.8 (26.5 / 9.6) || Q: Fuel and power bill up 10.2%, clinker made up, cost per tonne down 0.9%. Did fuel get dearer per tonne? | A: no, cheaper per tonne; the total grew with tonnes
- Q: Costs worked as revenue minus operating profit; profit holds a one-off gain. Are true costs higher or lower than your figure? | A: higher || Q: Profit holds a one-off loss. Are true costs higher or lower than revenue minus profit? | A: lower
