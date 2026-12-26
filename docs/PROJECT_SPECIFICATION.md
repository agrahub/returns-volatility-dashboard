# PROJECT SPECIFICATION DOCUMENT (PSD)

> **Document purpose:** Define the project's purpose, requirements, scope, design, implementation approach, and verification criteria in a centralized document.
>
> **Standard reference:** ISO/IEC/IEEE 29148:2018 — Requirements Engineering.
>
> **Document status:** Completed

---

## Document Control

| Attribute        | Details                                                 |
| ---------------- | ------------------------------------------------------- |
| Project Name     | Returns Volatility Dashboard                            |
| Project ID       | PRJ-001                                                 |
| Document Version | 1.0.0                                                   |
| Document Status  | Completed                                               |
| Author           | Agra Yuda                                               |
| Created Date     | 2026-12-26                                              |
| Last Updated     | 2026-12-26                                              |
| Project Type     | Software (Python Library + Web Application)             |
| Repository       | https://github.com/agrahub/returns-volatility-dashboard |
| License          | MIT                                                     |

---

# 1. Project Overview

## 1.1. Project Description

Returns Volatility Dashboard is a modular Python calculation library decoupled from an interactive web dashboard. It retrieves historical equity and benchmark index prices via `yfinance`, cleans and aligns time-series data according to user-selected methodology assumptions, computes foundational return and risk metrics, and visualizes multi-ticker comparisons interactively.

## 1.2. Background & Motivation

Developed to build foundational Quantitative Finance knowledge—specifically aligned with Quant Developer engineering practices and secondarily Quant Research—as a standalone, production-minded portfolio project.

## 1.3. Problem Statement

Beginners and individual developers exploring Quantitative Finance often rely on fragmented, untestable Jupyter notebooks or black-box retail tools that obscure underlying financial assumptions. There is a need for a transparent, modular, and thoroughly tested analytical application that exposes exact methodology choices (return type, price basis, missing-data handling, annualization, rolling window) while presenting clear interactive comparisons across equities and benchmarks.

## 1.4. Objectives

- Build foundational quantitative-finance understanding (simple vs. log returns, statistical measures, rolling windows, annualization, drawdowns).
- Retrieve, inspect, and clean historical equity market data via `yfinance`.
- Design and implement a reusable, modular Python calculation library decoupled from the UI layer.
- Build and publicly deploy an interactive web dashboard supporting multi-ticker and benchmark comparisons.
- Achieve `>85%` automated `pytest` code coverage and publish clear formula and methodology documentation.

## 1.5. Expected Outcomes

- Standalone GitHub repository (`returns-volatility-dashboard`).
- Modular Python package (`src/returns_volatility_dashboard/`) with `pytest` suite (`>85%` coverage).
- Interactive Streamlit + Plotly web dashboard deployed publicly on Streamlit Community Cloud (custom domain/redirect via Cloudflare).
- `README.md` and dedicated formula/methodology documentation (`docs/methodology.md`, to be authored during implementation).

---

# 2. Scope & Boundaries

## 2.1. Project Scope

### In Scope (v1)

- Multi-ticker and benchmark comparison using any valid `yfinance` equity or index ticker (defaults: `BBCA.JK`, `GOOGL`, benchmark `^JKSE`, 3-year lookback).
- User-selectable methodology parameters:
  - Data frequency: Daily, Weekly, Monthly.
  - Price basis: Raw `Close` vs. `Adj Close`.
  - Missing-data handling: Drop missing rows vs. Forward-fill (also controls cross-ticker date alignment).
  - Return type: Simple vs. Log returns.
  - Annualization factor: User-configurable, defaulting to `252` (daily), `52` (weekly), `12` (monthly).
  - Rolling volatility window: Measured in observations/periods (defaults: `21` daily, `12` weekly, `12` monthly).
- Core visualizations and metrics:
  - Historical price chart
  - Period returns chart
  - Cumulative returns chart
  - Rolling volatility chart
  - Returns distribution (histogram)
  - Maximum drawdown indicator
  - Annualized return (geometric CAGR default) and annualized volatility (`ddof=1`)

### Out of Scope

- Investment advice, trade signals, or buy/sell recommendations.
- Automated trading execution.
- Non-equity asset classes (benchmark index tickers are permitted).
- Machine learning models or predictive forecasting.
- Complex strategy backtesting.
- Monorepo bundling with unrelated quantitative projects.
- v2 backlog items (deferred): correlation matrix, CSV/analytical report export, Sharpe/Sortino ratios, rolling Beta and tracking error.

## 2.2. Intended Users / Stakeholders

| Stakeholder                            | Role                      | Expectations / Interests                                               |
| -------------------------------------- | ------------------------- | ---------------------------------------------------------------------- |
| Agra Yuda                              | Project Owner / Developer | Learn quant fundamentals, produce clean, tested portfolio code.        |
| Technical Recruiters / Hiring Managers | Primary Evaluator         | Clear architecture, high test coverage, live demo link, readable docs. |
| Quant Beginners / Retail Investors     | Secondary User            | Transparent methodology toggles, intuitive charts, no black-box math.  |

## 2.3. Use Cases / Applications

- **Portfolio Demo & Review:** Recruiters open the public dashboard URL to inspect interactive multi-market comparisons (`BBCA.JK`, `GOOGL` vs. `^JKSE`).
- **Interactive Methodology Exploration:** Users toggle simple vs. log returns, frequency, price basis, and missing-data rules to observe immediate effects on risk/return metrics.
- **Programmatic Reuse:** Developers import pure calculation functions from `returns_volatility_dashboard` directly in Python scripts or notebooks without invoking Streamlit.

---

# 3. Requirements Specification

## 3.1. Functional Requirements

| ID     | Requirement                                                                                                                                                                                                                                                                 | Priority | Verification Method |
| ------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------- |
| FR-001 | The system shall fetch historical OHLCV price data for one or more equity tickers and a benchmark index ticker via `yfinance` for a user-selected date range (default: 3 years ending today; default tickers: `BBCA.JK`, `GOOGL`; default benchmark: `^JKSE`).              | High     | Test                |
| FR-002 | The system shall allow the user to select price basis between Raw `Close` and `Adj Close`.                                                                                                                                                                                  | High     | Test                |
| FR-003 | The system shall allow the user to resample price series to Daily, Weekly, or Monthly frequency.                                                                                                                                                                            | High     | Test                |
| FR-004 | The system shall align dates across selected tickers according to the user-selected missing-data policy (`drop` removes rows with any missing value; `ffill` preserves combined dates and forward-fills missing observations).                                              | High     | Test                |
| FR-005 | The system shall compute period returns using either simple returns or log returns, selectable by the user.                                                                                                                                                                 | High     | Test                |
| FR-006 | The system shall compute cumulative returns, annualized return (geometric CAGR default), sample volatility (`ddof=1`), annualized volatility, rolling annualized volatility (window in observations; defaults `21` daily, `12` weekly, `12` monthly), and maximum drawdown. | High     | Test                |
| FR-007 | The system shall allow the user to override the annualization factor (defaulting to `252` daily, `52` weekly, `12` monthly).                                                                                                                                                | Medium   | Test                |
| FR-008 | The dashboard shall render interactive Plotly visualizations for historical prices, period returns, cumulative returns, rolling volatility, returns histogram, and display summary KPI cards including maximum drawdown.                                                    | High     | Inspection          |
| FR-009 | The system shall gracefully handle invalid tickers, empty date ranges, insufficient rolling-window observations, and `yfinance` retrieval errors by displaying clear user-facing messages rather than crashing.                                                             | High     | Test                |
| FR-010 | The dashboard shall cache fetched market data for 1 hour (`ttl=3600`) so parameter toggles recalculate without redundant network requests.                                                                                                                                  | Medium   | Inspection          |

## 3.2. Non-Functional Requirements

| ID      | Category           | Requirement                                                                                                                                                                        | Verification Method |
| ------- | ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- |
| NFR-001 | Maintainability    | Core data-cleaning and quantitative calculation modules shall have zero imports from `streamlit` or `plotly`.                                                                      | Inspection          |
| NFR-002 | Accuracy           | Core calculation outputs shall match independent reference calculations within floating-point tolerance (`1e-9` absolute/relative).                                                | Test                |
| NFR-003 | Quality / Coverage | Automated `pytest` suite shall achieve `>85%` line coverage on `src/returns_volatility_dashboard/` calculation modules using deterministic fixtures/mocks (no live network calls). | Test                |
| NFR-004 | Performance        | UI parameter changes (return type, rolling window, annualization) shall complete without re-fetching cached market data.                                                           | Inspection          |
| NFR-005 | Cost               | Total infrastructure, library, API, and hosting cost shall be $0 using open-source and free-tier services.                                                                         | Review              |
| NFR-006 | Availability       | Public dashboard shall be accessible via a live HTTPS link hosted on Streamlit Community Cloud (with Cloudflare custom domain/redirect).                                           | Inspection          |

## 3.3. Technical / System Requirements

| ID      | Requirement    | Specification                                                                                               |
| ------- | -------------- | ----------------------------------------------------------------------------------------------------------- |
| SYS-001 | Python Runtime | Python `>=3.12` (local dev on Python 3.14; cloud runtime configured per Streamlit Community Cloud support). |
| SYS-002 | Package Layout | `src/` layout using `pyproject.toml`; importable package `returns_volatility_dashboard`.                    |
| SYS-003 | Local Hardware | Windows laptop (i7-8750H, 24 GB RAM, GTX 1050) running VS Code and `uv`.                                    |

## 3.4. Interface Requirements

- **User Interface:** Streamlit web application with sidebar parameter controls and tabbed/stacked Plotly charts.
- **Software / Library API:** Pure Python functions accepting `pandas.Series` / `pandas.DataFrame` and typed scalar parameters, returning structured `pandas` objects or numeric floats/dicts.
- **External API:** `yfinance` market data endpoints (read-only, no API key required).

## 3.5. Data Requirements

- **Inputs:** Ticker symbols (strings), start/end dates (`datetime.date`), frequency (`"D"`, `"W"`, `"M"`/`"ME"`), price column, missing-data strategy, return type, annualization factor (positive integer), rolling window (positive integer).
- **Outputs:** Cleaned price `DataFrame`, return series `DataFrame`, rolling volatility `DataFrame`, summary metrics table (`annualized_return`, `annualized_volatility`, `max_drawdown`, `cumulative_return`), and interactive Plotly figures.
- **Validation:** Reject empty ticker lists, start date >= end date, non-positive annualization factors or rolling windows, and insufficient rows for requested rolling calculations.

---

# 4. Proposed Solution & Design

## 4.1. Solution Overview

A layered modular architecture separates market data retrieval, time-series preprocessing, quantitative calculations, chart builders, and the Streamlit UI entry point. Pure computation modules remain directly importable and unit-testable without a browser or network.

## 4.2. System Architecture

```mermaid
flowchart LR
    U[User / Browser] --> UI[Streamlit App<br/>app.py]
    UI --> CACHE[Streamlit Cache<br/>ttl=3600s]
    CACHE --> DATA[data.py<br/>yfinance Loader & Cleaner]
    DATA --> YF[(yfinance API)]
    UI --> METRICS[metrics.py<br/>Returns, Volatility, CAGR, Drawdown]
    UI --> CHARTS[charts.py<br/>Plotly Figure Builders]
    METRICS --> CHARTS
    CHARTS --> UI
```

## 4.3. Component Breakdown

| Component                                     | Description               | Responsibility                                                                                                                       |
| --------------------------------------------- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `src/returns_volatility_dashboard/data.py`    | Data retrieval & cleaning | Fetch `yfinance` history, normalize columns, handle price basis, resample, and align missing dates.                                  |
| `src/returns_volatility_dashboard/metrics.py` | Quantitative engine       | Pure functions for simple/log returns, cumulative returns, CAGR, sample volatility (`ddof=1`), rolling volatility, and max drawdown. |
| `src/returns_volatility_dashboard/charts.py`  | Visualization builders    | Construct reusable Plotly figures (price, returns, cumulative returns, rolling vol, histogram) decoupled from Streamlit layout.      |
| `src/returns_volatility_dashboard/app.py`     | Streamlit UI layer        | Sidebar controls, `@st.cache_data(ttl=3600)` wrapper, error presentation, KPI cards, and chart rendering.                            |

## 4.4. Workflow / Operational Flow

1. User enters/accepts tickers (`BBCA.JK`, `GOOGL`), benchmark (`^JKSE`), date range (3Y default), and methodology toggles.
2. UI calls cached data loader (`data.py`) to fetch raw OHLCV data if cache miss; displays error notice if invalid/empty.
3. `data.py` selects price basis (`Close` or `Adj Close`), resamples to chosen frequency, and aligns dates (`drop` or `ffill`).
4. `metrics.py` computes returns, cumulative returns, annualized return/volatility, rolling volatility, and max drawdown.
5. `charts.py` builds interactive Plotly figures and returns them to `app.py` for rendering alongside summary KPIs.

## 4.5. Design Decisions

| ID     | Decision                                                                            | Rationale                                                                                           | Alternatives Considered                                      |
| ------ | ----------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| DD-001 | Deploy on Streamlit Community Cloud + Cloudflare custom domain                      | Persistent Python runtime avoids browser CORS and Wasm issues within 1–2 day timeline.              | `stlite` (Pyodide) on Cloudflare Pages (CORS/package risks). |
| DD-002 | Support Python `>=3.12`                                                             | Ensures compatibility between local Python 3.14 and cloud deployment runtimes.                      | Strictly pinning Python 3.14 (risks cloud incompatibility).  |
| DD-003 | Default volatility `ddof=1`, annualized return CAGR, rolling window in observations | Matches Pandas defaults and standard finance reporting; keeps multi-frequency behavior transparent. | `ddof=0`, arithmetic scaling, calendar-day rolling windows.  |
| DD-004 | Use `src/returns_volatility_dashboard/` (underscores)                               | Required for valid Python `import` syntax while keeping repo name hyphenated.                       | Hyphenated folder (not directly importable in Python).       |
| DD-005 | Cache `yfinance` calls with `ttl=3600`                                              | Prevents rate limits and makes UI parameter toggling instantaneous.                                 | Uncached fetching on every rerun (slow, rate-limit prone).   |

---

# 5. Technology Stack & Resources

## 5.1. Software & Development Tools

| Technology / Tool       | Version                | Purpose                                          |
| ----------------------- | ---------------------- | ------------------------------------------------ |
| Python                  | `>=3.12` (local: 3.14) | Core programming language                        |
| `pandas`                | Latest compatible      | Time-series alignment, resampling, rolling stats |
| `numpy`                 | Latest compatible      | Vectorized numerical/log calculations            |
| `yfinance`              | Latest compatible      | Historical equity and index price retrieval      |
| `plotly`                | Latest compatible      | Interactive web visualizations                   |
| `streamlit`             | Latest compatible      | Interactive web application UI                   |
| `pytest` / `pytest-cov` | Latest compatible      | Automated unit testing and coverage reporting    |
| `ruff`                  | Latest compatible      | Linting and code formatting                      |

## 5.2. Hardware / Physical Components

N/A (software-only project; developed on Windows laptop with Intel Core i7-8750H, 24 GB RAM, GTX 1050).

## 5.3. Datasets / External Resources

| Resource                         | Source                       | Purpose                                                  | License / Access                |
| -------------------------------- | ---------------------------- | -------------------------------------------------------- | ------------------------------- |
| Equity & Index Historical Prices | Yahoo Finance via `yfinance` | Market price history (`BBCA.JK`, `GOOGL`, `^JKSE`, etc.) | Free public API access (no key) |

## 5.4. Development Environment

Windows 11/10, VS Code, Python `uv`, Git/GitHub (`https://github.com/agrahub/returns-volatility-dashboard`).

---

# 6. Implementation Plan

## 6.1. Development Methodology

Iterative, test-driven implementation targeting a 1–2 day turnaround, starting with core math modules before wiring UI and deployment.

## 6.2. Development Phases

| Phase          | Description                                                  | Deliverable                               | Status      |
| -------------- | ------------------------------------------------------------ | ----------------------------------------- | ----------- |
| 1. Planning    | Project Brief analysis, interview, specification & docs      | Approved PSD, PCS, README, AGENTS.md, ADR | In Progress |
| 2. Design      | Define module signatures and fixture data                    | Package scaffold & interface definitions  | Not Started |
| 3. Development | Implement `data.py`, `metrics.py`, `charts.py`, `app.py`     | Working library and dashboard             | Not Started |
| 4. Testing     | Write `pytest` suite with mocked/fixture data, run `ruff`    | Passing suite with `>85%` coverage        | Not Started |
| 5. Deployment  | Deploy to Streamlit Community Cloud + link Cloudflare domain | Live HTTPS URL + final README update      | Not Started |

## 6.3. Implementation Details

Core formulas (to be elaborated in `docs/methodology.md`):

- **Simple return:** $r_t = \frac{P_t}{P_{t-1}} - 1$
- **Log return:** $r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)$
- **Cumulative return (simple):** $R_{\text{cum}} = \prod_{t=1}^{N} (1 + r_t) - 1$; **(log):** $\exp\left(\sum_{t=1}^{N} r_t\right) - 1$
- **Annualized return (CAGR):** $(1 + R_{\text{cum}})^{A/N} - 1$
- **Annualized volatility:** $\sigma_{\text{ann}} = \sigma_{\text{sample}}(r, \text{ddof}=1) \times \sqrt{A}$
- **Maximum drawdown:** $\min_t \left(\frac{W_t}{\max_{s \le t} W_s} - 1\right)$ where $W_t$ is cumulative wealth index.

## 6.4. Project Structure

```text
returns-volatility-dashboard/
├── src/
│   └── returns_volatility_dashboard/
│       ├── __init__.py
│       ├── data.py
│       ├── metrics.py
│       ├── charts.py
│       └── app.py
├── tests/
│   ├── conftest.py
│   ├── test_data.py
│   └── test_metrics.py
├── docs/
│   ├── PROJECT_SPECIFICATION.md
│   ├── PROJECT_CODING_STANDARDS.md
│   ├── methodology.md          # Planned during implementation
│   └── adr/
│       └── 0001-streamlit-cloud-deployment.md
├── AGENTS.md
├── SOFTWARE_DEVELOPMENT_GUIDELINES.md
├── README.md
├── LICENSE
├── pyproject.toml
└── .gitignore
```

---

# 7. Verification & Validation

## 7.1. Verification Strategy

Automated unit tests using `pytest` with deterministic synthetic and fixture DataFrames (mocking `yfinance` network calls), static checks via `ruff`, and manual verification of the live deployed dashboard.

## 7.2. Test Plan

| Test ID | Requirement ID          | Test Description                                                   | Expected Result                                                   | Status  |
| ------- | ----------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------- | ------- |
| TST-001 | FR-001, FR-009          | Mock `yfinance` responses for valid, empty, and invalid tickers    | Valid returns clean DataFrame; invalid/empty raises handled error | Pending |
| TST-002 | FR-002, FR-003          | Select `Close` vs. `Adj Close` and resample D/W/M                  | Exact column selected and expected period-end rows returned       | Pending |
| TST-003 | FR-004                  | Align two tickers with staggered holidays using `drop` and `ffill` | `drop` keeps intersection; `ffill` fills gaps on union index      | Pending |
| TST-004 | FR-005, NFR-002         | Compute simple and log returns on known series                     | Matches hand-calculated reference values within `1e-9`            | Pending |
| TST-005 | FR-006, FR-007, NFR-002 | Compute CAGR, `ddof=1` vol, rolling vol, and max drawdown          | Matches reference values within `1e-9`; respects custom `A`       | Pending |
| TST-006 | NFR-003                 | Run `pytest --cov=returns_volatility_dashboard`                    | Total coverage `>85%` on library modules                          | Pending |
| TST-007 | NFR-001                 | Inspect imports in `data.py` and `metrics.py`                      | Zero `streamlit` or `plotly` imports                              | Pending |

## 7.3. Validation Criteria

All core metrics match independent reference calculations, the public Streamlit Community Cloud URL loads with default `BBCA.JK`, `GOOGL`, and `^JKSE` data, and `docs/methodology.md` clearly explains every formula.

## 7.4. Performance Evaluation

- Unit test suite executes locally in seconds with no network calls.
- Dashboard toggles recalculate immediately from cached DataFrames (`ttl=3600`).

## 7.5. Requirements Traceability

| Requirement ID | Design / Component     | Implementation Reference | Test ID |
| -------------- | ---------------------- | ------------------------ | ------- |
| FR-001, FR-009 | Data Loader            | `data.py`                | TST-001 |
| FR-002, FR-003 | Data Cleaner           | `data.py`                | TST-002 |
| FR-004         | Date Aligner           | `data.py`                | TST-003 |
| FR-005         | Return Calculator      | `metrics.py`             | TST-004 |
| FR-006, FR-007 | Risk & Summary Metrics | `metrics.py`             | TST-005 |
| NFR-001        | Library Isolation      | `data.py`, `metrics.py`  | TST-007 |
| NFR-003        | Test Coverage          | `tests/`                 | TST-006 |

---

# 8. Risks, Assumptions & Constraints

## 8.1. Assumptions

- `yfinance` remains publicly accessible without API keys for free-tier usage.
- Streamlit Community Cloud supports Python `>=3.12`.
- Cloudflare custom domain/redirect can point cleanly to the deployed Streamlit Community Cloud app.

## 8.2. Constraints

- Strictly $0 budget (open-source and free-tier hosting only).
- 1–2 day target turnaround.
- Individual developer (Agra Yuda).

## 8.3. Dependencies

- External Python packages listed in Section 5.1.
- Yahoo Finance API availability (via `yfinance`).
- GitHub, Streamlit Community Cloud, and Cloudflare accounts.

## 8.4. Risk Assessment

| ID      | Risk                                                    | Probability | Impact     | Mitigation Strategy                                                                  |
| ------- | ------------------------------------------------------- | ----------- | ---------- | ------------------------------------------------------------------------------------ |
| RSK-001 | `yfinance` API rate limit or schema change              | Medium      | Medium     | Cache responses (`ttl=3600`), normalize multi-index columns, mock in tests.          |
| RSK-002 | Python 3.14 wheel or cloud runtime mismatch             | Low–Medium  | Medium     | Set `requires-python = ">=3.12"` and test cloud deploy with supported runtime.       |
| RSK-003 | Scope creep exceeding 1–2 day target                    | Medium      | Medium     | Defer all v2 backlog items until v1 passes tests and is deployed.                    |
| RSK-004 | Cross-market holiday distortion (`BBCA.JK` vs. `GOOGL`) | High        | Low–Medium | Expose explicit `drop` vs. `ffill` alignment toggle and explain in methodology docs. |

---

# 9. Results & Evaluation

_To be completed after implementation and testing._

---

# 10. Limitations & Future Improvements

## 10.1. Current Limitations

- Equity prices are compared in their native trading currencies (e.g., IDR for `BBCA.JK`, USD for `GOOGL`); FX conversion is not performed in v1.
- Data accuracy depends on Yahoo Finance historical records.

## 10.2. Future Improvements (v2 Backlog)

- Cross-ticker correlation matrix heatmap.
- CSV / analytical report export.
- Risk-adjusted ratios (Sharpe Ratio, Sortino Ratio).
- Rolling Beta and tracking error vs. benchmark.

## 10.3. Potential Extensions

- Optional FX normalization for multi-currency comparisons.

---

# 11. References & Supporting Materials

## 11.1. References

1. ISO/IEC/IEEE 29148:2018 — Systems and software engineering — Life cycle processes — Requirements engineering.
2. `yfinance` documentation — https://ranaroussi.github.io/yfinance/

## 11.2. Supporting Documents

- `docs/PROJECT_CODING_STANDARDS.md`
- `docs/adr/0001-streamlit-cloud-deployment.md`
- `SOFTWARE_DEVELOPMENT_GUIDELINES.md`
- `AGENTS.md`
- `README.md`

## 11.3. Glossary & Abbreviations

| Term           | Definition                                                 |
| -------------- | ---------------------------------------------------------- |
| CAGR           | Compound Annual Growth Rate — geometric annualized return. |
| IHSG (`^JKSE`) | Indeks Harga Saham Gabungan — Indonesia Composite Index.   |
| `ddof=1`       | Delta Degrees of Freedom = 1 (sample standard deviation).  |
| OHLCV          | Open, High, Low, Close, Volume market price data.          |

---

# 12. Document Revision History

| Version | Date       | Author    | Description of Changes                                            |
| ------- | ---------- | --------- | ----------------------------------------------------------------- |
| 1.0.0   | 2026-12-26 | Agra Yuda | Initial draft generated from approved Project Definition Summary. |

---

**END OF DOCUMENT**
