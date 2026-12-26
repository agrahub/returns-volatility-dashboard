# ADR 0002: In-App Educational Explanations & Learning Aids

- **Status:** Accepted
- **Date:** 2026-12-26
- **Deciders:** Agra Yuda (`agrahub`)
- **Related:** `docs/methodology.md`, `src/returns_volatility_dashboard/app.py`

## Context

`returns-volatility-dashboard` v1 delivers accurate, modular quantitative calculations and interactive Plotly visualizations. However, the UI assumes users already understand terms such as `Adj Close`, `simple` vs. `log` returns, `annualization factor`, `ddof=1` volatility, and `max drawdown`.

Because the project serves both as a personal learning artifact and a public dashboard for beginners and retail investors, users currently have to leave the app and read `docs/methodology.md` to interpret the controls and charts.

## Decision

Add lightweight, progressive-disclosure educational aids directly inside the Streamlit UI (`app.py`) while keeping the core calculation and plotting modules (`metrics.py`, `data.py`, `charts.py`) strictly pure and free of UI copy:

1. **Sidebar Tooltips (`help="..."`):** Add concise 1–2 sentence plain-English definitions on every methodology control (frequency, price basis, missing-data alignment, return type, annualization factor, rolling window).
2. **Metric Tooltips:** Add `help="..."` explanations on each KPI card (`Annualized Return (CAGR)`, `Annualized Volatility`, `Max Drawdown`).
3. **Collapsible Chart Guides (`st.expander`):** Add a collapsed `How to read this chart` expander beneath each chart tab so beginners can see what the axes represent and how to interpret spikes, slopes, or spread—without cluttering the default view.
4. **Dynamic Plain-English Callout:** Add a short summary caption below the KPI cards that translates the computed numbers into plain language for the selected tickers.
5. **In-App Glossary & Methodology Tab:** Add a dedicated `Glossary & Methodology` tab rendering formulas via `st.latex(...)` alongside plain-English analogies.

## Consequences

- **Positive:**
  - Beginners and recruiters can immediately understand the app's methodology without leaving the dashboard.
  - Serves as a self-contained study reference while reviewing the codebase.
  - Keeps `metrics.py`, `data.py`, and `charts.py` completely unchanged—no UI or copy coupling, and existing unit tests and coverage remain intact.
- **Negative / Trade-offs:**
  - Slightly longer `app.py` due to copy strings and the new glossary tab.
  - Methodology text now exists in both `docs/methodology.md` and the in-app tab, so formula updates must be kept in sync.
