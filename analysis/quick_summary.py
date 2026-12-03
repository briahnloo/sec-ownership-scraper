"""Print how many S&P 500 proxy statements name each large asset manager."""
import glob
import sys

import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("results/proxy_mentions_*.csv"))[-1]
df = pd.read_csv(path)
n = df["ticker"].nunique()
named = df.groupby("holder_name")["ticker"].nunique().sort_values(ascending=False)

print(f"{path}: {n} companies")
for holder, count in named.items():
    print(f"  {holder:<26} {count:>4}  {count / n:6.1%}")

by_company = df.groupby("ticker")["holder_name"].apply(set)
big_two = {"BlackRock", "Vanguard Group"}
either = sum(bool(big_two & s) for s in by_company)
both = sum(big_two <= s for s in by_company)
print(f"\nBlackRock or Vanguard named: {either} ({either / n:.1%})")
print(f"Both named:                  {both} ({both / n:.1%})")
