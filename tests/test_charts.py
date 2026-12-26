"""Smoke tests for returns_volatility_dashboard.charts."""

from __future__ import annotations

from typing import Any, cast

import pandas as pd
import plotly.graph_objects as go
import pytest

from returns_volatility_dashboard.charts import (
    build_cumulative_returns_chart,
    build_price_chart,
    build_returns_chart,
    build_returns_histogram,
    build_rolling_volatility_chart,
)


@pytest.fixture
def sample_chart_data() -> pd.DataFrame:
    dates = pd.date_range("2025-01-01", periods=5, freq="B")
    return pd.DataFrame(
        {
            "BBCA.JK": [100.0, 102.0, 101.0, 105.0, 107.0],
            "GOOGL": [180.0, 182.0, 184.0, 181.0, 185.0],
            "^JKSE": [7000.0, 7050.0, 7020.0, 7100.0, 7150.0],
        },
        index=dates,
    )


def test_build_price_chart_returns_figure_with_traces(
    sample_chart_data: pd.DataFrame,
) -> None:
    fig = build_price_chart(sample_chart_data, price_basis="Adj Close")
    traces = cast(tuple[Any, ...], fig.data)
    assert isinstance(fig, go.Figure)
    assert len(traces) == 3
    assert [trace.name for trace in traces] == ["BBCA.JK", "GOOGL", "^JKSE"]


def test_build_returns_chart_returns_figure_with_traces(
    sample_chart_data: pd.DataFrame,
) -> None:
    returns = sample_chart_data.pct_change().dropna()
    fig = build_returns_chart(returns, method="simple")
    traces = cast(tuple[Any, ...], fig.data)
    assert isinstance(fig, go.Figure)
    assert len(traces) == 3


def test_build_cumulative_returns_chart_returns_figure_with_traces(
    sample_chart_data: pd.DataFrame,
) -> None:
    cum_returns = (1.0 + sample_chart_data.pct_change().dropna()).cumprod() - 1.0
    fig = build_cumulative_returns_chart(cum_returns, method="simple")
    traces = cast(tuple[Any, ...], fig.data)
    assert isinstance(fig, go.Figure)
    assert len(traces) == 3


def test_build_rolling_volatility_chart_returns_figure_with_traces(
    sample_chart_data: pd.DataFrame,
) -> None:
    rolling_vol = pd.DataFrame(
        sample_chart_data.pct_change().dropna().rolling(window=2).std()
    )
    fig = build_rolling_volatility_chart(
        rolling_vol, window=2, frequency_label="daily periods"
    )
    traces = cast(tuple[Any, ...], fig.data)
    assert isinstance(fig, go.Figure)
    assert len(traces) == 3


def test_build_returns_histogram_returns_figure_with_traces(
    sample_chart_data: pd.DataFrame,
) -> None:
    returns = sample_chart_data.pct_change().dropna()
    fig = build_returns_histogram(returns, method="log", nbins=10)
    traces = cast(tuple[Any, ...], fig.data)
    assert isinstance(fig, go.Figure)
    assert len(traces) == 3
    assert all(isinstance(trace, go.Histogram) for trace in traces)
