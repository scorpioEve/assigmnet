import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
trades = pd.read_csv("historical_data.csv")
sentiment = pd.read_csv("fear_greed_index.csv")

print(trades.head())
print(sentiment.head())
print(trades.columns)
print(sentiment.columns)

print(trades.info())
print(sentiment.info())
trades["date"] = pd.to_datetime(
    trades["Timestamp"],
    unit="ms"
).dt.date
sentiment["date"] = pd.to_datetime(
    sentiment["date"]
).dt.date
merged = pd.merge(
    trades,
    sentiment[["date", "classification"]],
    on="date",
    how="left"
)
print(merged.head())
print(merged["classification"].value_counts())
profit_analysis = merged.groupby(
    "classification"
)["Closed PnL"].mean()

print(profit_analysis)
total_profit = merged.groupby(
    "classification"
)["Closed PnL"].sum()

print(total_profit)
merged["win"] = merged["Closed PnL"] > 0
win_rate = merged.groupby(
    "classification"
)["win"].mean()

print(win_rate)
activity = merged.groupby(
    "classification"
).size()

print(activity)
trade_size = merged.groupby(
    "classification"
)["Size USD"].mean()

print(trade_size)
buy_sell = pd.crosstab(
    merged["classification"],
    merged["Side"]
)

print(buy_sell)
top_traders = (
    merged.groupby("Account")["Closed PnL"]
    .sum()
    .sort_values(ascending=False)
)

print(top_traders.head(10))
import matplotlib.pyplot as plt

profit_analysis.plot(
    kind="bar",
    figsize=(8,5)
)

import os
import matplotlib.pyplot as plt
import seaborn as sns

# Create plots folder
os.makedirs("plots", exist_ok=True)

# -------------------------------
# 1. Average Profit by Sentiment
# -------------------------------

plt.figure(figsize=(8,5))

profit_analysis.plot(
    kind="bar"
)

plt.title("Average Profit by Market Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Average Closed PnL")

plt.tight_layout()

plt.savefig(
    "plots/profit_by_sentiment.png",
    dpi=300
)

plt.close()

# -------------------------------
# 2. Total Profit by Sentiment
# -------------------------------

plt.figure(figsize=(8,5))

total_profit.plot(
    kind="bar"
)

plt.title("Total Profit by Market Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Total Closed PnL")

plt.tight_layout()

plt.savefig(
    "plots/total_profit.png",
    dpi=300
)

plt.close()

# -------------------------------
# 3. Win Rate by Sentiment
# -------------------------------

plt.figure(figsize=(8,5))

win_rate.plot(
    kind="bar"
)

plt.title("Win Rate by Market Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Win Rate")

plt.tight_layout()

plt.savefig(
    "plots/win_rate.png",
    dpi=300
)

plt.close()

# -------------------------------
# 4. Trading Activity
# -------------------------------

plt.figure(figsize=(8,5))

activity.plot(
    kind="bar"
)

plt.title("Trading Activity by Market Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Trades")

plt.tight_layout()

plt.savefig(
    "plots/trading_activity.png",
    dpi=300
)

plt.close()

# -------------------------------
# 5. Average Trade Size
# -------------------------------

plt.figure(figsize=(8,5))

trade_size.plot(
    kind="bar"
)

plt.title("Average Trade Size by Market Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Average Trade Size (USD)")

plt.tight_layout()

plt.savefig(
    "plots/trade_size.png",
    dpi=300
)

plt.close()

# -------------------------------
# 6. Buy vs Sell Comparison
# -------------------------------

plt.figure(figsize=(10,6))

buy_sell.plot(
    kind="bar"
)

plt.title("Buy vs Sell Orders by Market Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Trades")

plt.tight_layout()

plt.savefig(
    "plots/buy_vs_sell.png",
    dpi=300
)

plt.close()

# -------------------------------
# 7. PnL Distribution
# -------------------------------

plt.figure(figsize=(10,6))

sns.boxplot(
    data=merged,
    x="classification",
    y="Closed PnL"
)

plt.title("PnL Distribution by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Closed PnL")

plt.tight_layout()

plt.savefig(
    "plots/pnl_distribution.png",
    dpi=300
)

plt.close()

# -------------------------------
# 8. Top 10 Traders
# -------------------------------

plt.figure(figsize=(12,6))

top_traders.head(10).plot(
    kind="bar"
)

plt.title("Top 10 Traders by Total Profit")
plt.xlabel("Account")
plt.ylabel("Total Closed PnL")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "plots/top_10_traders.png",
    dpi=300
)

plt.close()

print("All plots saved successfully in the plots folder!")