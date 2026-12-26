# PROJECT CODING STANDARDS

## 1. Document Control

| Field            | Description                  |
| ---------------- | ---------------------------- |
| Document Name    | Project Coding Standards     |
| Project Name     | Returns Volatility Dashboard |
| Document Version | 1.0.0                        |
| Status           | Draft                        |
| Last Updated     | 2026-12-26                   |
| Maintained By    | Agra Yuda                    |

## 2. Purpose and Scope

### 2.1 Purpose

Define Python, framework, formatting, dependency, and testing conventions specific to `returns-volatility-dashboard` to maintain consistency, readability, and maintainability.

### 2.2 Applicability

Applies to all source code in `src/returns_volatility_dashboard/`, tests in `tests/`, and project configuration files.

### 2.3 Relationship with Other Documents

| Document                             | Responsibility                                  |
| ------------------------------------ | ----------------------------------------------- |
| `AGENTS.md`                          | Instructions and workflow for AI coding agents. |
| `SOFTWARE_DEVELOPMENT_GUIDELINES.md` | General software engineering principles.        |
| `docs/PROJECT_SPECIFICATION.md`      | Project requirements and specifications.        |
| `README.md`                          | Project overview, setup, and usage.             |
| `docs/adr/`                          | Architectural and technical decision records.   |

## 3. General Coding Conventions

### 3.1 Naming Conventions

| Element         | Convention         | Example                        |
| --------------- | ------------------ | ------------------------------ |
| Variables       | `snake_case`       | `rolling_window`               |
| Constants       | `UPPER_SNAKE_CASE` | `DEFAULT_ANNUALIZATION_FACTOR` |
| Functions       | `snake_case`       | `compute_rolling_volatility`   |
| Classes         | `PascalCase`       | `ReturnMethod`                 |
| Modules / Files | `snake_case.py`    | `metrics.py`                   |
| Packages        | `snake_case`       | `returns_volatility_dashboard` |

### 3.2 Formatting and Style

Formatting and import sorting are enforced by **`ruff`** configured in `pyproject.toml`:

- Indentation: 4 spaces (PEP 8).
- Maximum line length: 88 characters (Ruff default).
- Quote style: Double quotes (`"`).
- Import organization: Standard library, third-party, local package (`ruff` rule set `I`).

### 3.3 Comments and Documentation

- Document all public functions in `data.py`, `metrics.py`, and `charts.py` using NumPy- or Google-style docstrings (parameters, return types, exceptions, and units).
- Explain non-obvious quantitative conventions (e.g., `ddof=1`, log vs. simple compounding).
- Avoid redundant comments restating obvious code.

## 4. Language-Specific Standards

### 4.1 Python

**Version and Compatibility**

- Required language version: Python `>=3.12` (local dev: Python 3.14).

**Coding Conventions**

- Use explicit type annotations on all public function signatures (`from __future__ import annotations` where helpful).
- Prefer pure, vectorized `pandas` / `numpy` operations over explicit Python loops for time-series calculations.
- Raise explicit exceptions (`ValueError`, `RuntimeError`) with actionable messages rather than returning silent `None` on invalid inputs.

**Code Quality Tools**

- Linter & Formatter: `ruff check` and `ruff format` (configured in `pyproject.toml`).
- Type Checker: `pyright` (run via `uv run pyright`).
- Pre-commit Hooks: `pre-commit` configured in `.pre-commit-config.yaml` to run `ruff-check`, `ruff-format`, and `pyright` before commits (install locally with `uv run pre-commit install`).

## 5. Framework and Library Conventions

### 5.1 `pandas` & `numpy`

- Avoid chained assignment (`SettingWithCopyWarning`); return new `DataFrame`/`Series` objects rather than mutating caller inputs in place.
- Explicitly specify `ddof=1` when computing sample standard deviation for clarity.

### 5.2 `yfinance`

- Handle both single-ticker and multi-ticker column structures (including `MultiIndex` returned by newer `yfinance` versions) inside `data.py`.
- Isolate all `yfinance` calls inside `data.py`; never invoke `yfinance` directly from `metrics.py` or `charts.py`.

### 5.3 `streamlit` & `plotly`

- Keep `streamlit` code strictly inside `app.py`.
- Wrap `yfinance` fetches with `@st.cache_data(ttl=3600)`.
- Build Plotly `go.Figure` objects inside `charts.py` and pass them to `st.plotly_chart(...)` in `app.py`.

## 6. Code Organization and Dependency Conventions

### 6.1 Module and Component Conventions

- `data.py` and `metrics.py` MUST NOT import `streamlit` or `plotly`.
- Keep modules focused on a single layer: data retrieval (`data.py`), math (`metrics.py`), charts (`charts.py`), UI (`app.py`).

### 6.2 Dependency Conventions

- Dependencies are managed via uv and locked in uv.lock (committed to Git for reproducibility).
- Declare runtime and dev dependencies in `pyproject.toml`.
- Do not introduce new third-party packages without clear justification.

## 7. Error Handling and Logging Conventions

- Validate inputs at module boundaries (empty ticker lists, invalid date ranges, non-positive windows or annualization factors).
- Surface user-facing errors cleanly in Streamlit via `st.error()` / `st.warning()` instead of raw tracebacks.
- Do not swallow unexpected exceptions silently.

## 8. Testing Code Conventions

### 8.1 Test Organization

- Test directory: `tests/` mirroring `src/returns_volatility_dashboard/` modules (`test_data.py`, `test_metrics.py`).
- Test functions named `test_<unit>_<scenario>_<expected>()`.
- Shared synthetic DataFrames and mock responses placed in `tests/conftest.py`.

### 8.2 Test Implementation

- Unit tests MUST be deterministic and MUST NOT make live network calls to `yfinance`.
- Verify numerical results using `pytest.approx` or `np.testing.assert_allclose` with tolerance `1e-9`.
- Run coverage via `pytest --cov=returns_volatility_dashboard --cov-report=term-missing`.

## 9. Project-Specific Implementation Restrictions

- Do not hardcode ticker symbols or annualization factors inside `metrics.py`; pass them as parameters with documented defaults.
- Do not mix UI widgets into calculation modules.
- Do not bypass `ruff` warnings globally without documented justification.

## 10. Exceptions and Deviations

Deviations require clear justification and, for significant architectural deviations, an ADR in `docs/adr/`.

## 11. References and Supporting Materials

| Reference          | Description                                                                 |
| ------------------ | --------------------------------------------------------------------------- |
| PEP 8              | Python style guide.                                                         |
| Ruff Documentation | Linter and formatter configuration reference.                               |
| `pyproject.toml`   | Authoritative tool and dependency configuration (to be created in Phase 7). |

## 12. Document Revision History

| Version | Date       | Changes          | Author    |
| ------- | ---------- | ---------------- | --------- |
| 1.0.0   | 2026-12-26 | Initial document | Agra Yuda |
