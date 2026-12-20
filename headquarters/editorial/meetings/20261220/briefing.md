# Editorial Board briefing — EB-20261220

Executor: 21 · proposals NYW 16 / BZA 15 · scores are provisional decision support

## Market intelligence summary
# NYW intelligence, 2026-12-20 (Sunday)

Method: only osc.ny.gov was reliably reachable; comptroller.nyc.gov returned 403, and nyc.gov, ibo.nyc.gov, newyorkfed.org, federalreserve.gov, governor.ny.gov, edc.nyc and cityandstateny.com did not resolve in this session. All items below were opened on osc.ny.gov. Avoided topics from meetings 12/12-12/19 (housing, budget gaps, Wall Street tax, rent freeze, BOJ etc.).

Items (OSC releases)
- 2026-12-11 Utility report "Shock to the System": household electricity use -5% (2015-2024), bills +25%; 1.3M residential customers over 60 days behind, about $1.8B; terminations +86% in 2025. https://www.osc.ny.gov/press/releases/2026/12/dinapoli-new-yorkers-utility-bills-are-growing-despite-using-less-energy
- 2026-11-30 Health premiums: NY family plan $29,752 (2nd highest), single $10,913 (highest); 2016-2025 single +65% vs median earnings +39%. https://www.osc.ny.gov/press/releases/2026/11/dinapoli-new-yorkers-health-insurance-premium-increases-outpace-wages-and-inflation
- 2026-12-14 Municipal audits (Chemung CCRC: 86 claims, $300,956 undocumented). https://www.osc.ny.gov/press/releases/2026/12/state-comptroller-dinapoli-releases-municipal-audits
- 2026-10-22 MTA outlook: bus fare evasion 49% vs 45%; fare/toll cost coverage 34% in 2025. https://www.osc.ny.gov/press/releases/2026/10/dinapoli-mta-financial-outlook-stable-short-run-gaps-loom-costs-rise
- 2026-09-10 Teacher shortage audit: $191M allocated, $118.9M spent. https://www.osc.ny.gov/pr
# BIZ ATLAS intelligence, 2026-12-20 (Sunday)

Caveat: every outbound fetch failed (cruiseindustrynews.com, boj.or.jp, axios.com, stocktwits.com, newsquawk.com and thecerbatgem.com did not resolve). No primary page was opened, so verified_reachable is false everywhere. Figures come from search summaries and must be re-checked against the primary page before production.

- Carnival Q4/FY2026 (Dec 18), now actually reported: adjusted EPS $0.24 vs $0.22 expected; revenue $6.46B vs $6.47B; record FY revenue $27.7B; deposits $7.7B (Q4 record); FY27 adjusted EPS about $2.50 vs $2.56 estimate (one source: $2.57); Q1 2027 about $0.07 vs $0.10; dividend $0.15 to $0.20. https://cruiseindustrynews.com/cruise-news/2026/12/carnival-announces-2026-q4-and-full-year-earnings/
- Cloudflare $8.6B, seven-year AI infrastructure agreement with an unnamed US lab, reported Dec 14-15 (sources differ on date). https://journalarta.com/en/2026/12/15/cloudflare-net-signs-8-6-billion-ai-infrastructure/
- Hut 8 $7

## Selected for production
- **NYW-20261220-01 — Using 5% Less, Paying 25% More: The Shape of New York's Electric Bill** · 72.2/100 · current_news · est. model USD 3.0, paid USD 0
  - QA required fixes: Open the PDF and quote the exact 25% and 5% definitions, base years and whether bills are nominal.; Label every period on screen; state that delivery +71% is for a standard 600 kWh bill.; Attribute causes only as the report states them (aging infrastructure); no added causal claims.
- **NYW-20261220-03 — $29,752 for a Family Plan: Why New York's Health Premiums Outrun Wages** · 68.2/100 · current_news · est. model USD 3.0, paid USD 0
  - QA required fixes: Open the PDF and confirm the worker-contribution claim, or delete it from the thesis.; Show employer and worker shares separately and state that premium excludes deductibles and out-of-pocket cost.; Use a generic mock paystub with labelled illustrative numbers.
- **NYW-20261220-13 — Inflation Was 23.1%: Where Real Household Income Fell and Where It Rose** · 67.2/100 · data_journalism · est. model USD 2.5, paid USD 0
  - QA required fixes: Display margins of error or shade statistically insignificant changes as neutral.; Label ACS 2019-2024 vintage and the deflator used; confirm that the 23.1% is the report's own figure.; No causal explanation for county or borough patterns beyond the report.

## Ranked shortlist
| # | Topic | Brand | Cat | Score | Hard controls |
|---|---|---|---|---|---|
| 1 | Using 5% Less, Paying 25% More: The Shape of New York's Electric Bill | NYW | current_news | 72.2 | — |
| 2 | $29,752 for a Family Plan: Why New York's Health Premiums Outrun Wages | NYW | current_news | 68.2 | — |
| 3 | Inflation Was 23.1%: Where Real Household Income Fell and Where It Ros | NYW | data_journalism | 67.2 | — |
| 4 | Carnival's Year-End Report: Guidance Below Consensus, Shares Up Anyway | BZA | current_news | 60.7 | legal/copyright flag; sensitive topic |
| 5 | From Over 50% to 34%: The Fare Box Pays Less of the Subway Than It Use | NYW | data_journalism | 59.2 | — |
| 6 | Thirty-Two Thousand to Seventy Thousand: A Cinematic Census of Lower M | NYW | experimental | 59.2 | legal/copyright flag; paid spend above daily limit |
| 7 | One in Eight: 1.3 Million Utility Accounts, $1.8 Billion Behind | NYW | data_journalism | 57.4 | sensitive topic |
| 8 | How a Japanese Tender Offer (TOB) Actually Works: Price, Period, Thres | BZA | evergreen | 57.2 | legal/copyright flag |
| 9 | Why Your Marketplace Plan Costs More: Reading New York's Bronze-Tier N | NYW | evergreen | 56.7 | — |
| 10 | Free Cash Flow vs Net Income: Which One Pays the Dividend | BZA | evergreen | 56.0 | — |
| 11 | Half the Bus Riders Don't Pay: 49% Fare Evasion and a $150 Million Que | NYW | current_news | 55.7 | legal/copyright flag; sensitive topic |
| 12 | Why Companies Split in Two: Spin-Offs Explained Through the FedEx Frei | BZA | evergreen | 54.7 | legal/copyright flag |

## Rejected / escalated
- BZA-20261220-01 (escalated): hard controls: legal/copyright flag; sensitive topic
- NYW-20261220-09 (escalated): hard controls: legal/copyright flag; paid spend above daily limit
- NYW-20261220-02 (escalated): hard controls: sensitive topic
- BZA-20261220-08 (escalated): hard controls: legal/copyright flag
- NYW-20261220-05 (escalated): hard controls: legal/copyright flag; sensitive topic
- BZA-20261220-07 (escalated): hard controls: legal/copyright flag
- NYW-20261220-08 (escalated): hard controls: legal/copyright flag
- BZA-20261220-03 (rejected): score 54.0 below 65
- BZA-20261220-10 (rejected): score 54.0 below 65
- BZA-20261220-09 (rejected): score 53.9 below 65
- NYW-20261220-12 (rejected): score 53.7 below 65
- BZA-20261220-05 (rejected): score 52.7 below 65
- NYW-20261220-07 (rejected): score 51.9 below 65
- BZA-20261220-15 (escalated): hard controls: legal/copyright flag
- BZA-20261220-02 (rejected): score 51.0 below 65
- BZA-20261220-12 (rejected): score 48.6 below 65
- BZA-20261220-04 (escalated): hard controls: legal/copyright flag
- NYW-20261220-15 (rejected): score 47.6 below 65
- NYW-20261220-10 (escalated): hard controls: legal/copyright flag; sensitive topic
- NYW-20261220-14 (escalated): hard controls: legal/copyright flag; sensitive topic
- NYW-20261220-16 (rejected): score 44.1 below 65
- BZA-20261220-14 (rejected): score 40.2 below 65
- BZA-20261220-13 (rejected): score 39.4 below 65
- NYW-20261220-11 (escalated): hard controls: legal/copyright flag; sensitive topic
- BZA-20261220-06 (rejected): score 34.9 below 65

## Material disagreements
- NYW-20261220-03: verdicts split bza-eic=pass, cfo=pass, creative-director=pass, growth-director=pass, localization-director=concern, qa-director=pass, research-director=pass, qa-director(debate)=pass
- NYW-20261220-13: verdicts split bza-eic=pass, cfo=pass, creative-director=pass, growth-director=pass, localization-director=pass, qa-director=pass, research-director=pass, qa-director(debate)=concern
- BZA-20261220-01: verdicts split cfo=concern, creative-director=concern, growth-director=pass, localization-director=concern, nyw-eic=concern, qa-director=concern, research-director=concern, qa-director(debate)=concern
- NYW-20261220-09: verdicts split bza-eic=concern, cfo=concern, creative-director=concern, growth-director=pass, localization-director=pass, qa-director=pass, research-director=pass, qa-director(debate)=concern
- BZA-20261220-08: verdicts split cfo=pass, creative-director=pass, growth-director=pass, localization-director=pass, nyw-eic=pass, qa-director=concern, research-director=concern, qa-director(debate)=concern
- NYW-20261220-04: verdicts split bza-eic=concern, cfo=pass, creative-director=pass, growth-director=pass, localization-director=pass, qa-director=concern, research-director=pass, qa-director(debate)=concern
- BZA-20261220-11: verdicts split cfo=pass, creative-director=pass, growth-director=pass, localization-director=pass, nyw-eic=pass, qa-director=concern, research-director=concern, qa-director(debate)=concern
- NYW-20261220-05: verdicts split bza-eic=concern, cfo=concern, creative-director=concern, growth-director=concern, localization-director=concern, qa-director=concern, research-director=pass, qa-director(debate)=concern
- BZA-20261220-07: verdicts split cfo=concern, creative-director=concern, growth-director=pass, localization-director=pass, nyw-eic=pass, qa-director=concern, research-director=concern, qa-director(debate)=concern
- NYW-20261220-08: verdicts split bza-eic=concern, cfo=pass, creative-director=concern, growth-director=pass, localization-director=pass, qa-director=pass, research-director=pass
- BZA-20261220-03: verdicts split cfo=concern, creative-director=concern, growth-director=pass, localization-director=concern, nyw-eic=concern, qa-director=concern, research-director=concern
- BZA-20261220-10: verdicts split cfo=pass, creative-director=pass, growth-director=pass, localization-director=pass, nyw-eic=pass, qa-director=pass, research-director=concern
- BZA-20261220-09: verdicts split cfo=pass, creative-director=pass, growth-director=pass, localization-director=pass, nyw-eic=pass, qa-director=pass, research-director=concern
- NYW-20261220-12: verdicts split bza-eic=concern, cfo=concern, creative-director=concern, growth-director=pass, localization-director=pass, qa-director=concern, research-director=concern
- BZA-20261220-05: verdicts split cfo=concern, creative-director=pass, growth-director=pass, localization-director=concern, nyw-eic=pass, qa-director=concern, research-director=concern

## Editorial risks
- BZA-20261220-01: copyright, localization, repetitive, sensitive, speculative, weak-evidence
- BZA-20261220-07: copyright, repetitive, speculative, weak-evidence
- BZA-20261220-08: legal, localization, repetitive, weak-evidence
- BZA-20261220-11: repetitive, weak-evidence
- NYW-20261220-01: repetitive, weak-evidence
- NYW-20261220-02: localization, repetitive, sensitive, weak-evidence
- NYW-20261220-03: localization, weak-evidence
- NYW-20261220-04: localization, repetitive, speculative
- NYW-20261220-05: copyright, legal, localization, repetitive, sensitive, weak-evidence
- NYW-20261220-06: repetitive, speculative
- NYW-20261220-09: budget, copyright, weak-evidence
- NYW-20261220-13: repetitive, weak-evidence

## Data gaps
- No platform analytics connected (YouTube/X/TikTok/Instagram): audience_demand is inferred from web signals, not measured
- No search-volume API: search demand not quantified
- NYW-20261220-01: low confidence on differentiation
- NYW-20261220-03: low confidence on audience_demand, differentiation
- NYW-20261220-13: low confidence on audience_demand, differentiation
- BZA-20261220-01: low confidence on differentiation, information_value
- NYW-20261220-06: low confidence on audience_demand, differentiation
- NYW-20261220-09: low confidence on audience_demand, differentiation, monetization

## Decisions requiring founder attention
- BZA-20261220-01 'Carnival's Year-End Report: Guidance Below Consensus, Shares Up Anyway': legal/copyright flag; sensitive topic
- NYW-20261220-09 'Thirty-Two Thousand to Seventy Thousand: A Cinematic Census of Lower Manhattan': legal/copyright flag; paid spend above daily limit
- NYW-20261220-02 'One in Eight: 1.3 Million Utility Accounts, $1.8 Billion Behind': sensitive topic
- BZA-20261220-08 'How a Japanese Tender Offer (TOB) Actually Works: Price, Period, Threshold': legal/copyright flag
- NYW-20261220-05 'Half the Bus Riders Don't Pay: 49% Fare Evasion and a $150 Million Question': legal/copyright flag; sensitive topic
- BZA-20261220-07 'Why Companies Split in Two: Spin-Offs Explained Through the FedEx Freight Plan': legal/copyright flag
- NYW-20261220-08 '27,976 Buildings and a Carbon Cap: Can New York City Actually Enforce Local Law 97?': legal/copyright flag
- BZA-20261220-15 'One Filing, Two Languages: A Side-by-Side JA and EN Reading': legal/copyright flag
- BZA-20261220-04 'Hut 8's 18-Year, $7.2 Billion Lease: When a Crypto Miner Becomes a Landlord': legal/copyright flag
- NYW-20261220-10 'The Neighborhood That Grew Jobs While Losing People: Richmond Hill and Ozone Park': legal/copyright flag; sensitive topic
- NYW-20261220-14 '30,650 Farms: How Tariffs, Funding Cuts and Labor Rules Reach New York Fields': legal/copyright flag; sensitive topic
- NYW-20261220-11 'Eighty-Six Claims, $300,956: What a Small Public Body's Audit Looks Like': legal/copyright flag; sensitive topic
- Approve production of 3 selected topic(s); auto_dispatch is False

Full ranking: `scores.json` · decisions: `minutes.json` · debate: `debate/`
