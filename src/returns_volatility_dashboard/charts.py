"""Reusable Plotly figure builders for Returns Volatility Dashboard.

This module is strictly decoupled from Streamlit and returns
plotly.graph_objects.Figure instances ready for rendering or export.
"""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go


def _apply_base_layout(
    fig: go.Figure,
    title: str,
    yaxis_title: str,
    yaxis_tickformat: str | None = None,
) -> go.Figure:
    fig.update_layout(
        title=title,
        xaxis_title="Date",
        yaxis_title=yaxis_title,
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=40, r=20, t=60, b=40),
        template="plotly_white",
    )
    if yaxis_tickformat is not None:
        fig.update_yaxes(tickformat=yaxis_tickformat)
    return fig


def build_price_chart(
    prices: pd.DataFrame,
    price_basis: str = "Adj Close",
) -> go.Figure:
    """Build an interactive historical price line chart."""
    fig = go.Figure()
    for col in prices.columns:
        fig.add_trace(
            go.Scatter(
                x=prices.index,
                y=prices[col],
                mode="lines",
                name=str(col),
            )
        )
    return _apply_base_layout(
        fig,
        title=f"Historical Prices ({price_basis})",
        yaxis_title="Price (native currency)",
    )


def build_returns_chart(
    returns: pd.DataFrame,
    method: str = "simple",
) -> go.Figure:
    """Build an interactive period returns line chart."""
    fig = go.Figure()
    for col in returns.columns:
        fig.add_trace(
            go.Scatter(
                x=returns.index,
                y=returns[col],
                mode="lines",
                name=str(col),
            )
        )
    fig.add_hline(y=0.0, line_dash="dash", line_color="gray", opacity=0.6)
    return _apply_base_layout(
        fig,
        title=f"Period Returns ({method.capitalize()})",
        yaxis_title="Return",
        yaxis_tickformat=".1%",
    )


def build_cumulative_returns_chart(
    cumulative_returns: pd.DataFrame,
    method: str = "simple",
) -> go.Figure:
    """Build an interactive cumulative returns line chart."""
    fig = go.Figure()
    for col in cumulative_returns.columns:
        fig.add_trace(
            go.Scatter(
                x=cumulative_returns.index,
                y=cumulative_returns[col],
                mode="lines",
                name=str(col),
            )
        )
    fig.add_hline(y=0.0, line_dash="dash", line_color="gray", opacity=0.6)
    return _apply_base_layout(
        fig,
        title=f"Cumulative Returns ({method.capitalize()})",
        yaxis_title="Cumulative Return",
        yaxis_tickformat=".1%",
    )


def build_rolling_volatility_chart(
    rolling_vol: pd.DataFrame,
    window: int,
    frequency_label: str = "periods",
) -> go.Figure:
    """Build an interactive rolling annualized volatility line chart."""
    fig = go.Figure()
    for col in rolling_vol.columns:
        fig.add_trace(
            go.Scatter(
                x=rolling_vol.index,
                y=rolling_vol[col],
                mode="lines",
                name=str(col),
            )
        )
    return _apply_base_layout(
        fig,
        title=f"Rolling Annualized Volatility ({window} {frequency_label})",
        yaxis_title="Annualized Volatility",
        yaxis_tickformat=".1%",
    )


def build_returns_histogram(
    returns: pd.DataFrame,
    method: str = "simple",
    nbins: int = 40,
) -> go.Figure:
    """Build an overlaid histogram of period returns."""
    fig = go.Figure()
    for col in returns.columns:
        fig.add_trace(
            go.Histogram(
                x=returns[col].dropna(),
                name=str(col),
                opacity=0.6,
                nbinsx=nbins,
            )
        )
    fig.update_layout(
        title=f"Returns Distribution ({method.capitalize()})",
        xaxis_title="Period Return",
        yaxis_title="Frequency",
        barmode="overlay",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=40, r=20, t=60, b=40),
        template="plotly_white",
    )
    fig.update_xaxes(tickformat=".1%")
    return fig
