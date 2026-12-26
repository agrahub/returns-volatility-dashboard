"""Unit tests for returns_volatility_dashboard.metrics.

All tests use deterministic synthetic data with tolerance 1e-9 and
zero network calls.
"""

from __future__ import annotations

from typing import cast

import numpy as np
import pandas as pd
import pytest

from returns_volatility_dashboard.metrics import (
    compute_annualized_return,
    compute_annualized_volatility,
    compute_cumulative_returns,
    compute_max_drawdown,
    compute_returns,
    compute_rolling_volatility,
    summarize_metrics,
)

TOL = 1e-9


@pytest.fixture
def sample_prices() -> pd.DataFrame:
    dates = pd.date_range("2025-01-01", periods=5, freq="B")
    return pd.DataFrame(
        {
            "BBCA.JK": [100.0, 110.0, 99.0, 108.9, 119.79],
            "GOOGL": [200.0, 200.0, 220.0, 209.0, 209.0],
        },
        index=dates,
    )


def test_compute_returns_simple_matches_reference(sample_prices: pd.DataFrame) -> None:
    rets = compute_returns(sample_prices, method="simple")
    assert len(rets) == 4
    np.testing.assert_allclose(
        rets["BBCA.JK"].to_numpy(), [0.10, -0.10, 0.10, 0.10], atol=TOL
    )
    np.testing.assert_allclose(
        rets["GOOGL"].to_numpy(), [0.0, 0.10, -0.05, 0.0], atol=TOL
    )


def test_compute_returns_log_matches_reference(sample_prices: pd.DataFrame) -> None:
    rets = compute_returns(sample_prices["BBCA.JK"], method="log")
    expected = np.log([1.10, 0.90, 1.10, 1.10])
    np.testing.assert_allclose(rets.to_numpy(), expected, atol=TOL)


def test_compute_returns_invalid_inputs_raise() -> None:
    with pytest.raises(ValueError, match="empty"):
        compute_returns(pd.DataFrame())

    bad_prices = pd.Series([100.0, 0.0, 105.0])
    with pytest.raises(ValueError, match="strictly positive"):
        compute_returns(bad_prices)

    with pytest.raises(ValueError, match="method must be"):
        compute_returns(pd.Series([100.0, 105.0]), method="invalid")  # type: ignore[arg-type]


def test_compute_cumulative_returns_simple_and_log(sample_prices: pd.DataFrame) -> None:
    simple = compute_returns(sample_prices["BBCA.JK"], method="simple")
    log = compute_returns(sample_prices["BBCA.JK"], method="log")

    cum_simple = compute_cumulative_returns(simple, method="simple")
    cum_log = compute_cumulative_returns(log, method="log")

    expected_final = (119.79 / 100.0) - 1.0
    assert cum_simple.iloc[-1] == pytest.approx(expected_final, abs=TOL)
    assert cum_log.iloc[-1] == pytest.approx(expected_final, abs=TOL)


def test_compute_annualized_return_cagr_simple_and_log(
    sample_prices: pd.DataFrame,
) -> None:
    simple = compute_returns(sample_prices["BBCA.JK"], method="simple")
    log = compute_returns(sample_prices["BBCA.JK"], method="log")

    # With 4 periods and annualization factor 4, CAGR equals total cumulative return.
    expected = (119.79 / 100.0) - 1.0
    assert cast(
        float,
        compute_annualized_return(simple, annualization_factor=4, method="simple"),
    ) == pytest.approx(expected, abs=TOL)
    assert cast(
        float,
        compute_annualized_return(log, annualization_factor=4, method="log"),
    ) == pytest.approx(expected, abs=TOL)


def test_compute_annualized_return_dataframe_and_custom_factor(
    sample_prices: pd.DataFrame,
) -> None:
    simple = compute_returns(sample_prices, method="simple")
    cagr = compute_annualized_return(simple, annualization_factor=252, method="simple")
    expected_bbca = (119.79 / 100.0) ** (252 / 4) - 1.0
    assert cast(float, cagr["BBCA.JK"]) == pytest.approx(expected_bbca, rel=TOL)


def test_compute_annualized_volatility_ddof1(sample_prices: pd.DataFrame) -> None:
    simple = compute_returns(sample_prices["BBCA.JK"], method="simple")
    expected = np.std([0.10, -0.10, 0.10, 0.10], ddof=1) * np.sqrt(252)
    actual = compute_annualized_volatility(simple, annualization_factor=252, ddof=1)
    assert cast(float, actual) == pytest.approx(expected, abs=TOL)


def test_compute_rolling_volatility_window_and_errors(
    sample_prices: pd.DataFrame,
) -> None:
    simple = compute_returns(sample_prices["BBCA.JK"], method="simple")
    rvol = compute_rolling_volatility(
        simple, window=2, annualization_factor=252, ddof=1
    )

    assert pd.isna(rvol.iloc[0])
    expected_second = np.std([0.10, -0.10], ddof=1) * np.sqrt(252)
    assert rvol.iloc[1] == pytest.approx(expected_second, abs=TOL)

    with pytest.raises(ValueError, match="Insufficient observations"):
        compute_rolling_volatility(simple, window=10)

    with pytest.raises(ValueError, match="positive integer"):
        compute_rolling_volatility(simple, window=0)


def test_compute_max_drawdown_matches_reference() -> None:
    # Prices: 100 -> 120 -> 90 (-25% from peak 120) -> 108
    prices = pd.Series([100.0, 120.0, 90.0, 108.0])
    rets = compute_returns(prices, method="simple")
    assert compute_max_drawdown(rets, method="simple") == pytest.approx(-0.25, abs=TOL)


def test_summarize_metrics_dataframe(sample_prices: pd.DataFrame) -> None:
    rets = compute_returns(sample_prices, method="simple")
    summary = summarize_metrics(rets, annualization_factor=252, method="simple")

    assert list(summary.index) == ["BBCA.JK", "GOOGL"]
    assert list(summary.columns) == [
        "cumulative_return",
        "annualized_return",
        "annualized_volatility",
        "max_drawdown",
    ]
    assert summary.loc["BBCA.JK", "cumulative_return"] == pytest.approx(0.1979, abs=TOL)
    assert summary.loc["GOOGL", "max_drawdown"] == pytest.approx(-0.05, abs=TOL)


def test_metrics_module_has_no_ui_imports() -> None:
    import inspect

    import returns_volatility_dashboard.metrics as metrics_mod

    source = inspect.getsource(metrics_mod)
    assert "import streamlit" not in source
    assert "from streamlit" not in source
    assert "import plotly" not in source
    assert "from plotly" not in source
