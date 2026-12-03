"""Bar chart of the share of S&P 500 proxy statements that name each asset manager."""
import glob
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("results/proxy_mentions_*.csv"))[-1]
df = pd.read_csv(path)
n = df["ticker"].nunique()
share = (df.groupby("holder_name")["ticker"].nunique() / n * 100).sort_values()

fig, ax = plt.subplots(figsize=(7, 4.2))
ax.barh(share.index, share.values, color="#4a6fa5")
for y, v in enumerate(share.values):
    ax.text(v + 1, y, f"{v:.0f}%" if v >= 1 else f"{v:.1f}%", va="center", fontsize=9)
ax.set_xlim(0, 100)
ax.set_xlabel(f"Share of {n} proxy statements (%)")
ax.set_title("BlackRock and Vanguard appear in nearly every S&P 500 proxy", loc="left", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("results/presence.png", dpi=200)
print("wrote results/presence.png")
