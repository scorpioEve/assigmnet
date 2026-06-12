# Trader Performance Analysis Based on Bitcoin Market Sentiment

## Project Overview

The purpose of this project is to study how Bitcoin market sentiment affects trader performance. Two datasets were used for this analysis: the Bitcoin Fear & Greed Index and historical trading data from Hyperliquid.

By combining both datasets, I analyzed how different market conditions influence trader profitability, trading activity, position sizes, and overall behavior.

## Datasets Used

### Bitcoin Fear & Greed Index

This dataset provides daily market sentiment and classifies the market into categories such as:

* Fear
* Greed
* Extreme Greed
* Neutral

### Hyperliquid Historical Trading Data

This dataset contains information about executed trades, including:

* Account
* Coin
* Trade Size
* Buy/Sell Side
* Closed PnL
* Fees
* Timestamp

## Approach

1. Loaded and inspected both datasets.
2. Converted timestamps into a common date format.
3. Merged trader data with daily sentiment data.
4. Performed exploratory data analysis to identify trends and patterns.
5. Compared trader performance across different sentiment categories.

## Key Observations

* The highest average profit per trade was recorded during Greed periods.
* Fear periods contributed the largest share of total profits because of much higher trading activity.
* The highest win rate was observed during Extreme Greed.
* Traders tended to place larger trades when sentiment was extremely positive.
* Fear periods saw significantly more trading activity than other sentiment categories.

## Tools Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* VS Code

## Files Included

* `analysis.py` – Data cleaning and analysis
* `historical_data.csv` – Trader dataset
* `fear_greed.csv` – Sentiment dataset
* `plots/` – Generated charts and visualizations
* `report.pdf` – Summary of findings

## Conclusion

The analysis shows that market sentiment has a noticeable impact on trader behavior and performance. While traders achieved higher average profits during Greed periods, Fear periods generated the largest overall profits because of increased participation and trading volume. These findings suggest that sentiment can be a useful factor when evaluating trading strategies and market behavior.
