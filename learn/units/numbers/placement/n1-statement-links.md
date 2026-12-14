id: numbers-placement-n1
skill: numbers
shape: placement
class: N1 statement links
level: 1
title: Placement check, N1 statement links
scored: Item 1, Item 2, Item 3, Item 4, Item 5, Item 6
records: MOD-FIN-STATEMENTS, COMPANY-NVIDIA-001, COMPANY-ALPHABET-001, MOD-FIN-MGMTACCT
sources: facts.md
runs: runs/numbers-p-pbt.json, runs/numbers-p-fcfnv.json, runs/numbers-p-wip25.json
how: AI off, pen and plain calculator, about 90 seconds an item, one item per message, no hint and no feedback until all six are written; mark afterwards. 5 or 6 right: start N1 at apply with no worked example. 3 or 4: one worked example, then a completion item. 2 or fewer: start at aware (docs/research/econ/structures/business-numbers.md section 2; review-econ.md placement row).
built from: business-numbers.md section 2 (placement) and section 5 (E11, E12); figures from facts.md "DB figures re-opened"

## Step: Item 1

**Placement item 1 of 6 (AI off).** Write only the first line you would write: which lines, and which formula. Do not finish the sum.

Microsoft, year to 30 June 2026 (10-K, $ million): net income 133,749; income tax 32,185.

What is your first line to get Microsoft's income before tax?

**Your answer.**

### Key
Kind: scored
Score: 1 if his first line is income before tax = net income + income tax (133,749 + 32,185); 0 for a subtraction or a blank. No hint in placement.
Two options: none (placement is AI-off; a blank counts wrong).
Worked answer: tax is taken out of income before tax to reach net income, so adding it back gives income before tax: 133,749 + 32,185 = 165,934 ($ million), which matches the 10-K.

## Step: Item 2

**Placement item 2 of 6 (AI off).** Write only the first line you would write.

Microsoft's cash flow statement for the year to 30 June 2026 adds back share-based compensation of $12,405 million when it goes from net income to cash from operations.

What is your first line from net income to cash from operations, using this figure?

**Your answer.**

### Key
Kind: scored
Score: 1 if his line is cash from operations = net income + share-based pay 12,405 (an expense that used no cash) + ...; 0 if he subtracts it or treats it as a cash payment.
Two options: none (placement is AI-off; a blank counts wrong).
Worked answer: share-based pay is an expense in the income statement, so it lowered net income, but it was paid in shares, not cash; so the cash flow statement starts from net income and adds 12,405 back.

## Step: Item 3

**Placement item 3 of 6 (AI off).** Write only the first line you would write.

NVIDIA, year to 25 January 2026 ($ million): net cash from operations 102,718; purchases of property and equipment and intangibles 6,042.

What is your first line for NVIDIA's free cash flow?

**Your answer.**

### Key
Kind: scored
Score: 1 if his first line is free cash flow = net cash from operations - purchases of property and equipment (102,718 - 6,042); 0 if he adds them or starts from net income without the purchases.
Two options: none (placement is AI-off; a blank counts wrong).
Worked answer: free cash flow takes cash from operations and subtracts what was spent on equipment: 102,718 - 6,042 = 96,676 ($ million, one year).

## Step: Item 4

**Placement item 4 of 6 (AI off).** Write only the first line you would write.

Alphabet, year to 31 December 2025: common stock repurchased, $45,709 million (it bought back its own shares).

With which sign does it appear in Alphabet's cash flow statement? Write the line.

**Your answer.**

### Key
Kind: scored
Score: 1 if the sign is minus (cash out, -45,709); the section (financing) is noted for the record but not scored.
Two options: none (placement is AI-off; a blank counts wrong).
Worked answer: buying back shares pays cash to shareholders, so it is a financing outflow: -45,709 in financing; equity on the balance sheet falls by the same amount.

## Step: Item 5

**Placement item 5 of 6 (AI off).** Write only the first line you would write.

Microsoft spent $115,948 million on additions to property and equipment in the year to 30 June 2026.

Which two balance sheet lines move on the day it pays, and in which direction each? First line only.

**Your answer.**

### Key
Kind: scored
Score: 1 if he writes property and equipment up 115,948 and cash down 115,948 (no income statement line on that day); 0 if he puts the whole amount through the income statement as an expense.
Two options: none (placement is AI-off; a blank counts wrong).
Worked answer: paying for equipment swaps one asset for another: property and equipment rises, cash falls by the same 115,948; the income statement only sees it later, a piece at a time, as depreciation.

## Step: Item 6

**Placement item 6 of 6 (AI off).** Write only the first line you would write.

Lucky Cement's work-in-process (cement still being made) was PKR 6,665,615 thousand at the start of the year to 30 June 2025 and PKR 2,604,906 thousand at its end (Annual Report 2026, note 28).

What is your first line for how this change enters the year's cost of sales?

**Your answer.**

### Key
Kind: scored
Score: 1 if his line adds opening minus closing (6,665,615 - 2,604,906) to cost of sales; 0 if he subtracts it or uses one figure only.
Two options: none (placement is AI-off; a blank counts wrong).
Worked answer: cost of sales = opening work-in-process + costs of the year - closing work-in-process; stock that ran down was sold this year, so it adds 6,665,615 - 2,604,906 = 4,060,709 (PKR thousand).
