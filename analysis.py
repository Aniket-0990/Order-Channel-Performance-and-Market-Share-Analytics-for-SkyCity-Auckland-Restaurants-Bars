import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
from common import *

df = load_data(); os.makedirs("outputs", exist_ok=True)
diff = (df[ORDERS].sum(axis=1) - df["MonthlyOrders"]).abs()
print("Rows:", len(df), "| Missing:", df.isna().sum().sum(), "| Duplicate rows:", df.duplicated().sum())
print("Rows where channel orders != MonthlyOrders:", (diff > 0).sum(), "| max gap:", diff.max())
print("\nOverall share %\n", (df[ORDERS].sum() / df[ORDERS].sum().sum() * 100).round(1))
for by in ["Subregion", "CuisineType", "Segment"]:
    table = channel_share(df, by)
    print("\n", table.round(1))
    table.plot(kind="bar", stacked=True, figsize=(9, 5), title=f"Channel share by {by} (%)")
    plt.tight_layout(); plt.savefig(f"outputs/share_by_{by}.png"); plt.close()
print("\nRisk levels\n", df["Risk"].value_counts())
print("Single aggregator above 70%:", (df["TopAggregatorShare"] > 0.7).sum())
for c in CHANNELS:
    print(c, "margin %:", round(df[c + "NetProfit"].sum() / df[c + "Revenue"].sum() * 100, 1),
          "| loss-making restaurants:", (df[c + "NetProfit"] < 0).sum())
