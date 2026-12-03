# sec-ownership-scraper

Pulls the latest proxy statement (DEF 14A) for each S&P 500 company from SEC EDGAR and records which large asset managers the filing names alongside a share count. In the September 2025 run, 430 of the 438 proxies parsed (98.2%) named BlackRock or Vanguard, and 354 (80.8%) named both.

![Share of proxy statements naming each institution](results/presence.png)

| Institution | Proxies naming it (of 438) | Share |
|---|---|---|
| BlackRock | 397 | 90.6% |
| Vanguard Group | 387 | 88.4% |
| State Street | 100 | 22.8% |
| T. Rowe Price | 42 | 9.6% |
| Fidelity | 34 | 7.8% |
| Capital Group | 33 | 7.5% |
| JPMorgan | 29 | 6.6% |

A proxy statement's beneficial-ownership table lists every holder of 5% or more of the company's stock, so a name there usually means a 5%-plus position. These are mostly index-fund holdings spread across thousands of clients' accounts, and the managers generally vote those shares, so the result bears on voting power. It says nothing about who controls a company.

## How it works

1. Load the current S&P 500 list from Wikipedia.
2. Map each ticker to its CIK with SEC's `company_tickers.json` and find its latest DEF 14A in EDGAR's submissions API.
3. Search the filing text for 15 asset managers by name and record the first share count and percentage within 800 characters of the first match.

Of the 500 tickers, 438 returned a parseable proxy. The rest had no recent DEF 14A or failed to download.

## Known problem: share counts

Step 3 grabs the nearest number, not the number in the holder's row of the table. For 53 of the 320 companies where both BlackRock and Vanguard were found, the two get the identical share count, which can't be right. The per-holder share counts and percentages in `results/proxy_mentions_2025-09-18.csv` are therefore unreliable, and the analysis here uses presence only.

The fix is to locate the beneficial-ownership table itself and read each holder's row, which would also give real percentages and allow a proper concentration measure per company.

## Run it

```
pip install -r requirements.txt
export SEC_USER_AGENT="Your Name you@example.com"   # SEC asks automated clients to identify themselves
python src/comprehensive_market_scraper.py          # about 500 filings; writes results/proxy_mentions_<timestamp>.csv
python analysis/quick_summary.py
python analysis/simple_charts.py                    # writes results/presence.png
```

## How this was built

Parts of this code were written with AI coding assistants and reviewed by me.
