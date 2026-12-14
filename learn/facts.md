# Fact sheet: prices, tokens, limits

**Fetched 2026-09-24** from the providers' official pages. Every unit that mentions a price or token rate
takes it from here, never from memory. Prices change: refresh this sheet before relying on it after
2026-12-31 (Gemini's listed prices change on 2027-01-01).

Sources:
- Anthropic: https://platform.claude.com/docs/en/about-claude/pricing (read in full)
- OpenAI: https://developers.openai.com/api/docs/pricing (gpt-6 rows checked on the raw page)
- Google: https://ai.google.dev/gemini-api/docs/pricing (Gemini 3.5 rows checked on the raw page)

Rows marked unverified are never used as evidence by learn/check_unit.py.

## Prices per million tokens (standard tier, USD)

| Provider | Model | Input | Cached input (read) | Output | Checked |
|---|---|---|---|---|---|
| Anthropic | Claude Fable 5.1 | 10.00 | 0.25 | 50.00 | 2026-09-24, official page read in full |
| Anthropic | Claude Opus 5.5 | 4.00 | 0.20 | 20.00 | 2026-09-24, official page read in full |
| Anthropic | Claude Opus 5 | 5.00 | 0.50 | 25.00 | 2026-09-24, official page read in full |
| Anthropic | Claude Sonnet 5 | 2.00 | 0.20 | 10.00 | 2026-09-24, official page read in full |
| Anthropic | Claude Sonnet 4.6 | 3.00 | 0.30 | 15.00 | 2026-09-24, official page read in full |
| Anthropic | Claude Haiku 4.5 | 1.00 | 0.10 | 5.00 | 2026-09-24, official page read in full |
| OpenAI | gpt-6-astra | 10.00 | 1.00 | 50.00 | 2026-09-24, raw page |
| OpenAI | gpt-6-sol | 2.00 | 0.20 | 10.00 | 2026-09-24, raw page |
| OpenAI | gpt-6-luna | 0.10 | 0.01 | 0.50 | 2026-09-24, raw page |
| OpenAI | gpt-5-mini | 0.25 | 0.025 | 2.00 | unverified: not found on the raw page |
| OpenAI | gpt-5-nano | 0.05 | 0.005 | 0.40 | unverified: not found on the raw page |
| Google | Gemini 3.5 Flash | 1.50 | 0.15 | 9.00 | 2026-09-24, raw page |
| Google | Gemini 3.5 Flash-Lite | 0.30 | n/a | 2.50 | 2026-09-24, raw page |
| Google | Gemini 3.8 Flash (price until 2026-12-31) | 0.75 | 0.075 | 3.75 | unverified: promotional price not found on the raw page |

Notes, Anthropic (quoted from the page):
- Sonnet 5's $2/$10 was introductory pricing and "is now the standard price"; the planned rise to $3/$15 "will not occur".
- Cache writes cost more than normal input: 1.25x base for a 5-minute cache, 2x for a 1-hour cache. Cache reads
  cost 0.1x base (0.05x on Opus 5.5, 0.025x on Fable 5.1). "Caching pays off after one cache read for the
  5-minute duration."
- Batch API: 50% off input and output, for all three providers.
- Claude 4.6 and later: the full 1M-token context window at standard pricing (a 900k-token request is billed
  at the same per-token rate as a 9k-token request).
- US-only inference (`inference_geo: "us"`): 1.1x on all token prices.

## Tokens

- Anthropic's rule of thumb: "1 token is approximately 4 characters or 0.75 words in English. The exact count
  varies by language and content type."
- **But** Claude 4.7 and later (including Sonnet 5, Opus 5 and 5.5) "use a newer tokenizer ... This tokenizer
  produces approximately 30% more tokens for the same text." Sonnet 4.6 and earlier use the older one. So the
  4-characters rule overstates characters per token for the newest Claude models.
- Claude's tokenizer is not public; exact Claude counts come from Anthropic's token-counting endpoint (needs an
  API key). The local demos count with two public tokenizers (OpenAI o200k and Qwen) to show the mechanism.
- Anthropic's page-size estimates for web fetch: a 10 kB web page is about 2,500 tokens; a 100 kB documentation
  page about 25,000; a 500 kB PDF about 125,000.
- Tool use adds a hidden system prompt, for example 354 tokens on Sonnet 5 and 286 on Opus 5 and 5.5, plus the tools' own
  definitions.

## Worked example from the source (Anthropic, Claude Managed Agents)

A one-hour session on Claude Opus 5 with 50,000 input and 15,000 output tokens: input $0.25, output $0.375,
runtime $0.08, total $0.705. With 40,000 of the input tokens read from cache: $0.525.

## Econ: Pakistan (fetched 2026-12-13)

Labels follow the evidence codebook (INTEGRATED-ECON.md section 12): OBSERVED = measured by an official statistics
agency; REPORTED = an entity's statement about itself; FORECAST = a stated expectation. Each line: the figure, its
own date, the source opened, the label. Refresh before relying on it after the next SBP decision or PBS release.

| Figure | Value | As of | Label | Source (opened 2026-12-13) |
|---|---|---|---|---|
| SBP policy rate | 12.00% a year (raised by 50 basis points from 11.5%) | in effect from 27 October 2026 (MPC decision of 26 October 2026) | REPORTED | SBP Monetary Policy Statement, 26 October 2026: https://www.sbp.org.pk/assets/document/publications/MPS-Oct-2026-Eng.pdf ; rate also shown on https://www.sbp.org.pk/ (archived copy of 9 December 2026: https://web.archive.org/web/20261209175556/https://www.sbp.org.pk/) |
| SBP inflation target | 5 to 7% a year, medium term | stated 26 October 2026 | REPORTED | same Monetary Policy Statement |
| Pakistan CPI inflation, national, year on year | 9.7% (October 2026: 9.6%; November 2025: 6.1%) | November 2026 (released 1 December 2026) | OBSERVED | PBS Monthly Review on Price Indices, November 2026: https://www.pbs.gov.pk/wp-content/uploads/2020/07/Monthly-Review-November2026.pdf |
| Pakistan CPI inflation, national, month on month | 0.5% | November 2026 | OBSERVED | same PBS review |
| PKR per USD, SBP M2M revaluation rate | 276.3014 (weighted average interbank: bid 275.9921, offer 276.449) | 9 December 2026 | OBSERVED | SBP home page, archived 9 December 2026 (link above); a rising number means the rupee fell |
| SBP liquid foreign exchange reserves (level) | USD 21,605.8 million (banks' reserves 5,131.4; total 26,737.2) | 27 November 2026 | REPORTED | SBP home page, archived 9 December 2026 (link above) |
| SBP reserves (outlook) | "expected to increase SBP's FX reserves beyond the current level" (current level stated as about USD 21.5 billion, 3 months of import cover) | statement of 26 October 2026 | FORECAST | SBP Monetary Policy Statement, 26 October 2026 |
| Real GDP growth, FY27 | 3.5 to 4.5% | statement of 26 October 2026 | FORECAST | SBP Monetary Policy Statement, 26 October 2026 |

Units used in every econ unit (definitions, not data): 1 lakh = 100,000; 1 crore = 100 lakh = 10,000,000;
1 million = 1,000 thousand; 1 billion = 1,000 million; 1 percentage point = 100 basis points.

## DB figures re-opened

Figures from econ database records (`Econ_Commercial_Intelligence_DB`) whose record is not yet `verified`. A unit
may use a number from such a record only if it is listed here and the unit names the record in its `records:`
header (learn/check_unit.py). Each row was re-opened in its primary source on the date given; the DB record is
cited, the source is what was opened.

| Record | Figure | Value | Label | Source opened | As of | Re-opened |
|---|---|---|---|---|---|---|
| MOD-FIN-MGMTACCT | Lucky Cement, unconsolidated distribution costs (note 29, printed p.266), PKR thousand: logistics and other distribution related charges; loading and others; total | FY2026: 4,372,239; 2,822,198; 8,987,914. FY2025: 4,104,919; 3,366,184; 8,972,815 | REPORTED | Lucky Cement Annual Report 2026, printed p.266, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-13 |
| MOD-FIN-MGMTACCT | Lucky Cement sales volume (printed p.144), thousand tonnes: cement and clinker sold; local cement; exports bagged; exports loose; exports clinker; total exports | FY2026: 9,613; 6,517; 1,102; 110; 1,884; 3,096. FY2025: 9,290; 5,918; 1,225; none; 2,147; 3,372. Changes: +3.5%; +10.1%; -10.0%; -12.2%; -8.2% | REPORTED | Lucky Cement Annual Report 2026, p.144, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-13 |
| MOD-FIN-MGMTACCT | Lucky Cement production (printed p.143), thousand tonnes: clinker; cement | FY2026: 8,759; 7,755. FY2025: 7,876; 7,163 (+11.2%; +8.3%) | REPORTED | Lucky Cement Annual Report 2026, p.143, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-13 |
| MOD-FIN-MGMTACCT | Lucky Cement cost of sales lines (note 28, printed p.265), PKR thousand: fuel and power; packing material consumed; work-in-process opening and closing | FY2026: 55,025,764; 5,822,269; WIP 2,604,906 to 2,854,460. FY2025: 49,944,354; 5,238,476; WIP 6,665,615 to 2,604,906 | REPORTED | Lucky Cement Annual Report 2026, p.265, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-13 |
| MOD-FIN-MGMTACCT | Lucky Cement financial summary (printed p.144), PKR million: net revenue; operating profit; gross profit as % of net revenue (the table's change column for that row reads 9.3%) | FY2026: 136,527; 39,589; 37.5%. FY2025: 124,512; 31,285; 34.3%. Changes: +9.6%; +26.5% | REPORTED | Lucky Cement Annual Report 2026, p.144, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-13 |
| MOD-FIN-MGMTACCT | Lucky Cement's own reading of distribution cost (six-year analysis, printed p.163) | PKR 4.9 billion in FY2021 to PKR 9.0 billion in FY2026; as a percentage of sales from 7.7% to 6.6% | REPORTED | Lucky Cement Annual Report 2026, p.163, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | FY2021 to FY2026 | 2026-12-13 |
| MOD-BIZ-UNITECON | DoorDash, quarter to 31 December 2025: total orders (million); Marketplace GOV ($ million); revenue ($ million); net revenue margin; adjusted EBITDA ($ million); adjusted EBITDA as % of Marketplace GOV | 903; 29,683; 3,955; 13.3%; 780; 2.6% | REPORTED | DoorDash Q4 2025 press release, SEC Form 8-K exhibit 99.1, https://www.sec.gov/Archives/edgar/data/1792789/000179278926000012/prodq4dashex991-pressrelea.htm | 31 December 2025 | 2026-12-13 |
| MOD-BIZ-UNITECON | DoorDash: Deliveroo joined on 2 October 2025; its Q4 2025 contribution to adjusted EBITDA "slightly exceeded" the expectation of $45 million; adjusted EBITDA excludes stock-based compensation | Deliveroo from 2 October 2025; $45 million | REPORTED | DoorDash Q4 2025 press release, https://www.sec.gov/Archives/edgar/data/1792789/000179278926000012/prodq4dashex991-pressrelea.htm | 31 December 2025 | 2026-12-13 |
| MOD-BIZ-UNITECON | Uber, quarter to 31 December 2025, $ million: Mobility gross bookings, revenue, segment adjusted EBITDA; Delivery gross bookings, revenue, segment adjusted EBITDA | Mobility 27,442; 8,204; 2,203. Delivery 25,431; 4,892; 1,015 | REPORTED | Uber Q4 2025 press release, SEC Form 8-K exhibit 99.1, https://www.sec.gov/Archives/edgar/data/1543151/000154315126000011/uberq425earningspressrelea.htm | 31 December 2025 | 2026-12-13 |
| MOD-FIN-STATEMENTS | Microsoft, year to 30 June 2026, $ million: share-based compensation (cash flow add-back); net cash from operations; additions to property and equipment; net income; income tax; income before tax; common stock repurchased | 12,405; 182,935; 115,948; 133,749; 32,185; 165,934; 22,271 | REPORTED | Microsoft 10-K FY2026 (accession 0001193125-26-323660) via SEC XBRL API, https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json | 30 June 2026 | 2026-12-13 |
| COMPANY-NVIDIA-001 | NVIDIA, year to 25 January 2026, $ million: stock-based compensation (cash flow); net cash from operations; purchases of property and equipment and intangibles; common stock repurchased | 6,386; 102,718; 6,042; 40,086 | REPORTED | NVIDIA 10-K FY2026 (accession 0001045810-26-000021) via SEC XBRL API, https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json | 25 January 2026 | 2026-12-13 |
| COMPANY-ALPHABET-001 | Alphabet, year to 31 December 2025, $ million: stock-based compensation (cash flow); net cash from operations; purchases of property and equipment; common stock repurchased | 24,953; 164,713; 91,447; 45,709 | REPORTED | Alphabet 10-K FY2025 (accession 0001652044-26-000018) via SEC XBRL API, https://data.sec.gov/api/xbrl/companyfacts/CIK0001652044.json | 31 December 2025 | 2026-12-13 |
| MOD-BIZ-UNITECON | Instacart (Maplebear Inc.), quarters to 31 December 2024 and 31 December 2025, $ million: GTV; orders (million); total revenue; adjusted EBITDA (whole company; excludes stock-based compensation, among other items); stock-based compensation expense (cash flow) | Q4 2025: 9,852; 89.5; 992; 303; 99. Q4 2024: 8,645; 77.5; 883; 252; 86 | REPORTED | Instacart Q4 2025 shareholder letter, SEC Form 8-K of 12 February 2026 (accession 0001579091-26-000006), https://www.sec.gov/Archives/edgar/data/1579091/000157909126000006/cartfourthquarter2025sha.htm | 31 December 2025 | 2026-12-14 |
| MOD-FIN-MGMTACCT | Lucky Cement unconsolidated statement of profit or loss (printed p.235), PKR thousand: net revenue; cost of sales; gross profit; distribution costs; administrative expenses. Basis: the p.144 summary figures (net revenue, operating profit) are the same unconsolidated figures (the six-year performance chart is titled "Unconsolidated"); operating profit there is gross profit minus distribution and administrative costs, with finance costs, other expenses and other income below it | FY2026: 136,527,017; 85,356,494; 51,170,523; 8,987,914; 2,593,232. FY2025: 124,511,744; 81,827,060; 42,684,684; 8,972,815; 2,427,249 | REPORTED | Lucky Cement Annual Report 2026, printed p.235, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-14 |
| MOD-FIN-MGMTACCT | Lucky Cement unconsolidated statement of cash flows (printed p.237) and profit after taxation (p.235), PKR thousand: profit after taxation; cash generated from operations; taxes and levy paid; net cash generated from operating activities; addition to property, plant and equipment; long term investment made; long term financing repaid | FY2026: 46,629,367; 54,423,114; 26,213,830; 27,194,744; 15,224,331; 716,669; 2,245,952. FY2025: 33,092,162; 33,808,781; 4,520,421; 27,572,567; 7,086,469; 483,334; 4,192,581 | REPORTED | Lucky Cement Annual Report 2026, printed pp.235 and 237, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-14 |
| MOD-FIN-MGMTACCT | Lucky Cement's own free cash flow table (printed p.169), PKR thousand: net cash provided by operating activities; less capital addition and investments; add net debt issued; FCF total | 2025-26: 27,194,744; 15,941,000; -2,245,952; 9,007,792. 2024-25: 27,572,567; 7,569,803; -4,192,581; 15,810,183 | REPORTED | Lucky Cement Annual Report 2026, printed p.169, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-14 |
| MOD-FIN-MGMTACCT | Lucky Cement unconsolidated note 36, cash generated from operations (printed p.270), PKR thousand: profit before working capital changes; (increase)/decrease in stores and spares, stock-in-trade, trade debts, loans and advances, deposits and prepayments, other receivables; subtotal current assets; trade and other payables; cash generated from operations; provision for obsolescence of spares. Note 36.1 (direct method): collections from customers; payments to suppliers and service providers. Gross revenue (p.235) | FY2026: 45,170,673; 6,265,514; -565,578; -579,475; -508,107; 236,414; -860,653; 3,988,115; 5,264,326; 54,423,114; 2,017,556; collections 190,911,972; payments to suppliers 78,548,774; gross revenue 192,861,184. FY2025: 37,026,191; -5,303,309; 3,730,849; 479,285; -553,846; -198,349; 1,333,666; -511,704; -2,705,706; 33,808,781; none; collections 176,718,597; payments to suppliers 86,261,499; gross revenue 174,302,064. Sign as printed: a positive asset line is a decrease (cash released) | REPORTED | Lucky Cement Annual Report 2026, printed pp.235 and 270, https://assets.lucky-cement.com/AR_2026_de6f00127f.pdf | years to 30 June 2026 and 30 June 2025 | 2026-12-14 |
