# Returns Volatility Dashboard

> A modular, tested Python calculation library and interactive web dashboard for transparent multi-ticker return and volatility analysis.

---

## Table of Contents

- [Overview](#1-overview)
- [Features](#2-features)
- [Demo / Screenshots](#3-demo--screenshots)
- [Architecture & Methodology](#4-architecture--methodology)
- [Technology Stack](#5-technology-stack)
- [Prerequisites](#6-prerequisites)
- [Installation](#7-installation)
- [Usage](#8-usage)
- [Configuration](#9-configuration)
- [Project Structure](#10-project-structure)
- [Documentation](#11-documentation)
- [Testing & Validation](#12-testing--validation)
- [Deployment](#13-deployment)
- [Limitations](#14-limitations)
- [Roadmap](#15-roadmap)
- [Contributing](#16-contributing)
- [License](#17-license)
- [Contact](#18-contact)

---

# 1. Overview

## 1.1. Introduction

Returns Volatility Dashboard retrieves historical equity and benchmark index prices via `yfinance`, cleans and aligns time-series data, computes foundational return and risk metrics, and visualizes comparisons interactively. The calculation package is strictly decoupled from the Streamlit UI so it can be reused and unit-tested independently.

## 1.2. Motivation

Built to explore Quantitative Finance from a Quant Developer perspective—replacing untestable notebooks and black-box tools with transparent, documented, and well-tested software.

## 1.3. Objectives

- Expose exact methodology choices (simple vs. log returns, price basis, missing-data alignment, annualization).
- Provide clean multi-ticker and benchmark comparisons (defaults: `BBCA.JK`, `GOOGL`, benchmark `^JKSE`).
- Maintain `>85%` `pytest` coverage on the calculation library.

## 1.4. Intended Audience

Technical recruiters, hiring managers, quantitative finance beginners, and retail investors exploring historical stock risk/return behavior.

---

# 2. Features

- **Multi-Ticker & Benchmark Comparison:** Compare multiple equities alongside a benchmark (defaults: `BBCA.JK`, `GOOGL`, benchmark `^JKSE`, 3-year lookback).
- **Configurable Methodology:** Toggle data frequency (daily/weekly/monthly), price basis (`Close` vs. `Adj Close`), missing-data handling (`drop` vs. `ffill`), return type (simple vs. log), annualization factor (`252`/`52`/`12` defaults), and rolling volatility window (in observations).
- **Core Visualizations & Metrics:** Historical price, period returns, cumulative returns, rolling volatility, returns histogram, maximum drawdown, annualized return (CAGR), and sample volatility (`ddof=1`).

---

# 3. Demo / Screenshots

- **Live Demo:** `[TBD — Streamlit Community Cloud / Cloudflare custom domain URL after deployment]`
- **Screenshots:** `[TBD — Add screenshots after UI implementation]`

---

# 4. Architecture & Methodology

The repository separates pure data-loading and quantitative calculation modules (`src/returns_volatility_dashboard/data.py`, `metrics.py`) from visualization builders (`charts.py`) and the Streamlit UI (`app.py`).

Detailed mathematical formulas and assumptions will be documented in `docs/methodology.md` during implementation.

---

# 5. Technology Stack

| Technology / Tool       | Version           | Purpose                               |
| ----------------------- | ----------------- | ------------------------------------- |
| Python                  | `>=3.12`          | Core language                         |
| `pandas` / `numpy`      | Latest compatible | Time-series and numerical computation |
| `yfinance`              | Latest compatible | Market data retrieval                 |
| `plotly`                | Latest compatible | Interactive charts                    |
| `streamlit`             | Latest compatible | Web dashboard UI                      |
| `pytest` / `pytest-cov` | Latest compatible | Unit testing and coverage             |
| `ruff`                  | Latest compatible | Linting and formatting                |

---

# 6. Prerequisites

- `uv`
- Python `>=3.12`
- Git
- Internet access (for fetching live data via `yfinance`)

---

# 7. Installation

```bash
git clone https://github.com/agrahub/returns-volatility-dashboard.git
cd returns-volatility-dashboard
uv sync
uv run pre-commit install  # optional: enables ruff + pyright checks on git commit
```

_(Note: `pyproject.toml` and package files will be created during repository initialization.)_

---

# 8. Usage

```bash
# [Placeholder — confirm exact entry command after Phase 7 initialization]
uv run streamlit run src/returns_volatility_dashboard/app.py
```

---

# 9. Configuration

| Parameter      | Description                         | Default Value                   |
| -------------- | ----------------------------------- | ------------------------------- |
| Tickers        | Equities to compare                 | `BBCA.JK`, `GOOGL`              |
| Benchmark      | Reference index ticker              | `^JKSE` (IHSG)                  |
| Lookback       | Default historical date range       | 3 years                         |
| Frequency      | Resampling frequency                | Daily (`D`)                     |
| Price Basis    | `Close` or `Adj Close`              | `Adj Close`                     |
| Missing Data   | Alignment policy (`drop` / `ffill`) | `drop`                          |
| Return Type    | `simple` or `log`                   | `simple`                        |
| Annualization  | Periods per year                    | `252` (D) / `52` (W) / `12` (M) |
| Rolling Window | Observations per rolling window     | `21` (D) / `12` (W) / `12` (M)  |
| Cache TTL      | Streamlit `yfinance` cache lifetime | `3600` seconds (1 hour)         |

---

# 10. Project Structure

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
├── docs/
│   ├── PROJECT_SPECIFICATION.md
│   ├── PROJECT_CODING_STANDARDS.md
│   └── adr/
├── AGENTS.md
├── SOFTWARE_DEVELOPMENT_GUIDELINES.md
├── README.md
├── LICENSE
├── uv.lock
└── pyproject.toml
```

---

# 11. Documentation

| Document                                                              | Description                                                         |
| --------------------------------------------------------------------- | ------------------------------------------------------------------- |
| [AI Agent Instructions](AGENTS.md)                                    | Instructions and workflows for AI coding agents.                    |
| [Software Development Guidelines](SOFTWARE_DEVELOPMENT_GUIDELINES.md) | General software engineering principles and practices.              |
| [Project Specification](docs/PROJECT_SPECIFICATION.md)                | Project requirements, scope, architecture, and implementation plan. |
| [Project Coding Standards](docs/PROJECT_CODING_STANDARDS.md)          | Project-specific coding conventions and implementation standards.   |
| [Architecture Decision Records](docs/adr/)                            | Records of significant architectural and technical decisions.       |

---

# 12. Testing & Validation

```bash
pytest --cov=returns_volatility_dashboard --cov-report=term-missing
ruff check .
```

Target: `>85%` coverage on `src/returns_volatility_dashboard/` calculation modules with zero live network calls in unit tests.

---

# 13. Deployment

Target platform: **Streamlit Community Cloud** connected to this GitHub repository, with a custom domain/redirect configured via **Cloudflare**. Exact deployment link and steps will be finalized after deployment.

---

# 14. Limitations

- Not investment advice; strictly educational and analytical.
- Multi-currency equities (e.g., IDR `BBCA.JK` and USD `GOOGL`) are not FX-converted in v1.
- Relies on Yahoo Finance data availability via `yfinance`.

---

# 15. Roadmap

- [ ] v1: Core library, `pytest` suite (`>85%` coverage), Streamlit + Plotly dashboard, public deployment.
- [ ] v2: Correlation matrix, CSV/report export, Sharpe/Sortino ratios, rolling Beta / tracking error.

---

# 16. Contributing

1. Fork the repository.
2. Create a new branch for your changes.
3. Implement changes following `docs/PROJECT_CODING_STANDARDS.md`.
4. Run `uv run pytest` and `uv run ruff check .`.
5. Submit a pull request.

---

# 17. License

This project is distributed under the [MIT](LICENSE) License.

---

# 18. Contact

**Author:** Agra Yuda

- GitHub: https://github.com/agrahub
- Email: hub.agrayuda@gmail.com
