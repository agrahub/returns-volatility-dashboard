"""Unit tests for returns_volatility_dashboard.data.

All tests mock yfinance so zero live network calls are made.
"""

from __future__ import annotations

import inspect
from unittest.mock import patch

import numpy as np
import pandas as pd
import pytest

import returns_volatility_dashboard.data as data_mod
from returns_volatility_dashboard.data import (
    clean_and_resample_prices,
    extract_price_basis,
    fetch_price_history,
    normalize_tickers,
)


@pytest.fixture
def multi_index_raw() -> pd.DataFrame:
    dates = pd.date_range("2025-01-01", periods=4, freq="B")
    cols = pd.MultiIndex.from_product(
        [["Close", "Adj Close"], ["BBCA.JK", "GOOGL"]],
    )
    data = [
        [100.0, 200.0, 99.0, 198.0],
        [102.0, np.nan, 101.0, np.nan],
        [np.nan, 204.0, np.nan, 202.0],
        [105.0, 206.0, 104.0, 204.0],
    ]
    return pd.DataFrame(data, index=dates, columns=cols)


@pytest.fixture
def single_ticker_raw() -> pd.DataFrame:
    dates = pd.date_range("2025-01-01", periods=3, freq="B")
    return pd.DataFrame(
        {"Close": [100.0, 101.0, 102.0], "Adj Close": [99.0, 100.0, 101.0]},
        index=dates,
    )


def test_normalize_tickers_deduplicates_and_uppercases() -> None:
    assert normalize_tickers([" bbca.jk ", "googl", "BBCA.JK", ""]) == [
        "BBCA.JK",
        "GOOGL",
    ]
    with pytest.raises(ValueError, match="At least one valid ticker"):
        normalize_tickers(["  ", ""])


def test_extract_price_basis_multi_and_single(
    multi_index_raw: pd.DataFrame,
    single_ticker_raw: pd.DataFrame,
) -> None:
    adj = extract_price_basis(multi_index_raw, ["BBCA.JK", "GOOGL"], "Adj Close")
    assert list(adj.columns) == ["BBCA.JK", "GOOGL"]
    assert adj.iloc[0]["BBCA.JK"] == 99.0

    close = extract_price_basis(single_ticker_raw, ["^JKSE"], "Close")
    assert list(close.columns) == ["^JKSE"]
    assert close.iloc[0]["^JKSE"] == 100.0


def test_extract_price_basis_fallback_to_close_when_adj_missing() -> None:
    dates = pd.date_range("2025-01-01", periods=2, freq="B")
    raw = pd.DataFrame({"Close": [100.0, 105.0]}, index=dates)
    extracted = extract_price_basis(raw, ["GOOGL"], "Adj Close")
    assert extracted.iloc[-1]["GOOGL"] == 105.0


def test_clean_and_resample_missing_data_drop_vs_ffill(
    multi_index_raw: pd.DataFrame,
) -> None:
    prices = extract_price_basis(multi_index_raw, ["BBCA.JK", "GOOGL"], "Close")

    dropped = clean_and_resample_prices(prices, frequency="D", missing_data="drop")
    assert len(dropped) == 2
    assert not dropped.isna().any().any()

    filled = clean_and_resample_prices(prices, frequency="D", missing_data="ffill")
    assert len(filled) == 4
    assert filled.iloc[1]["GOOGL"] == 200.0
    assert filled.iloc[2]["BBCA.JK"] == 102.0


def test_clean_and_resample_weekly_and_monthly() -> None:
    dates = pd.date_range("2025-01-01", periods=45, freq="B")
    prices = pd.DataFrame(
        {"BBCA.JK": np.linspace(100.0, 144.0, len(dates))},
        index=dates,
    )
    weekly = clean_and_resample_prices(prices, frequency="W", missing_data="drop")
    monthly = clean_and_resample_prices(prices, frequency="M", missing_data="drop")
    assert len(weekly) < len(prices)
    assert len(monthly) < len(weekly)


def test_fetch_price_history_mocked_success(multi_index_raw: pd.DataFrame) -> None:
    with patch(
        "returns_volatility_dashboard.data.yf.download", return_value=multi_index_raw
    ):
        df = fetch_price_history(
            tickers=["BBCA.JK", "GOOGL"],
            start_date="2025-01-01",
            end_date="2025-01-10",
            price_basis="Adj Close",
            frequency="D",
            missing_data="drop",
        )
    assert list(df.columns) == ["BBCA.JK", "GOOGL"]
    assert len(df) == 2


def test_fetch_price_history_invalid_dates_and_empty_response() -> None:
    with pytest.raises(ValueError, match="earlier than end_date"):
        fetch_price_history(["GOOGL"], "2025-02-01", "2025-01-01")

    with (
        patch(
            "returns_volatility_dashboard.data.yf.download", return_value=pd.DataFrame()
        ),
        pytest.raises(ValueError, match="No market data returned"),
    ):
        fetch_price_history(["INVALID"], "2025-01-01", "2025-01-10")


def test_data_module_has_no_ui_imports() -> None:
    source = inspect.getsource(data_mod)
    assert "import streamlit" not in source
    assert "from streamlit" not in source
    assert "import plotly" not in source
    assert "from plotly" not in source


def test_extract_price_basis_edge_cases(multi_index_raw: pd.DataFrame) -> None:
    with pytest.raises(ValueError, match="No market data"):
        extract_price_basis(pd.DataFrame(), ["GOOGL"], "Adj Close")

    with pytest.raises(ValueError, match="price_basis must be one of"):
        extract_price_basis(multi_index_raw, ["GOOGL"], "Open")  # type: ignore[arg-type]

    with pytest.raises(ValueError, match="None of the requested tickers"):
        extract_price_basis(multi_index_raw, ["UNKNOWN"], "Adj Close")

    tz_dates = pd.date_range("2025-01-01", periods=2, freq="B", tz="UTC")
    tz_raw = pd.DataFrame({"Close": [100.0, 101.0]}, index=tz_dates)
    extracted = extract_price_basis(tz_raw, ["GOOGL"], "Close")
    assert isinstance(extracted.index, pd.DatetimeIndex)
    assert extracted.index.tz is None


def test_clean_and_resample_invalid_inputs() -> None:
    dates = pd.date_range("2025-01-01", periods=2, freq="B")
    valid = pd.DataFrame({"GOOGL": [100.0, 101.0]}, index=dates)

    with pytest.raises(ValueError, match="must not be empty"):
        clean_and_resample_prices(pd.DataFrame())

    with pytest.raises(ValueError, match="frequency must be one of"):
        clean_and_resample_prices(valid, frequency="Y")  # type: ignore[arg-type]

    with pytest.raises(ValueError, match="missing_data must be one of"):
        clean_and_resample_prices(valid, missing_data="interpolate")  # type: ignore[arg-type]

    disjoint = pd.DataFrame(
        {"A": [1.0, np.nan], "B": [np.nan, 2.0]},
        index=dates,
    )
    with pytest.raises(ValueError, match="No overlapping price observations"):
        clean_and_resample_prices(disjoint, missing_data="drop")


def test_fetch_price_history_yfinance_exception_raises_runtime_error() -> None:
    with (
        patch(
            "returns_volatility_dashboard.data.yf.download",
            side_effect=ConnectionError("network down"),
        ),
        pytest.raises(RuntimeError, match="Failed to download market data"),
    ):
        fetch_price_history(["GOOGL"], "2025-01-01", "2025-01-10")
