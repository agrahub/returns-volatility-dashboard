"""Streamlit UI entry point for Returns Volatility Dashboard."""

from __future__ import annotations

from datetime import date, timedelta

import pandas as pd
import streamlit as st

from returns_volatility_dashboard.charts import (
    build_cumulative_returns_chart,
    build_price_chart,
    build_returns_chart,
    build_returns_histogram,
    build_rolling_volatility_chart,
)
from returns_volatility_dashboard.data import (
    Frequency,
    MissingDataPolicy,
    PriceBasis,
    fetch_price_history,
    normalize_tickers,
)
from returns_volatility_dashboard.metrics import (
    DEFAULT_ANNUALIZATION_FACTORS,
    DEFAULT_ROLLING_WINDOWS,
    ReturnMethod,
    compute_cumulative_returns,
    compute_returns,
    compute_rolling_volatility,
    summarize_metrics,
)

DEFAULT_TICKERS = "BBCA.JK, GOOGL"
DEFAULT_BENCHMARK = "^JKSE"


@st.cache_data(ttl=3600, show_spinner="Fetching market data...")
def _load_cached_prices(
    tickers: tuple[str, ...],
    start_date: date,
    end_date: date,
    price_basis: PriceBasis,
    frequency: Frequency,
    missing_data: MissingDataPolicy,
) -> pd.DataFrame:
    return fetch_price_history(
        tickers=list(tickers),
        start_date=start_date,
        end_date=end_date,
        price_basis=price_basis,
        frequency=frequency,
        missing_data=missing_data,
    )


def main() -> None:
    st.set_page_config(
        page_title="Returns Volatility Dashboard",
        page_icon="📈",
        layout="wide",
    )

    st.title("Returns Volatility Dashboard")
    st.caption(
        "Transparent, configurable historical return and volatility analysis. "
        "Educational & analytical use only — not investment advice."
    )

    with st.sidebar:
        st.header("Parameters")

        raw_tickers = st.text_input(
            "Equity Tickers (comma-separated)",
            value=DEFAULT_TICKERS,
            help="Any valid yfinance ticker symbol (e.g., BBCA.JK, GOOGL, MSFT).",
        )
        raw_benchmark = st.text_input(
            "Benchmark Ticker",
            value=DEFAULT_BENCHMARK,
            help="Reference index ticker (e.g., ^JKSE, ^GSPC).",
        )

        today = date.today()
        default_start = today - timedelta(days=365 * 3)
        start_date = st.date_input("Start Date", value=default_start)
        end_date = st.date_input("End Date", value=today)

        st.subheader("Methodology")
        frequency_label_map: dict[str, Frequency] = {
            "Daily": "D",
            "Weekly": "W",
            "Monthly": "M",
        }
        freq_choice = st.selectbox("Data Frequency", list(frequency_label_map), index=0)
        frequency: Frequency = frequency_label_map[freq_choice]

        price_basis: PriceBasis = st.selectbox(
            "Price Basis",
            ["Adj Close", "Close"],
            index=0,
        )
        missing_data: MissingDataPolicy = st.selectbox(
            "Missing Data Alignment",
            ["drop", "ffill"],
            index=0,
            help=(
                "'drop' keeps only dates present for all tickers (inner join). "
                "'ffill' forward-fills holidays across the union date index."
            ),
        )
        return_method: ReturnMethod = st.selectbox(
            "Return Type",
            ["simple", "log"],
            index=0,
        )

        default_ann = DEFAULT_ANNUALIZATION_FACTORS[frequency]
        annualization_factor = int(
            st.number_input(
                "Annualization Factor (periods/year)",
                min_value=1,
                max_value=366,
                value=default_ann,
                step=1,
            )
        )

        default_window = DEFAULT_ROLLING_WINDOWS[frequency]
        rolling_window = int(
            st.number_input(
                "Rolling Volatility Window (observations)",
                min_value=2,
                max_value=500,
                value=default_window,
                step=1,
            )
        )

    try:
        ticker_list = [t for t in raw_tickers.split(",") if t.strip()]
        if raw_benchmark.strip():
            ticker_list.append(raw_benchmark.strip())
        symbols = tuple(normalize_tickers(ticker_list))

        prices = _load_cached_prices(
            tickers=symbols,
            start_date=start_date,
            end_date=end_date,
            price_basis=price_basis,
            frequency=frequency,
            missing_data=missing_data,
        )
        returns = compute_returns(prices, method=return_method)
        cum_returns = compute_cumulative_returns(returns, method=return_method)
        summary = summarize_metrics(
            returns,
            annualization_factor=annualization_factor,
            method=return_method,
            ddof=1,
        )
    except Exception as exc:
        st.error(f"Could not compute dashboard metrics: {exc}")
        return

    st.subheader("Summary Metrics")
    cols = st.columns(len(summary.index))
    for col_widget, ticker in zip(cols, summary.index, strict=False):
        with col_widget:
            st.markdown(f"**{ticker}**")
            st.metric(
                "Annualized Return (CAGR)",
                f"{summary.loc[ticker, 'annualized_return']:.2%}",
            )
            st.metric(
                "Annualized Volatility",
                f"{summary.loc[ticker, 'annualized_volatility']:.2%}",
            )
            st.metric(
                "Max Drawdown",
                f"{summary.loc[ticker, 'max_drawdown']:.2%}",
            )

    with st.expander("View Summary Table", expanded=False):
        formatted = summary.map(lambda x: f"{x:.2%}")
        st.dataframe(formatted, width="stretch")

    tab_prices, tab_cum, tab_ret, tab_vol, tab_hist = st.tabs(
        [
            "Prices",
            "Cumulative Returns",
            "Period Returns",
            "Rolling Volatility",
            "Distribution",
        ]
    )

    with tab_prices:
        st.plotly_chart(
            build_price_chart(prices, price_basis=price_basis),
            width="stretch",
        )
    with tab_cum:
        st.plotly_chart(
            build_cumulative_returns_chart(cum_returns, method=return_method),
            width="stretch",
        )
    with tab_ret:
        st.plotly_chart(
            build_returns_chart(returns, method=return_method),
            width="stretch",
        )
    with tab_vol:
        try:
            rolling_vol = compute_rolling_volatility(
                returns,
                window=rolling_window,
                annualization_factor=annualization_factor,
                ddof=1,
            )
            st.plotly_chart(
                build_rolling_volatility_chart(
                    rolling_vol,
                    window=rolling_window,
                    frequency_label=f"{freq_choice.lower()} periods",
                ),
                width="stretch",
            )
        except ValueError as exc:
            st.warning(str(exc))
    with tab_hist:
        st.plotly_chart(
            build_returns_histogram(returns, method=return_method),
            width="stretch",
        )


if __name__ == "__main__":
    main()
