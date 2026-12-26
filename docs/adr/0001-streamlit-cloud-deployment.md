# ADR 0001: Deploy Dashboard on Streamlit Community Cloud with Cloudflare Domain

- **Status:** Accepted
- **Date:** 2026-12-26
- **Deciders:** Agra Yuda (`agrahub`)

## Context

The project requires a publicly accessible live link within a 1–2 day timeline on a $0 budget, using Streamlit + Plotly and `yfinance`. The original brief considered Cloudflare Workers/Pages, which natively target static assets and edge workers rather than persistent Python servers.

## Decision

Deploy the Streamlit application on **Streamlit Community Cloud** directly from GitHub, and configure a custom domain or redirect through **Cloudflare**.

## Rationale

- Native Python runtime supports Streamlit, `pandas`, `numpy`, `plotly`, and `yfinance` with minimal setup.
- Meets the $0 budget and 1–2 day turnaround.
- Avoids browser CORS restrictions and Pyodide package compatibility issues associated with running `yfinance` in `stlite` (WebAssembly).

## Consequences

- **Positive:** Fast, reliable deployment; automatic redeploys from GitHub; keeps Cloudflare in the DNS/domain layer.
- **Negative:** Streamlit Community Cloud apps sleep after inactivity and require a brief cold-start wake-up.