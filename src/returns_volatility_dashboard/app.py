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


def _render_glossary_tab() -> None:
    """Render plain-English explanations and exact formulas."""
    st.markdown(
        "Use this tab as a quick reference for how every number and chart "
        "in the dashboard is calculated."
    )

    st.subheader("1. Price Basis & Alignment")
    st.markdown(
        "- **Adjusted Close (`Adj Close`):** Historical price adjusted for "
        "stock splits and dividends, giving a truer picture of total "
        "shareholder return.\n"
        "- **Raw Close (`Close`):** The actual closing price printed on "
        "each trading day.\n"
        "- **Missing Data Alignment:** `drop` keeps only dates where *all* "
        "tickers traded (inner join). `ffill` carries the last known price "
        "forward across holidays (useful when comparing different countries "
        "like Indonesia and the US)."
    )

    st.subheader("2. Period Returns")
    col_simple, col_log = st.columns(2)
    with col_simple:
        st.markdown("**Simple Return (default)**")
        st.latex(r"r_t = \frac{P_t}{P_{t-1}} - 1")
        st.caption(
            "Intuitive percentage gain or loss from one period to the next. "
            "Easy to read and exact for combining assets in a portfolio."
        )
    with col_log:
        st.markdown("**Log (Continuously Compounded) Return**")
        st.latex(r"r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)")
        st.caption(
            "Symmetric for gains and losses and additive across time "
            "(sum of log returns equals total log return). Common in quant modeling."
        )

    st.subheader("3. Cumulative Return & Wealth Index")
    st.latex(
        r"R_{\text{cum}, t} = \prod_{i=1}^{t}(1 + r_i) - 1"
        r"\quad \text{(simple)}, \qquad "
        r"R_{\text{cum}, t} = \exp\left(\sum_{i=1}^{t} r_i\right) - 1"
        r"\quad \text{(log)}"
    )
    st.caption(
        "Shows total growth from day one of the selected window. "
        "A value of +50% means $1 invested at the start grew to $1.50."
    )

    st.subheader("4. Annualized Return (CAGR)")
    st.latex(r"\text{CAGR} = (1 + R_{\text{cum}})^{A / N} - 1")
    st.caption(
        "Smooths total growth into a yearly rate assuming steady compounding. "
        "`A` is periods per year (252 daily, 52 weekly, 12 monthly) and "
        "`N` is the number of observed return periods."
    )

    st.subheader("5. Annualized Volatility")
    st.latex(r"\sigma_{\text{ann}} = \text{std}(r, \text{ddof}=1) \times \sqrt{A}")
    st.caption(
        "Measures how widely returns bounce around their average, scaled to "
        "a yearly basis. `ddof=1` uses the sample standard deviation (dividing "
        "by N−1). Higher volatility means larger, more unpredictable price swings."
    )

    st.subheader("6. Maximum Drawdown (MDD)")
    st.latex(r"\text{MDD} = \min_t \left(\frac{W_t}{\max_{s \le t} W_s} - 1\right)")
    st.caption(
        "The worst peak-to-trough percentage drop during the selected window. "
        "If an asset hit 120 and later fell to 90 before recovering, MDD is -25%."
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
            help=(
                "Reference market index to compare against "
                "(e.g., ^JKSE for IHSG, ^GSPC for S&P 500)."
            ),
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
        freq_choice = st.selectbox(
            "Data Frequency",
            list(frequency_label_map),
            index=0,
            help=(
                "How often prices are sampled. Daily shows the most detail; "
                "weekly and monthly smooth out short-term noise."
            ),
        )
        frequency: Frequency = frequency_label_map[freq_choice]

        price_basis: PriceBasis = st.radio(
            "Price Basis",
            ["Adj Close", "Close"],
            index=0,
            horizontal=True,
            help=(
                "'Adj Close' adjusts for dividends and stock splits (recommended). "
                "'Close' uses the raw closing price printed each period."
            ),
        )
        missing_data: MissingDataPolicy = st.radio(
            "Missing Data Alignment",
            ["drop", "ffill"],
            index=0,
            horizontal=True,
            help=(
                "'drop' keeps only dates present for all tickers (inner join). "
                "'ffill' forward-fills holidays across the union date index."
            ),
        )
        return_method: ReturnMethod = st.radio(
            "Return Type",
            ["simple", "log"],
            index=0,
            horizontal=True,
            help=(
                "'simple' is the intuitive percentage change (P1/P0 - 1). "
                "'log' uses natural log ln(P1/P0), common in quant modeling."
            ),
        )

        default_ann = DEFAULT_ANNUALIZATION_FACTORS[frequency]
        annualization_factor = int(
            st.number_input(
                "Annualization Factor (periods/year)",
                min_value=1,
                max_value=366,
                value=default_ann,
                step=1,
                help=(
                    "Number of trading periods in a year used to scale returns "
                    "and volatility (defaults: 252 daily, 52 weekly, 12 monthly)."
                ),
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
                help=(
                    "How many past periods are included in each rolling "
                    "volatility calculation. Shorter windows react faster; "
                    "longer windows are smoother."
                ),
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
    st.caption(
        "**Annualized Return** tells you how fast your money grew per year, "
        "**Volatility** tells you how bumpy the ride was, and "
        "**Max Drawdown** tells you how deep the worst drop was."
    )
    cols = st.columns(len(summary.index))
    for col_widget, ticker in zip(cols, summary.index, strict=False):
        with col_widget:
            st.markdown(f"**{ticker}**")
            st.metric(
                "Annualized Return (CAGR)",
                f"{summary.loc[ticker, 'annualized_return']:.2%}",
                help="Geometric yearly growth rate assuming compounding.",
            )
            st.metric(
                "Annualized Volatility",
                f"{summary.loc[ticker, 'annualized_volatility']:.2%}",
                help=(
                    "How widely prices swing up and down on a yearly basis "
                    "(sample std dev, ddof=1, scaled by sqrt(periods/year))."
                ),
            )
            st.metric(
                "Max Drawdown",
                f"{summary.loc[ticker, 'max_drawdown']:.2%}",
                help="Worst peak-to-trough percentage drop over this date range.",
            )

    # Dynamic plain-English takeaway
    best_ticker = str(summary["annualized_return"].idxmax())
    best_cagr = float(summary.loc[best_ticker, "annualized_return"])
    riskiest_ticker = str(summary["annualized_volatility"].idxmax())
    riskiest_vol = float(summary.loc[riskiest_ticker, "annualized_volatility"])
    st.info(
        f"**Quick takeaway:** Over this window, **{best_ticker}** had the highest "
        f"annualized return ({best_cagr:.2%}/yr), while **{riskiest_ticker}** "
        f"experienced the widest price swings "
        f"({riskiest_vol:.2%} annualized volatility)."
    )

    with st.expander("View Summary Table", expanded=False):
        formatted = summary.map(lambda x: f"{x:.2%}")
        st.dataframe(formatted, width="stretch")

    tab_prices, tab_cum, tab_ret, tab_vol, tab_hist, tab_glossary = st.tabs(
        [
            "Prices",
            "Cumulative Returns",
            "Period Returns",
            "Rolling Volatility",
            "Distribution",
            "Glossary & Methodology",
        ]
    )

    with tab_prices:
        st.plotly_chart(
            build_price_chart(prices, price_basis=price_basis),
            width="stretch",
        )
        with st.expander("How to read this chart"):
            st.markdown(
                f"Plots each ticker's **{price_basis}** in its **native currency** "
                "(e.g., IDR for `BBCA.JK`, USD for `GOOGL`). Because currencies and "
                "price levels differ, use **Cumulative Returns** to compare "
                "performance fairly across tickers."
            )

    with tab_cum:
        st.plotly_chart(
            build_cumulative_returns_chart(cum_returns, method=return_method),
            width="stretch",
        )
        with st.expander("How to read this chart"):
            st.markdown(
                "Shows total percentage gain or loss since the **first date** in your "
                "selected window. Every ticker starts at `0%`, making it the fairest "
                "way to compare growth between different stocks and benchmarks."
            )

    with tab_ret:
        st.plotly_chart(
            build_returns_chart(returns, method=return_method),
            width="stretch",
        )
        with st.expander("How to read this chart"):
            st.markdown(
                f"Displays individual **{freq_choice.lower()}** {return_method} "
                "returns around the dashed `0%` line. Tall spikes above or below "
                "zero signal unusually large moves (earnings, macro news, or "
                "market shocks)."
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
            with st.expander("How to read this chart"):
                st.markdown(
                    f"Tracks annualized volatility over a sliding window of "
                    f"**{rolling_window} {freq_choice.lower()} observations**. "
                    "Rising lines mean turbulence is increasing; flat, low lines "
                    "indicate calmer trading periods."
                )
        except ValueError as exc:
            st.warning(str(exc))

    with tab_hist:
        st.plotly_chart(
            build_returns_histogram(returns, method=return_method),
            width="stretch",
        )
        with st.expander("How to read this chart"):
            st.markdown(
                "Groups period returns into buckets so you can see how often small vs. "
                "extreme moves occur. A **wider** bell means higher volatility; bars "
                "far to the left or right highlight rare **tail-risk** days."
            )

    with tab_glossary:
        _render_glossary_tab()


if __name__ == "__main__":
    main()
