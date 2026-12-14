id: reasoning-02
skill: reasoning
shape: first-contact
class: ER mechanism M2, a currency fall on an importer
level: 2
title: The rupee's fall and a car assembler that imports its kits
scored: Your chain, Change one fact, What it proves
records: FAIL-PAKSUZUKI-001, EVENT-SBP-TIGHTEN-2021-001, EVENT-SBP-EASE-2024-001
sources: facts.md
targets: E9 (rupees per dollar up = rupee down; percent of what), E12 (sign of each link; what a number proves), E11 (before, after, then the change)
week: 10 (Wednesday sitting; INTEGRATED-ECON section 5)
how: run placement r1 items 4 to 6 first. One step per message. Your call and Your chain are written with the AI off until both are done. The AI says nothing about his call or chain until Check. SBP's 2022 import rule is not mentioned to him before his answer to What it proves.
basis: Pak Suzuki Motor Company (PSMC) figures from its Annual Report 2023 via the verified DB record FAIL-PAKSUZUKI-001 (calendar years, Rs million; year-end rates corrected 2026-12-14 to the report's currency-risk note); rupee and current account from facts.md "DB figures re-opened" (EVENT-SBP-TIGHTEN-2021-001, re-opened 2026-12-14)
built from: econ-reasoning.md sections 2, 4 and 5; FAIL-PAKSUZUKI-001 "What went wrong"; audit-reasoning-judgement.md findings 4, 8 to 11, 17, 19, 27

## Step: The situation

**The situation: the rupee, September 2021 to June 2023**

The exchange rate here is quoted as **rupees per US dollar**: how many rupees one dollar costs.

- Monthly average, rupees per US dollar: 168.55 in September 2021; 286.61 in June 2023 (World Bank, via the DB event record).

The company: **Pak Suzuki Motor Company** (PSMC), Pakistan's largest car maker by volume, with a 55% market share in 2022 by its own annual report. It assembles small cars in Karachi from CKD kits (completely knocked down: the car's parts shipped in boxes), bought largely from Japan and Suzuki suppliers and priced in yen or dollars. It sells cars in rupees through dealers, often against advance bookings paid by customers. Its majority owner is Suzuki Motor Corporation of Japan.

Whose money changes: car buyers, PSMC's shareholders, its parts suppliers, and the banks that pay for its imports.

In your own words: did the rupee get stronger or weaker over these months? Write before, after, and the change in rupees per dollar.

**Your answer.**

### Key
Kind: show
New: rupees per dollar = what one dollar costs in rupees; CKD kit = imported parts in boxes
Not scored. Expected: weaker; 168.55 to 286.61, a rise of 70.0% in rupees per dollar. The 55% market share is the irrelevant number, kept on purpose. If he says "stronger", do not correct here: point at his own line at Check (E9).

## Step: Your call

**Your call (AI off until written)**

For each target pick one option and give a confidence from 0 to 100%. PSMC figures compare calendar 2023 with calendar 2022.

1. PSMC cars made: **more** or **fewer**?
2. PSMC's net exchange loss (the loss booked from changes in exchange rates, Rs million): **larger** or **smaller**?
3. PSMC's profit or loss before tax: **better** or **worse**?
4. Pakistan's current account deficit (roughly: what the country pays abroad for imports and more, minus what it earns abroad), year to June 2023 against the year before: **wider** or **narrower**?

Then one line of reason for the target you are least sure of.

**Your answer.**

### Key
Kind: try
Logged, not scored here (direction is scored with the chain at Check). The AI's reply is only the next step.
Two options: already in the item.
Worked answer: none before Check; the outcomes are released in Check, after his chain is written.

## Step: Your chain

**Your chain (AI off until written)**

For each of your four targets, write the chain as arrows from the rupee's fall to the target, with + or - on every arrow. Use as many arrows as the chain needs.

For each chain also write:
- **one arrow that pushes the other way**;
- **the condition** that decides which side wins: "this holds if ...".

You may ask for any figure before you answer. Nothing will be said about whether an arrow is right until all four chains are written.

**Your answer.**

### Key
Kind: scored
Score: per target, 1 for each link with the right sign, 1 for a valid opposite arrow, 1 for a deciding condition. End direction reported separately. A confident wrong sign = the confident-error rule. Expert chain (record "What went wrong" and "Principle"; the record labels its principle OPINION):
- Cars made: rupee down -> (+) rupee cost per kit -> (+) car prices -> (-) cars bought -> (-) cars made. Opposite: buyers rush to buy before the next price rise, or a car held as a store of value -> (+) bookings. Condition: holds if price rises outrun buyers' incomes and credit.
- Exchange loss: rupee down -> (+) rupee value of yen and dollar debts already owed -> (+) exchange loss. Opposite: smaller debts owed abroad (less bought) -> (-) loss. Condition: holds if PSMC still owes foreign currency when the rupee falls.
- Profit before tax: rupee down -> (+) exchange loss -> (-) profit before tax. Opposite: rupee down -> (+) car prices -> (+) revenue per car. Condition: holds if price rises lag the rupee. Either end direction is accepted with this chain. INFERENCE, two readings of the better outcome: price rises outran the larger exchange loss, or 2022 was a low base (its costs included idle-plant days and delayed clearance of imports under the import curbs); the report does not separate them.
- Current account: rupee down -> (+) rupee price of imports -> (-) imports -> deficit narrower. Opposite: oil and other needs priced in dollars cannot be cut fast -> (+) import bill. Condition: holds if imports respond to price. The sign of the price channel is right, but this outcome cannot separate it from the import rule shown later in What it proves; mark the chain, not the size.
Two options: for each arrow he is stuck on: "does a weaker rupee raise or lower X?"
Worked answer: the four chains above, one at a time, only after two hints; then his one-line explain-back and the Retry within days.
Stuck order: his own Situation line first (D1), then the two options for that arrow, then Help: Your chain.

## Step: Check

**Check: what happened, target by target**

| Target | Before | After | Change |
|---|---|---|---|
| PSMC cars made, calendar year | 126,603 (2022) | 40,618 (2023) | -68%; plant at 27% of capacity in 2023 |
| PSMC net exchange loss, calendar year, Rs million | 3,555 (2022) | 9,035 (2023) | larger |
| PSMC profit (loss) before tax, calendar year, Rs million | loss 3,143 (2022) | profit 29 (2023) | better, "despite exchange loss of Rs 9,035 million" (directors' report) |
| Current account balance, year to June, US$ million | -17,481 (FY22) | -3,275 (FY23) | deficit narrower |

After tax PSMC lost Rs 6,337 million (2022) and Rs 10,070 million (2023). The 2023 tax charge includes writing off a deferred tax asset of Rs 7,345 million: an accounting entry for tax savings it no longer expected to use. Most of the 2023 loss after tax, and of the fall in equity from Rs 19,771 million to Rs 9,818 million, came from that write-off, not from the year's trading.

Now your chain against the record's, link by link: which signs match, which differ, which opposite arrow you did not have.

**If you wrote that the rupee got stronger:**
- *Wrong idea:* a bigger number means a stronger rupee.
- *Why it tempts:* for most figures, up is good.
- *Why it fails:* the number is the price of a dollar in rupees; when the dollar costs more, the rupee buys less.
- *Evidence:* one dollar cost 168.55 rupees in September 2021 and 286.61 in June 2023.

Restate your weakest chain in one or two lines, with the arrow you were missing.

**Your answer.**

### Key
Kind: show
New: an opposite arrow can win (prices against the exchange loss); profit after tax can move for accounting reasons
Not scored. His restatement is required before Change one fact. End directions: fewer, larger, better, narrower. Record every named misconception he picked as its own item.

## Step: Change one fact

**Change one fact**

Suppose PSMC had bought every part from Pakistani suppliers who make it from Pakistani materials, and paid them in rupees. Nothing else changes: the same rupee path and the same policy rate.

1. PSMC's net exchange loss in 2023: **larger**, **smaller** or **about the same** as the real one? One line of reason.
2. PSMC's cars made in 2023 against 2022: **fewer** or **more**? One line naming the channel you rely on.

**Your answer.**

### Key
Kind: scored
Score: 4 parts, each 1: (1a) smaller (close to none); (1b) reason: no debt owed in yen or dollars to re-count; (2) the reason only, 2 marks: either direction is accepted if it names a channel that still works and its condition (fewer: the higher policy rate makes car loans dearer, if many cars are bought on credit; more: rivals that import cannot supply, so buyers switch to PSMC). A direction with no channel = 0.
Two options: (1) is there still a foreign-currency debt to re-count? (2) does the policy rate still reach car buyers, and do rivals still import?
Worked answer: smaller, because the exchange-loss link needs a foreign-currency debt. For cars made no outcome exists for a counterfactual: the answer is marked on the channel he names (INFERENCE).

## Step: What it proves

**What does this number prove?**

PSMC made 126,603 cars in 2022 and 40,618 in 2023.

1. Pick one: this **proves** the rupee's fall cut demand for its cars, or it **does not prove** it.
2. Name one other cause that could explain the fall, and say how it would work.

**Your answer.**

### Key
Kind: scored
Score: 3 parts, each 1: (1) does not prove; (2a) a named other cause that fits the window (the policy rate rising to 22%; or rationed dollars for imports, if he knows of it; or a fall in buyers' incomes); (2b) how it works, with its side: a rate rise works on buyers (demand); rationed import payments work on PSMC's ability to build (supply).
Two options: did anything in the same months limit what PSMC could build, rather than what buyers wanted?
Worked answer: does not prove. After his answer, show the second cause: on 20 May 2022 SBP told banks to get its prior approval before paying for a list of imports that included car kits; banks stopped opening letters of credit, kits sat at port and PSMC's annual report records repeated days when the plant made nothing. The rule was withdrawn from 2 January 2023, but banks were told to put food, energy and export imports first. The 68% fall mixes this supply cut, the rate rise and the rupee; the number alone cannot split them.

## Step: Close

**Close**

Two lines:
1. The weakest link in today's chains, in your words.
2. "Next time the rupee falls, for a company that imports, I ___."

**Your answer.**

### Key
Kind: close
His own lines, unedited; record with engine.py close and this unit's id. A good line 2: "check what it owes in dollars today, not only what it will pay for the next kit, and look for a second cause in the same months." File any wrong sign into the recall queue with a new surface.

## Help: Your chain

**One chain, worked: a family paying a fee in dollars**

A new surface, not one of your targets. Picture a family in Multan with a son at university abroad. His fee is fixed in US dollars; the family earns in rupees. The rupee falls.

Chain from the rupee's fall to the family's other spending:
- rupee down -> (+) rupees needed for the same dollar fee
- rupees for the fee up -> (-) rupees left for everything else
- rupees left down -> (-) the family's other spending

One arrow that pushes the other way: rupee down -> (+) rupee value of the dollars an uncle in Dubai sends home each month -> (+) rupees left.

The condition that decides it: "the first chain wins if the fee is bigger than the dollars the family receives; the second wins if the family earns more in dollars than it pays out."

Notice: what matters is the family's position in dollars, what it owes against what it receives, not the rupee's fall alone.

Now write your four chains the same way.

**Your answer.**

### Key
Kind: show
New: -
Then send Your chain again, whole and verbatim. Do not apply this example to any of his targets.

## Retry

**Retry: when the rupee rose**

During SBP's hold at 22%, the monthly average went from 286.61 rupees per US dollar in June 2023 to 278.28 in May 2024.

1. Did the rupee get **stronger** or **weaker**?
2. By what percent did the number of rupees per dollar change? Show before, after, then the change.
3. For an assembler that still owes a supplier in dollars over those months: exchange **gain** or **loss**? Write the chain with a sign on every arrow, one arrow that pushes the other way, and the condition.

**Your answer.**

### Key
Kind: scored
Score: 5 parts, each 1: (1) stronger; (2) 278.28 / 286.61 - 1 = -2.9%, before and after both shown; (3a) gain; (3b) rupee up -> (-) rupee value of the dollar debt -> (+) exchange gain, signs right; (3c) a valid opposite arrow and condition (cheaper kits invite price cuts -> (-) revenue per car; holds if the debt is still owed when the rupee rises).
Worked answer: stronger; -2.9% in rupees per dollar; a small exchange gain on any dollar debt still owed.

## Cold

**Cold check (7 days later, AI off)**

On 9 December 2026 SBP's exchange-rate figure was 276.3014 rupees per US dollar.

Suppose that by June 2027 the number is 10% higher, and nothing else changes.

1. Rupee **stronger** or **weaker**? By roughly what percent did the rupee's value in dollars change: about 10%, or less than 10%? One line on why.
2. A Pakistani textile mill sells its cloth abroad, priced in dollars, and buys most of its cotton and labour in rupees. The chain from the rupee's move to its profit, a sign on every arrow.
3. One arrow that pushes the other way, and the condition that decides which side wins.

**Your answer.**

### Key
Kind: scored
Score: 6 parts, each 1: (1a) weaker; (1b) less than 10%, because the base changes: the rupee's dollar value falls to 1 / 1.1 of what it was; (2a) rupee down -> (+) rupees earned per dollar of sales; (2b) -> (+) profit (the sign flips against the importer); (3a) opposite: imported inputs (dyes, machinery, energy) priced in dollars cost more, or foreign buyers push for lower dollar prices; (3b) condition: holds if most costs are in rupees and dollar prices hold.
given: 1 - 1 / 1.1 = 0.0909, so the rupee loses about 9.1% of its dollar value while rupees per dollar rise 10%.
Worked answer: weaker, by the amount on the given line, in dollar terms; the exporter's profit rises unless its dollar costs or price cuts outweigh the gain.

## Cards

- Q: Rupees per US dollar go from 168.55 to 286.61. Rupee stronger or weaker? | A: weaker || Q: From 278.28 (May 2024) to 279.63 (March 2026), same monthly-average series? | A: weaker, slightly
- Q: Rupees per dollar rose 70.0%. Did the rupee lose 70.0% of its dollar value? | A: no, 41.2% (1 - 168.55 / 286.61) || Q: Rupees per dollar rose 0.5%, from 278.28 to 279.63. Did the rupee lose more or less than 0.5% of its dollar value? | A: slightly less (the base is bigger)
- Q: An importer's output fell when the rupee fell. What else to check before blaming the rupee? | A: a supply cause in the same window, such as rationed dollars for imports, and the policy rate || Q: A firm owes dollars and the rupee falls. When does the loss appear: when it pays, or at once? | A: at once, when the debt is re-counted in rupees
