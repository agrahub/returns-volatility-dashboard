# Quantitative Methodology & Formulas

This document explains the exact financial formulas, conventions, and data-handling assumptions implemented in `returns_volatility_dashboard` (`metrics.py` and `data.py`). All calculations are strictly educational and analytical—not investment advice.

## 1. Price Basis & Data Frequency

- **Price Basis:** Users select either **Adjusted Close** (`Adj Close`, adjusted for splits and dividends; default) or **Raw Close** (`Close`). If `Adj Close` is not returned by `yfinance`, the loader falls back to `Close`.
- **Frequency:** Daily (`D`, default), Weekly (`W`, period-end last price), or Monthly (`M`/`ME`, month-end last price).
- **Cross-Ticker Alignment:** Controlled by the missing-data policy:
  - `drop` (default): Keeps only dates where all selected tickers have valid observations (inner alignment).
  - `ffill`: Forward-fills missing observations across the union date index (useful for mismatched market holidays such as `BBCA.JK` vs. `GOOGL`), then drops any leading rows before the first valid observation.
- **Currency Note:** Prices are analyzed in each ticker's native trading currency (e.g., IDR for `BBCA.JK`, USD for `GOOGL`). FX conversion is not applied in v1.

## 2. Period Returns

Let $P_t$ be the price at period $t$.

- **Simple Return (default):**
  $$r_t = \frac{P_t}{P_{t-1}} - 1$$
- **Log (Continuously Compounded) Return:**
  $$r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)$$

## 3. Cumulative Returns & Wealth Index

- **Simple Returns:**
  $$R_{\text{cum}, t} = \prod_{i=1}^{t} (1 + r_i) - 1$$
- **Log Returns:**
  $$R_{\text{cum}, t} = \exp\left(\sum_{i=1}^{t} r_i\right) - 1$$
- **Wealth Index:** $W_t = 1 + R_{\text{cum}, t}$ (growth of $1 invested).

## 4. Annualized Return (CAGR)

Geometric Compound Annual Growth Rate using annualization factor $A$ and number of valid return observations $N$:

$$\text{CAGR} = (1 + R_{\text{cum}})^{A / N} - 1$$

Default annualization factors ($A$): `252` (Daily), `52` (Weekly), `12` (Monthly). Users can override $A$ in the dashboard sidebar.

## 5. Volatility & Rolling Volatility

- **Sample Standard Deviation (`ddof=1`):**
  $$\sigma_{\text{period}} = \sqrt{\frac{1}{N - 1} \sum_{t=1}^{N} (r_t - \bar{r})^2}$$
- **Annualized Volatility:**
  $$\sigma_{\text{ann}} = \sigma_{\text{period}} \times \sqrt{A}$$
- **Rolling Annualized Volatility:** Applies the same formula over a sliding window of $w$ **observations (periods)** (defaults: `21` daily, `12` weekly, `12` monthly).

## 6. Maximum Drawdown (MDD)

Measures the worst peak-to-trough percentage decline over the selected window:

$$\text{MDD} = \min_{t} \left( \frac{W_t}{\max_{s \le t} W_s} - 1 \right)$$
