"""Pure quantitative return and volatility calculations.

This module is strictly decoupled from UI and visualization frameworks
and performs vectorized calculations using pandas and numpy.
"""

from __future__ import annotations

from typing import Literal, cast, overload

import numpy as np
import pandas as pd

ReturnMethod = Literal["simple", "log"]

DEFAULT_ANNUALIZATION_FACTORS: dict[str, int] = {
    "D": 252,
    "W": 52,
    "M": 12,
    "ME": 12,
}

DEFAULT_ROLLING_WINDOWS: dict[str, int] = {
    "D": 21,
    "W": 12,
    "M": 12,
    "ME": 12,
}


def _validate_positive_int(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer, got {value!r}.")


def _validate_prices(prices: pd.DataFrame | pd.Series) -> None:
    if prices.empty:
        raise ValueError("Price data must not be empty.")
    has_non_positive = (
        bool((prices <= 0).any().any())
        if isinstance(prices, pd.DataFrame)
        else bool((prices <= 0).any())
    )
    if has_non_positive:
        raise ValueError("Prices must be strictly positive to compute returns.")


def _validate_method(method: str) -> None:
    if method not in ("simple", "log"):
        raise ValueError(f"method must be 'simple' or 'log', got {method!r}.")


@overload
def compute_returns(
    prices: pd.DataFrame,
    method: ReturnMethod = "simple",
) -> pd.DataFrame: ...


@overload
def compute_returns(
    prices: pd.Series,
    method: ReturnMethod = "simple",
) -> pd.Series: ...


def compute_returns(
    prices: pd.DataFrame | pd.Series,
    method: ReturnMethod = "simple",
) -> pd.DataFrame | pd.Series:
    """Compute period returns from a price Series or DataFrame."""
    _validate_prices(prices)
    _validate_method(method)

    if method == "simple":
        returns = prices.pct_change()
    else:
        raw_log = np.log(prices / prices.shift(1))
        returns = (
            pd.DataFrame(raw_log, index=prices.index, columns=prices.columns)
            if isinstance(prices, pd.DataFrame)
            else pd.Series(raw_log, index=prices.index, name=prices.name)
        )

    return returns.dropna(how="all")


@overload
def compute_cumulative_returns(
    returns: pd.DataFrame,
    method: ReturnMethod = "simple",
) -> pd.DataFrame: ...


@overload
def compute_cumulative_returns(
    returns: pd.Series,
    method: ReturnMethod = "simple",
) -> pd.Series: ...


def compute_cumulative_returns(
    returns: pd.DataFrame | pd.Series,
    method: ReturnMethod = "simple",
) -> pd.DataFrame | pd.Series:
    """Compute cumulative return series over time."""
    if returns.empty:
        raise ValueError("Returns data must not be empty.")
    _validate_method(method)

    if method == "simple":
        return (1.0 + returns).cumprod() - 1.0

    raw_cum = np.exp(returns.cumsum()) - 1.0
    if isinstance(returns, pd.DataFrame):
        return pd.DataFrame(raw_cum, index=returns.index, columns=returns.columns)
    return pd.Series(raw_cum, index=returns.index, name=returns.name)


@overload
def compute_wealth_index(
    returns: pd.DataFrame,
    method: ReturnMethod = "simple",
    initial_value: float = 1.0,
) -> pd.DataFrame: ...


@overload
def compute_wealth_index(
    returns: pd.Series,
    method: ReturnMethod = "simple",
    initial_value: float = 1.0,
) -> pd.Series: ...


def compute_wealth_index(
    returns: pd.DataFrame | pd.Series,
    method: ReturnMethod = "simple",
    initial_value: float = 1.0,
) -> pd.DataFrame | pd.Series:
    """Compute cumulative wealth index starting from ``initial_value``."""
    return initial_value * (1.0 + compute_cumulative_returns(returns, method=method))


@overload
def compute_annualized_return(
    returns: pd.Series,
    annualization_factor: int = 252,
    method: ReturnMethod = "simple",
) -> float: ...


@overload
def compute_annualized_return(
    returns: pd.DataFrame,
    annualization_factor: int = 252,
    method: ReturnMethod = "simple",
) -> pd.Series: ...


def compute_annualized_return(
    returns: pd.DataFrame | pd.Series,
    annualization_factor: int = 252,
    method: ReturnMethod = "simple",
) -> pd.Series | float:
    """Compute geometric annualized return (CAGR)."""
    if returns.empty:
        raise ValueError("Returns data must not be empty.")
    _validate_positive_int(annualization_factor, "annualization_factor")
    _validate_method(method)

    if isinstance(returns, pd.Series):
        clean = returns.dropna()
        if clean.empty:
            raise ValueError("Returns series contains no valid observations.")
        total_cum = (
            float((1.0 + clean).prod() - 1.0)
            if method == "simple"
            else float(np.exp(clean.sum()) - 1.0)
        )
        return float((1.0 + total_cum) ** (annualization_factor / len(clean)) - 1.0)

    results: dict[str, float] = {}
    for col in returns.columns:
        clean = returns[col].dropna()
        if clean.empty:
            results[str(col)] = float("nan")
            continue
        total_cum = (
            cast(float, (1.0 + clean).prod()) - 1.0
            if method == "simple"
            else float(np.exp(cast(float, clean.sum())) - 1.0)
        )
        results[str(col)] = float(
            (1.0 + total_cum) ** (annualization_factor / len(clean)) - 1.0
        )
    return pd.Series(results, name="annualized_return")


@overload
def compute_annualized_volatility(
    returns: pd.Series,
    annualization_factor: int = 252,
    ddof: int = 1,
) -> float: ...


@overload
def compute_annualized_volatility(
    returns: pd.DataFrame,
    annualization_factor: int = 252,
    ddof: int = 1,
) -> pd.Series: ...


def compute_annualized_volatility(
    returns: pd.DataFrame | pd.Series,
    annualization_factor: int = 252,
    ddof: int = 1,
) -> pd.Series | float:
    """Compute annualized volatility using sample standard deviation (ddof=1)."""
    if returns.empty:
        raise ValueError("Returns data must not be empty.")
    _validate_positive_int(annualization_factor, "annualization_factor")

    scale = float(np.sqrt(annualization_factor))
    if isinstance(returns, pd.Series):
        return cast(float, returns.std(ddof=ddof)) * scale
    return cast(pd.Series, returns.std(ddof=ddof) * scale).rename(
        "annualized_volatility"
    )


@overload
def compute_rolling_volatility(
    returns: pd.DataFrame,
    window: int = 21,
    annualization_factor: int = 252,
    ddof: int = 1,
) -> pd.DataFrame: ...


@overload
def compute_rolling_volatility(
    returns: pd.Series,
    window: int = 21,
    annualization_factor: int = 252,
    ddof: int = 1,
) -> pd.Series: ...


def compute_rolling_volatility(
    returns: pd.DataFrame | pd.Series,
    window: int = 21,
    annualization_factor: int = 252,
    ddof: int = 1,
) -> pd.DataFrame | pd.Series:
    """Compute rolling annualized volatility over ``window`` observations."""
    if returns.empty:
        raise ValueError("Returns data must not be empty.")
    _validate_positive_int(window, "window")
    _validate_positive_int(annualization_factor, "annualization_factor")

    if len(returns) < window:
        raise ValueError(
            f"Insufficient observations ({len(returns)}) for rolling window ({window})."
        )

    return returns.rolling(window=window).std(ddof=ddof) * float(
        np.sqrt(annualization_factor)
    )


@overload
def compute_max_drawdown(
    returns: pd.Series,
    method: ReturnMethod = "simple",
) -> float: ...


@overload
def compute_max_drawdown(
    returns: pd.DataFrame,
    method: ReturnMethod = "simple",
) -> pd.Series: ...


def compute_max_drawdown(
    returns: pd.DataFrame | pd.Series,
    method: ReturnMethod = "simple",
) -> pd.Series | float:
    """Compute maximum drawdown (most negative peak-to-trough decline)."""
    if isinstance(returns, pd.Series):
        wealth = compute_wealth_index(returns, method=method, initial_value=1.0)
        drawdowns = (wealth / wealth.cummax()) - 1.0
        return float(drawdowns.min())

    wealth_df = compute_wealth_index(returns, method=method, initial_value=1.0)
    drawdowns_df = (wealth_df / wealth_df.cummax()) - 1.0
    return cast(pd.Series, drawdowns_df.min()).rename("max_drawdown")


def summarize_metrics(
    returns: pd.DataFrame,
    annualization_factor: int = 252,
    method: ReturnMethod = "simple",
    ddof: int = 1,
) -> pd.DataFrame:
    """Return a summary table of core metrics for each ticker column."""
    if not isinstance(returns, pd.DataFrame):
        raise TypeError("returns must be a pandas DataFrame.")
    if returns.empty:
        raise ValueError("Returns data must not be empty.")

    cum_ret = compute_cumulative_returns(returns, method=method).iloc[-1]
    ann_ret = compute_annualized_return(
        returns, annualization_factor=annualization_factor, method=method
    )
    ann_vol = compute_annualized_volatility(
        returns, annualization_factor=annualization_factor, ddof=ddof
    )
    mdd = compute_max_drawdown(returns, method=method)

    return pd.DataFrame(
        {
            "cumulative_return": cum_ret,
            "annualized_return": ann_ret,
            "annualized_volatility": ann_vol,
            "max_drawdown": mdd,
        }
    )
