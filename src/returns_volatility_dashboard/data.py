"""Market data retrieval, cleaning, resampling, and date alignment.

All external yfinance interactions are isolated in this module.
It has zero dependencies on streamlit or plotly.
"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date
from typing import Literal

import pandas as pd
import yfinance as yf

PriceBasis = Literal["Close", "Adj Close"]
MissingDataPolicy = Literal["drop", "ffill"]
Frequency = Literal["D", "W", "M", "ME"]

_VALID_PRICE_BASES = ("Close", "Adj Close")
_VALID_MISSING_POLICIES = ("drop", "ffill")
_RESAMPLE_MAP: dict[str, str] = {
    "D": "D",
    "W": "W",
    "M": "ME",
    "ME": "ME",
}


def normalize_tickers(tickers: Sequence[str]) -> list[str]:
    """Strip, uppercase, and deduplicate ticker symbols while preserving order."""
    cleaned: list[str] = []
    seen: set[str] = set()
    for raw in tickers:
        symbol = raw.strip().upper()
        if symbol and symbol not in seen:
            cleaned.append(symbol)
            seen.add(symbol)
    if not cleaned:
        raise ValueError("At least one valid ticker symbol must be provided.")
    return cleaned


def extract_price_basis(
    raw_data: pd.DataFrame,
    tickers: Sequence[str],
    price_basis: PriceBasis = "Adj Close",
) -> pd.DataFrame:
    """Extract a single price column per ticker from a yfinance DataFrame.

    Handles both single-ticker flat columns and multi-ticker MultiIndex columns.
    Falls back to ``Close`` if ``Adj Close`` is unavailable (e.g., when
    ``yfinance`` returns ``auto_adjust=True`` data).
    """
    if raw_data.empty:
        raise ValueError(
            "No market data was returned for the requested tickers and dates."
        )
    if price_basis not in _VALID_PRICE_BASES:
        raise ValueError(
            f"price_basis must be one of {_VALID_PRICE_BASES}, got {price_basis!r}."
        )

    symbols = normalize_tickers(tickers)

    if isinstance(raw_data.columns, pd.MultiIndex):
        level_0 = raw_data.columns.get_level_values(0)
        selected_basis = price_basis
        if selected_basis not in level_0:
            if selected_basis == "Adj Close" and "Close" in level_0:
                selected_basis = "Close"
            else:
                raise ValueError(
                    f"Column {price_basis!r} not found in downloaded data."
                )
        prices = raw_data[selected_basis].copy()
        available = [sym for sym in symbols if sym in prices.columns]
        if not available:
            raise ValueError(
                f"None of the requested tickers {symbols} "
                "were found in downloaded data."
            )
        prices = prices[available]
    else:
        selected_basis = price_basis
        if selected_basis not in raw_data.columns:
            if selected_basis == "Adj Close" and "Close" in raw_data.columns:
                selected_basis = "Close"
            else:
                raise ValueError(
                    f"Column {price_basis!r} not found in downloaded data."
                )
        series = raw_data[selected_basis].copy()
        prices = series.to_frame(name=symbols[0])

    # Drop columns that are entirely NaN (typically invalid/unknown tickers).
    prices = pd.DataFrame(prices).dropna(axis=1, how="all")
    if prices.empty:
        raise ValueError(f"No valid price observations found for tickers {symbols}.")

    index = pd.DatetimeIndex(pd.to_datetime(prices.index))
    if index.tz is not None:
        index = index.tz_localize(None)
    prices.index = index
    return prices.sort_index()


def clean_and_resample_prices(
    prices: pd.DataFrame,
    frequency: Frequency = "D",
    missing_data: MissingDataPolicy = "drop",
) -> pd.DataFrame:
    """Resample prices to the requested frequency and align missing observations.

    Parameters
    ----------
    prices : pd.DataFrame
        Historical prices indexed by datetime with one column per ticker.
    frequency : {"D", "W", "M", "ME"}, default "D"
        Target sampling frequency. Weekly and monthly use period-end last price.
    missing_data : {"drop", "ffill"}, default "drop"
        Cross-ticker alignment policy:
        - ``"drop"`` removes any row containing a missing value (inner alignment).
        - ``"ffill"`` forward-fills missing observations across the union index,
          then drops any leading rows that remain NaN before the first observation.
    """
    if prices.empty:
        raise ValueError("Price DataFrame must not be empty.")
    if frequency not in _RESAMPLE_MAP:
        raise ValueError(
            f"frequency must be one of {tuple(_RESAMPLE_MAP)}, got {frequency!r}."
        )
    if missing_data not in _VALID_MISSING_POLICIES:
        raise ValueError(
            f"missing_data must be one of {_VALID_MISSING_POLICIES}, "
            f"got {missing_data!r}."
        )

    df = prices.copy().sort_index()
    if missing_data == "ffill":
        df = df.ffill().dropna(how="any")
    else:
        df = df.dropna(how="any")

    if df.empty:
        raise ValueError(
            "No overlapping price observations remain "
            "after applying missing-data rules."
        )

    rule = _RESAMPLE_MAP[frequency]
    if rule != "D":
        df = df.resample(rule).last().dropna(how="any")

    if df.empty:
        raise ValueError(
            f"No price observations remain after resampling to frequency {frequency!r}."
        )

    return df


def fetch_price_history(
    tickers: Sequence[str],
    start_date: date | str,
    end_date: date | str,
    price_basis: PriceBasis = "Adj Close",
    frequency: Frequency = "D",
    missing_data: MissingDataPolicy = "drop",
) -> pd.DataFrame:
    """Download, extract, align, and resample historical prices via yfinance."""
    symbols = normalize_tickers(tickers)
    start_ts = pd.to_datetime(start_date)
    end_ts = pd.to_datetime(end_date)

    if start_ts >= end_ts:
        raise ValueError("start_date must be earlier than end_date.")

    auto_adjust = price_basis == "Adj Close"
    try:
        raw_data = yf.download(
            tickers=symbols,
            start=start_ts.strftime("%Y-%m-%d"),
            end=end_ts.strftime("%Y-%m-%d"),
            auto_adjust=auto_adjust,
            progress=False,
            threads=True,
        )
    except Exception as exc:
        raise RuntimeError(
            f"Failed to download market data for {symbols}: {exc}"
        ) from exc

    if raw_data is None or raw_data.empty:
        raise ValueError(
            f"No market data returned for {symbols} between "
            f"{start_ts.date()} and {end_ts.date()}."
        )

    prices = extract_price_basis(raw_data, tickers=symbols, price_basis=price_basis)
    return clean_and_resample_prices(
        prices,
        frequency=frequency,
        missing_data=missing_data,
    )
