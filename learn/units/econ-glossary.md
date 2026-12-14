# Econ glossary (terms only)

Prerequisite for the econ units (INTEGRATED-ECON.md, start-weeks table: "glossary"). It defines words. It does
not explain any unit's reasoning and holds no answer to any unit item.

How it is used:
- Show it **after** the placement sets, never during them. Several placement items test these terms
  (percentage points, free cash flow, take rate, the ten labels, and others). The evidence placement sends the
  ten label names with no definitions and no examples; this file has both.
- Order: by first appearance in the econ sequence: numbers placement (n1, n2, n3), numbers-01 to 05 (weeks 1
  to 4), evidence placement, evidence-01 (week 5), numbers-06 (week 5), evidence-02 and numbers-07 (week 6),
  reasoning placement r1, reasoning-01 and 02 (weeks 9, 10), judgement placement j1, judgement-01 (week 11).
- Every figure in an example is in `learn/facts.md`, cited by its row. Where every figure in facts.md for a
  term is itself a unit item, the example shows the set-up and leaves the sum blank ("sum left to you"), or says
  there is none. Money figures keep the unit and period the row gives.
- Sits in `learn/units/` (not in a skill folder), so `check_unit.py` and `selftest.py` do not read it. It is
  not `docs/glossary.md`, the file the checker reads for "Taught" and "Watchlist" words (see the build report).

## Terms, in order of first appearance

### income before tax
Profit after all costs, including interest, but before income tax is taken off.
Example: Al-Abbas Sugar Mills reported profit before tax of Rs 284,614 thousand for the half year to 31 March 2017 (facts.md, Reading-evidence rows, EVID-047).
First appears: numbers placement n1, item 1.

### net income (profit after tax)
What is left of profit once income tax has been taken off. Also called profit after taxation.
Example: Lucky Cement, year to 30 June 2025: profit after taxation PKR 33,092,162 thousand (facts.md, DB figures re-opened, MOD-FIN-MGMTACCT, statement of cash flows and profit after taxation row).
First appears: numbers placement n1, item 1.

### share-based compensation (stock-based compensation)
Pay given to staff in company shares instead of cash. It is a real cost to the owners, but no cash leaves the company when it is recorded.
Example: NVIDIA, year to 25 January 2026: stock-based compensation $6,386 million (facts.md, COMPANY-NVIDIA-001 row).
First appears: numbers placement n1, item 2.

### net cash from operations (operating cash flow)
The cash the business itself brought in during the period from running its business, as the cash flow statement shows it.
Example: NVIDIA, year to 25 January 2026: net cash from operations $102,718 million (facts.md, COMPANY-NVIDIA-001 row).
First appears: numbers placement n1, item 2. Defined in the unit at numbers-04.

### property, plant and equipment (property and equipment)
Land, buildings, machines and vehicles a company owns and uses for years, not to resell.
Example: Lucky Cement paid PKR 15,224,331 thousand for additions to property, plant and equipment in the year to 30 June 2026 (facts.md, MOD-FIN-MGMTACCT, p.237 row).
First appears: numbers placement n1, item 3.

### capital spending
Cash paid for property, plant and equipment, and for other long-lived assets bought to be used for years.
Example: NVIDIA, year to 25 January 2026: purchases of property and equipment and intangibles $6,042 million (facts.md, COMPANY-NVIDIA-001 row).
First appears: numbers placement n1, item 3. Defined in the unit at numbers-04.

### free cash flow
Net cash from operations minus capital spending: the cash left from running the business after paying for the assets it needs.
Example: NVIDIA, year to 25 January 2026: 102,718 - 6,042 = 96,676 ($ million) (facts.md, COMPANY-NVIDIA-001 row).
First appears: numbers placement n1, item 3. Defined in the unit at numbers-04.

### break-even
The size of a change at which the result ends up exactly where it started. Used in the step called Break-even.
Example: NVIDIA's free cash flow above would reach zero if capital spending rose to 102,718, a rise of 96,676 from 6,042 ($ million) (facts.md, COMPANY-NVIDIA-001 row).
First appears: numbers-01 (the step name; the step's own items say what to find). Not defined in any unit.

### share buyback (common stock repurchased)
A company paying cash to buy its own shares back from its shareholders.
Example: Microsoft, year to 30 June 2026: common stock repurchased $22,271 million (facts.md, MOD-FIN-STATEMENTS row).
First appears: numbers placement n1, item 4.

### balance sheet
A list of what a company owns, what it owes and what is left for its owners, on one date.
Example: Lucky Cement's work-in-process stood at PKR 2,604,906 thousand at the end of the year to 30 June 2025, a balance sheet date figure (facts.md, MOD-FIN-MGMTACCT, note 28 row).
First appears: numbers placement n1, item 5.

### work-in-process
Goods that have been started but are not finished: here, cement still being made.
Example: Lucky Cement, note 28: work-in-process PKR 2,604,906 thousand at the end of the year to 30 June 2025 (facts.md, MOD-FIN-MGMTACCT, note 28 row).
First appears: numbers placement n1, item 6.

### cost of sales
The direct cost of making or buying what was sold in the period.
Example: PIA, six months to 30 June 2023: revenue 120.278 and gross profit 11.252 (PKR billion), so cost of sales was 120.278 - 11.252 = 109.026 (facts.md, EVID-036 row).
First appears: numbers placement n1, item 6.

### revenue per order
Revenue divided by the number of orders. The answer is in money per order.
Example: DoorDash, quarter to 31 December 2025: revenue $3,955 million on 903 million orders (facts.md, MOD-BIZ-UNITECON, DoorDash row).
First appears: numbers placement n2, item 1.

### gross bookings, GOV (order value)
The total value of orders placed on an app, as each company defines it. Uber calls it gross bookings; DoorDash calls its version Marketplace GOV (gross order value).
Example: Uber Delivery, quarter to 31 December 2025: gross bookings $25,431 million (facts.md, MOD-BIZ-UNITECON, Uber row).
First appears: numbers placement n2, item 2 (gross bookings), numbers-02 (GOV).

### take rate
Revenue as a share of order value: the part of each order dollar the company keeps as its own revenue.
Example (sum left to you): Uber Delivery, quarter to 31 December 2025: revenue $4,892 million, gross bookings $25,431 million (facts.md, MOD-BIZ-UNITECON, Uber row).
First appears: numbers placement n2, item 2.

### adjusted EBITDA
A profit figure each company defines for itself: earnings before interest, tax, depreciation and amortisation, with some other costs left out. Check what a company leaves out.
Example: DoorDash, quarter to 31 December 2025: adjusted EBITDA $780 million; DoorDash says it excludes stock-based compensation (facts.md, MOD-BIZ-UNITECON, DoorDash row).
First appears: numbers placement n2, item 3. Defined in the unit at numbers-02.

### segment
One part of a company's business that it reports separately, such as Uber's Mobility and Delivery.
Example: Uber, quarter to 31 December 2025: Mobility segment adjusted EBITDA $2,203 million; Delivery $1,015 million (facts.md, MOD-BIZ-UNITECON, Uber row).
First appears: numbers placement n2, item 3.

### net revenue
Sales after sales taxes and discounts are taken off.
Example: Lucky Cement, year to 30 June 2026: net revenue PKR 136,527 million (facts.md, MOD-FIN-MGMTACCT, financial summary row).
First appears: numbers placement n3, item 2. Defined in the unit at numbers-01.

### margin
A profit line as a percent of revenue. Name the line: gross margin, operating margin.
Example: Lucky Cement, year to 30 June 2026: gross profit was 37.5% of net revenue (facts.md, MOD-FIN-MGMTACCT, financial summary row).
First appears: numbers placement n3, item 1. Used without a definition in numbers-01 (Help and Key).

### percentage point
The unit for the gap between two percentages. A move from 6% to 9% is 3 percentage points; 100 basis points make 1 percentage point (facts.md, "Units used in every econ unit").
Example: Pakistan CPI inflation year on year was 9.7% in November 2026 and 6.1% in November 2025 (facts.md, Econ: Pakistan, CPI row), a gap of 3.6 percentage points.
First appears: numbers placement n3, item 1. Used in numbers-01 and numbers-02 before reasoning-01 defines it.

### percent change (relative change)
The change in a figure as a share of the figure it started from. Different from a gap in percentage points.
Example: Infosys revenue $19,277 million (FY2025) to $20,158 million (FY2026), a change of 881, printed as growth of 4.6% (facts.md, EVID-082 row).
First appears: numbers placement n3, item 2. Used in numbers-01 (Check) without a definition.

### revenue per tonne (price and mix)
Revenue divided by tonnes sold. A rise can come from a higher price, or from selling more of the costlier kinds (mix), for example export against local.
Example (sum left to you): Lucky Cement, year to 30 June 2026: net revenue PKR 136,527 million; 9,613 thousand tonnes of cement and clinker sold (facts.md, MOD-FIN-MGMTACCT, financial summary and volume rows).
First appears: numbers placement n3, item 2. "Price and mix" is first used in numbers-01 and never defined.

### operating profit
Net revenue minus the costs of running the business, before interest and tax.
Example: Lucky Cement, year to 30 June 2026: operating profit PKR 39,589 million (facts.md, MOD-FIN-MGMTACCT, financial summary row).
First appears: numbers placement n3, item 5. Defined in the unit at numbers-01.

### operating leverage
The percent change in operating profit divided by the percent change in revenue. Above 1 means profit moved by a larger percent than revenue.
Example: Instacart, quarters to 31 December 2024 and 2025: total revenue $883 million to $992 million (+12.3%); adjusted EBITDA $252 million to $303 million (+20.2%), used here as the profit line; 20.2 / 12.3 = 1.6 (facts.md, MOD-BIZ-UNITECON, Instacart row).
First appears: numbers placement n3, item 5 (without the term); numbers-01 (Compare).

### gross profit
Revenue minus cost of sales.
Example: PIA, six months to 30 June 2023: gross profit PKR 11.252 billion on revenue of PKR 120.278 billion (facts.md, EVID-036 row).
First appears: numbers-01 (Help). Defined again at numbers-06.

### unconsolidated, standalone (and consolidated)
Unconsolidated or standalone: the company alone. Consolidated: the company together with the companies it controls.
Example: Lucky Cement's figures in the econ units are unconsolidated, "Lucky Cement alone, not its wider group" (facts.md, MOD-FIN-MGMTACCT rows).
First appears: numbers-01 (story, explained inline); evidence-02 (standalone against consolidated).

### fiscal year (FY)
The 12 months a company or government uses for its accounts. FY2026 is named for the year it ends in.
Example: Lucky Cement's FY2026 is the year to 30 June 2026; Infosys's FY2026 is the year to 31 March 2026 (facts.md, MOD-FIN-MGMTACCT and EVID-082 rows).
First appears: numbers-01 (story).

### thousand, million, billion, lakh, crore
1 million = 1,000 thousand; 1 billion = 1,000 million; 1 lakh = 100,000; 1 crore = 100 lakh = 10,000,000 (facts.md, "Units used in every econ unit"). PKR statements often print figures in thousands.
Example: Lucky Cement's p.237 figures are in PKR thousand: 15,224,331 thousand is PKR 15.2 billion (facts.md, MOD-FIN-MGMTACCT, p.237 row).
First appears: numbers-01 (story, "PKR million"); lakh and crore in evidence-02 and the evidence placement.

### cost per tonne, per what
A cost divided by the tonnes it was spent on, so years of different volume can be compared. "Per what" is the thing you divided by; every ratio needs it (PKR per tonne, dollars per order).
Example (sum left to you): Lucky Cement distribution costs PKR 8,987,914 thousand in the year to 30 June 2026, over cement and clinker sold of 9,613 thousand tonnes (facts.md, MOD-FIN-MGMTACCT, note 29 and p.144 rows).
First appears: numbers-01 (Retry: "per tonne"). Defined at numbers-03.

### distribution costs
What a company spends getting its product from the plant to the buyer, such as freight and loading.
Example: Lucky Cement: logistics and other distribution related charges PKR 4,372,239 thousand and loading and others PKR 2,822,198 thousand in the year to 30 June 2026 (facts.md, MOD-FIN-MGMTACCT, note 29 row).
First appears: numbers-03 (story, inline).

### percent of sales (a cost as a percent of revenue)
A cost divided by revenue, times 100.
Example (sum left to you): Lucky Cement distribution costs PKR 8,987,914 thousand against net revenue PKR 136,527 million, year to 30 June 2026; mind the thousands and the millions (facts.md, MOD-FIN-MGMTACCT rows).
First appears: numbers-03.

### statement of profit or loss, statement of cash flows
Two of a company's annual statements. The statement of profit or loss lists revenue, costs and profit for the period. The statement of cash flows lists the cash that came in and went out in the period.
Example: Lucky Cement's profit after taxation is printed on p.235 (profit or loss); net cash generated from operating activities of PKR 27,194,744 thousand for the year to 30 June 2026 is printed on p.237 (cash flows) (facts.md, MOD-FIN-MGMTACCT rows).
First appears: numbers placement n1 (named); defined at numbers-04.

### profit after taxation
See net income.
Example: Lucky Cement, year to 30 June 2026: PKR 46,629,367 thousand (facts.md, MOD-FIN-MGMTACCT, p.235 row).
First appears: numbers-04 (story).

### brackets in accounts
In printed accounts, a number in brackets, (131,969), is negative.
Example: Al-Abbas Sugar Mills: difference between profit before tax as reported and as it should have been, (131,969) Rs thousand (facts.md, EVID-047 row).
First appears: numbers-04 (Check); numbers-05 (printed signs).

### working capital
Money tied up in running the business day to day: stock and what customers owe, less what the company owes suppliers and others.
Example: Lucky Cement's note 36 lists stores and spares, stock-in-trade, trade debts and trade and other payables among its working capital lines (facts.md, MOD-FIN-MGMTACCT, note 36 row).
First appears: numbers-05 (story, inline).

### stock-in-trade, stores and spares
Stock-in-trade: goods held to be sold or used in production. Stores and spares: parts and supplies kept for running the plant.
Example: Lucky Cement, note 36, lists both as separate current-asset lines (facts.md, MOD-FIN-MGMTACCT, note 36 row).
First appears: numbers-05 (story).

### trade debts (receivables), trade and other payables
Trade debts: what customers owe the company for goods already delivered. Trade and other payables: what the company owes suppliers and others.
Example: Lucky Cement's note 36 has one line for each (facts.md, MOD-FIN-MGMTACCT, note 36 row).
First appears: numbers-05 (story; the unit's own definition of working capital names both).

### provision
An amount a company sets aside in its accounts for a cost or loss it expects. A provision for obsolescence covers spares that may never be used.
Example: Lucky Cement's note 36 adds back a provision for obsolescence of spares in FY2026 (facts.md, MOD-FIN-MGMTACCT, note 36 row; the figure is in the unit).
First appears: numbers-05 (Break-even).

### direct method (cash flow)
A way of presenting operating cash flow from the cash actually received and paid, such as collections from customers, instead of starting from profit.
Example: Lucky Cement's note 36.1 shows operating cash by the direct method (facts.md, MOD-FIN-MGMTACCT, note 36 row).
First appears: numbers-05 (Retry).

### gross loss, loss before taxation
Gross loss: revenue smaller than cost of sales. Loss before taxation: the loss for the period before any income tax is counted.
Example: PIA, six months to 30 June 2023: loss before taxation PKR 60.715 billion (facts.md, EVID-064 row).
First appears: numbers-06 (story).

### net loss
The loss for the period after income tax is counted, the bottom line. Compare with loss before taxation.
Example: PIA, six months to 30 June 2022: net loss Rs 41,853 million (facts.md, EVID-064 row).
First appears: numbers-06 (Break-even).

### Directors' Report, joint auditors
The Directors' Report is the board's own account of the period, in the company's annual or half-yearly report. Auditors are outside accountants who check the accounts; joint auditors are two firms doing it together.
Example: PIA's Directors' Report for the six months to 30 June 2023 is quoted in facts.md (EVID-035 row).
First appears: numbers-06 (Compare); evidence-01 (audited accounts).

### fiscal deficit
What a government spends in a period minus what it collects, when spending is larger.
Example: Pakistan, July-March FY2026: fiscal deficit Rs. 856.4 billion, 0.7 percent of GDP (facts.md, EVID-056 row).
First appears: numbers-06 (Retry).

### reported growth, constant currency growth, currency effect
Reported growth: growth in the company's published figures. Constant currency growth: this year's revenue at last year's exchange rates against last year's revenue. The currency effect is the difference between the two growth figures.
Example: Infosys, FY2026: reported growth 4.6%; constant currency growth 3.1% (facts.md, EVID-082 row).
First appears: evidence placement e1, item 2 ("constant currency"); defined at numbers-07.

### guidance
A company's own statement of what it expects for a coming period, usually a range.
Example: Infosys guidance for FY27: revenue growth of 1.5%-3.0% in constant currency (facts.md, EVID-080 row).
First appears: evidence placement e1, item 2.

### non-performing advances (NPAs), write-off
Non-performing advances: loans on which borrowers have stopped paying on time. Write-off: taking a loan the bank no longer expects to collect off its books.
Example: ICICI Bank, 30 June 2026: gross NPAs net of write-off 1.42% of gross advances (facts.md, EVID-054 row).
First appears: evidence placement e1, item 3.

### CPI inflation, year on year, month on month
CPI is the consumer price index. CPI inflation is how fast consumer prices rise. Year on year compares a month with the same month a year earlier; month on month with the month before.
Example: Pakistan, November 2026: 9.7% year on year, 0.5% month on month (facts.md, Econ: Pakistan, CPI rows).
First appears: evidence placement e1, item 1. "Core inflation" (without food and energy) is first used at reasoning-01.

### real GDP growth
How fast the value of everything a country produces grew, after taking out price changes. GDP is gross domestic product.
Example: SBP expects real GDP growth for FY27 of 3.5 to 4.5% (facts.md, Econ: Pakistan, GDP row).
First appears: evidence-01 (warm-up).

### the ten evidence labels (the codebook)
Wording from INTEGRATED-ECON.md section 12 (decisions of 2026-12-13 and 2026-12-14). The rule is who is speaking, about whom. One label per claim, no compounds. For FORECAST, ASSUMPTION, CALCULATED, INFERENCE, HYPOTHESIS and OPINION section 12 says "unchanged" and gives no new wording; the lines below for those six are the wording taught in unit evidence-01.

- **OBSERVED**: measured by an official statistics agency. A statistics agency's figure for a year still running is FORECAST; once the year has ended it is OBSERVED. Figures quoted in a ministry's Economic Survey are labelled by the agency that measured them (PBS and SBP statistics OBSERVED).
- **REPORTED**: an entity's statement about itself, including its own unaudited estimates. A ministry's own policy claims are REPORTED.
- **RULING** (new): a regulator, court, auditor or rating agency's finding about another party.
- **ESTIMATE**: a named third party's estimate (unnamed ones become not verified).
- **FORECAST**: a stated expectation about what will happen.
- **ASSUMPTION**: a number taken as given to build something on, such as a target.
- **CALCULATED**: worked out from other figures by a stated formula.
- **INFERENCE**: a conclusion drawn from evidence.
- **HYPOTHESIS**: a proposed cause or mechanism not yet tested.
- **OPINION**: a judgement or characterisation. An authority's allegation that is not yet decided (a complaint, charge sheet or show-cause notice) is OPINION, with the word "allegation" in the note; it becomes RULING only once decided.

Two rules from section 12: the word "estimated" never decides the label; who speaks and when does. A document relaying another party's finding is labelled by whose statement the reader relies on.

Examples (only where facts.md carries a row with that label that is not a unit or placement item):
- OBSERVED: Pakistan CPI inflation 9.7% year on year, November 2026 (facts.md, Econ: Pakistan, CPI row, labelled OBSERVED).
- REPORTED: SBP policy rate 12.00% a year from 27 October 2026 (facts.md, Econ: Pakistan, policy rate row, labelled REPORTED).
- FORECAST: SBP real GDP growth FY27 3.5 to 4.5%, statement of 26 October 2026 (facts.md, Econ: Pakistan, GDP row, labelled FORECAST).
- CALCULATED: CPI 9.7% less 6.1% is 3.6 percentage points, worked from the two OBSERVED figures in the same facts.md row, formula stated.
- RULING, ESTIMATE, ASSUMPTION, INFERENCE, HYPOTHESIS, OPINION: no example given. Every facts.md row carrying one of these labels is an item in a unit or placement set, or has no example at all.
First appears: evidence placement e1 (names only, no definitions); taught at evidence-01 (Who wrote it).

### Pakistani and Indian bodies named in the evidence units
Facts about who they are, not about what any of them says.
- PBS: Pakistan Bureau of Statistics, the government's statistics agency. SBP: State Bank of Pakistan, the central bank. IMF: International Monetary Fund; WEO is its World Economic Outlook. Economic Survey: the Finance Division's yearly account of the economy, published each June with the budget.
- SECP: Securities and Exchange Commission of Pakistan. CCP: Competition Commission of Pakistan. NEPRA: the power regulator. PSX: Pakistan Stock Exchange.
- MoSPI and NSO: India's statistics ministry and its statistics office. SEBI: India's securities regulator. RBI: India's central bank. CCPA: India's Central Consumer Protection Authority.
Example: the policy rate of 12.00% in facts.md is printed in an SBP Monetary Policy Statement (facts.md, Econ: Pakistan, policy rate row).
First appears: evidence placement e1, items 1 to 5; evidence-01 and evidence-02 (Who wrote it).

### lean (better, worse, fair) and proves
Terms of the evidence units: lean is whether a sentence, as written, makes its subject look better or worse than the evidence behind it, or fair. Proves is what the figure shows and what it does not. Each unit teaches them at its first step; no example here.
First appears: evidence-01 (Who wrote it).

### provisional, advance and revised estimate
Words for a year's GDP figure published in rounds: an advance estimate comes while the year is still running; provisional after it ends; revised a year or two later.
Example: Pakistan Economic Survey 2025-26: provisional GDP growth FY2025-26 3.70 percent; FY2025 as revised 3.18 percent (facts.md, EVID-029 row).
First appears: evidence-01 (item 1); evidence-02 (Who wrote it).

### interim order, final order, prima facie, show-cause notice
Interim order: a regulator's order issued before a case is decided. Prima facie: on first view, before the other side has fully answered. Final order: the order that decides the case. Show-cause notice: a regulator's letter asking a party to explain why action should not be taken.
Example: SEBI's final order of 18 September 2025 on two of Hindenburg's allegations is in facts.md (EVID-021 row; also a placement item, so its label is not given here).
First appears: evidence-01 (OPINION wording, show-cause notice); evidence-02 (interim, final, prima facie).

### rights issue
A company offering new shares first to its existing shareholders, to raise money.
Example: Crescent Star Insurance, rights issue circular of 17 December 2015 (facts.md, EVID-061 row).
First appears: evidence-01 (Who wrote it).

### dividend
A payment a company makes to its shareholders out of profit, per share.
Example: OGDC final cash dividend for 2025-26, Rs 6 per share (facts.md, EVID-084 row).
First appears: evidence-01 (warm-up, item 3).

### reserves (foreign exchange reserves)
Foreign currency a country's central bank and banks hold.
Example: SBP liquid foreign exchange reserves USD 21,605.8 million on 27 November 2026 (facts.md, Econ: Pakistan, reserves row).
First appears: evidence-01 (Retry).

### current account
A country's balance on trade in goods and services, and on money sent in and out; a deficit means it paid out more than it received.
Example: none given. Every facts.md current account figure is an input or answer in evidence-01 or reasoning-02.
First appears: evidence-01 (item 4).

### net worth, solvency
Net worth: what a company owns minus what it owes, the owners' share. Solvency: whether it can meet what it owes over time.
Example: IndusInd Bank estimated an adverse impact of about 2.35% of net worth as of December 2024 (facts.md, EVID-044 row).
First appears: evidence-01 (item 5); evidence-02 (item 1).

### listed company
A company whose shares trade on a stock exchange.
Example: Al Shaheer Corporation listed on the PSX on 24 August 2015 (facts.md, EVID-046 row).
First appears: evidence-01 (item 3).

### policy rate
The rate at which banks borrow from the central bank overnight; it steers most other interest rates in the country.
Example: SBP policy rate 12.00% a year, in effect from 27 October 2026 (facts.md, Econ: Pakistan, policy rate row).
First appears: reasoning placement r1, item 1. Defined at reasoning-01.

### basis point
One hundredth of a percentage point: 100 basis points = 1 percentage point.
Example: the SBP rate rise to 12.00% in October 2026 was by 50 basis points from 11.5% (facts.md, Econ: Pakistan, policy rate row).
First appears: reasoning-01 (The situation). Used in facts.md before that.

### CPI core inflation, administered prices
Core inflation: inflation leaving out food and energy. Administered prices: prices the government sets, such as electricity tariffs.
Example: CPI inflation 11.8% and core 14.2% in May 2024 (facts.md, EVENT-SBP-EASE-2024-001 rows).
First appears: reasoning-01 (The situation).

### markup payments, private sector credit, despatches
Markup: interest, in Pakistani usage; federal markup payments are the government's interest bill. Private sector credit: lending by banks to businesses and households. Despatches: tonnes of cement sent out from plants.
Example: private sector credit growth 6.1% (FY24) and 12.2% (FY25) is in facts.md (EVENT-SBP-EASE-2024-001 row; it is a target in reasoning-01, so no further reading is given here).
First appears: reasoning-01 (Your call).

### rupees per US dollar (the exchange rate as quoted here)
How many rupees one US dollar costs. This glossary does not say what a rising or falling number means for the rupee; the reasoning units and placement test that.
Example: the SBP revaluation rate of 9 December 2026 was 276.3014 rupees per US dollar (facts.md, Econ: Pakistan, PKR per USD row).
First appears: reasoning placement r1, item 4.

### CKD kit
Completely knocked down: a car's parts shipped in boxes, to be assembled in the importing country.
Example: none (the unit's figures come from FAIL-PAKSUZUKI-001, not facts.md).
First appears: reasoning-02 (The situation, inline).

### exchange loss (and exchange gain)
A loss (or gain) booked in a company's accounts from a change in exchange rates, usually on money it owes or is owed in a foreign currency. This entry does not say which way a rate move goes; the placement and reasoning-02 test that.
Example: the unit's own figures come from a case record, not facts.md. None given.
First appears: reasoning placement r1, item 6 ("gain or loss").

### deferred tax asset
A tax saving a company expects to use in a later year. Writing it off means it no longer expects to use it.
Example: none (the unit's figures come from FAIL-PAKSUZUKI-001, not facts.md).
First appears: reasoning-02 (Check).

### gross margin, net profit ratio
Gross margin: gross profit as a percent of net revenue. Net profit ratio: profit after tax as a percent of net revenue.
Example: Lucky Cement, year to 30 June 2026: gross profit was 37.5% of net revenue (facts.md, MOD-FIN-MGMTACCT, financial summary row).
First appears: judgement-01 (packet part 1, inline).

### shareholders' equity, shareholders' deficit
Equity: what is left for the owners after all debts: assets minus liabilities. A deficit is when that is negative.
Example: none in facts.md (judgement-01 draws its figures from its case file).
First appears: judgement-01 (packet part 1).

### short-term borrowings, current assets, current liabilities
Short-term borrowings: loans due within a year. Current assets: cash and what should turn into cash within a year. Current liabilities: what is due within a year.
Example: none in facts.md (judgement-01 draws its figures from its case file).
First appears: judgement-01 (packet part 1).

### operating, investing and financing cash flow
The three sections of a cash flow statement: cash from running the business, cash for buying or selling long-lived assets and investments, and cash from or to lenders and owners.
Example: none in facts.md (judgement-01 draws its figures from its case file).
First appears: judgement-01 (packet part 1).

### related party, associated company
A related party is a person or company with a close link to the reporting company, such as an owner or a supplier-shareholder. An associated company is one the reporter has significant influence over.
Example: none in facts.md.
First appears: judgement-01 (packet part 2).

### hedging
Taking a step, such as a contract, that offsets a risk, for example a currency move on money owed.
Example: none in facts.md.
First appears: judgement-01 (Reveal).

### credit rating
A rating agency's grade of how likely a borrower is to repay. VIS and JCR-VIS are Pakistani rating agencies.
Example: none in facts.md.
First appears: judgement-01 (The job).

### going concern, sukuk
Going concern: the assumption a company will keep operating; "significant doubt" on it is an auditor's warning. Sukuk: an Islamic bond.
Example: none in facts.md.
First appears: judgement-01 (Reveal).

## Terms deliberately not defined here

These would give away what a unit or placement asks him to find, or explain a unit's reasoning:
- materiality (numbers-06 Cold: which base the order's 31.68% sits on is the question)
- the direction rules in numbers-05 (what a fall in an asset does to cash), reasoning (what a rate cut or a rupee fall does to anything), and placement j1 (the three legs: market, operations, finance)
- chain, link, opposite arrow, condition, lag, issue tree, reference class, base rate, Brier score, premortem: method words each unit teaches in its own step
- debt repaid, free cash flow definitions that differ between companies (numbers-04 Check and Compare)
