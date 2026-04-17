from __future__ import annotations

from typing import Literal

import pandas as pd
import streamlit as st

from stock_options_tracker.application.tracker_service import TrackerService
from stock_options_tracker.config.settings import (
    APP_PAGE_TITLE,
    APP_TITLE,
    CACHE_TTL_SECONDS,
    DEFAULT_LANGUAGE,
    HISTORY_WINDOW_ROWS,
    OPTIONS_TABLE_HEIGHT,
)

Language = Literal["en", "es"]

I18N: dict[Language, dict[str, str]] = {
    "en": {
        "title": "Energy Stocks and Options Tracker",
        "subtitle": "NYSE-focused dashboard with live quote, history and option chain.",
        "company": "Company",
        "symbol": "Symbol",
        "exchange": "Exchange",
        "price": "Price",
        "change": "Daily change",
        "period": "History period",
        "interval": "History interval",
        "history": "Price history",
        "market_time": "Market data timestamp (UTC)",
        "option_chain": "Option chain",
        "expiration": "Expiration date",
        "calls": "Calls",
        "puts": "Puts",
        "no_options": "No options data available for this ticker.",
        "notes": "Notes",
        "language": "Language",
        "updated": "Last refresh",
        "failed": "Unable to load market data.",
    },
    "es": {
        "title": "Seguimiento de Acciones y Opciones de Energía",
        "subtitle": "Panel con foco NYSE para precio, histórico y cadena de opciones.",
        "company": "Compañía",
        "symbol": "Símbolo",
        "exchange": "Bolsa",
        "price": "Precio",
        "change": "Cambio diario",
        "period": "Periodo histórico",
        "interval": "Intervalo",
        "history": "Histórico de precios",
        "market_time": "Marca de tiempo de mercado (UTC)",
        "option_chain": "Cadena de opciones",
        "expiration": "Fecha de expiración",
        "calls": "Calls",
        "puts": "Puts",
        "no_options": "No hay datos de opciones para este ticker.",
        "notes": "Notas",
        "language": "Idioma",
        "updated": "Última actualización",
        "failed": "No fue posible cargar datos de mercado.",
    },
}

PERIOD_OPTIONS = ["1mo", "3mo", "6mo", "1y", "2y", "5y"]
INTERVAL_OPTIONS = ["1d", "1wk", "1mo"]


@st.cache_resource
def get_service() -> TrackerService:
    return TrackerService.build_default()


@st.cache_data(ttl=CACHE_TTL_SECONDS)
def fetch_quote(symbol: str):
    return get_service().get_quote(symbol)


@st.cache_data(ttl=CACHE_TTL_SECONDS)
def fetch_history(symbol: str, period: str, interval: str) -> pd.DataFrame:
    return get_service().get_history(symbol, period, interval)


@st.cache_data(ttl=CACHE_TTL_SECONDS)
def fetch_option_dates(symbol: str) -> list[str]:
    return get_service().get_option_dates(symbol)


@st.cache_data(ttl=CACHE_TTL_SECONDS)
def fetch_option_snapshot(symbol: str, expiration: str):
    return get_service().get_option_snapshot(symbol, expiration)


def render_dashboard() -> None:
    st.set_page_config(
        page_title=APP_PAGE_TITLE,
        page_icon=":bar_chart:",
        layout="wide",
    )

    service = get_service()
    companies = service.get_companies()

    lang_options = ["en", "es"]
    selected_index = lang_options.index(DEFAULT_LANGUAGE) if DEFAULT_LANGUAGE in lang_options else 0
    language: Language = st.sidebar.selectbox("Language / Idioma", options=lang_options, index=selected_index)
    t = I18N[language]

    st.title(APP_TITLE if language == "en" else t["title"])
    st.caption(t["subtitle"])

    labels = [f"{c.name} ({c.symbol})" for c in companies]
    selected_label = st.sidebar.selectbox(t["company"], labels)
    selected_company = companies[labels.index(selected_label)]

    period = st.sidebar.selectbox(t["period"], PERIOD_OPTIONS, index=2)
    interval = st.sidebar.selectbox(t["interval"], INTERVAL_OPTIONS, index=0)

    try:
        quote = fetch_quote(selected_company.symbol)
        history = fetch_history(selected_company.symbol, period, interval)
    except Exception as exc:  # noqa: BLE001
        st.error(f"{t['failed']} {exc}")
        return

    c1, c2, c3 = st.columns(3)
    c1.metric(t["price"], f"{quote.currency} {quote.price:,.2f}")
    c2.metric(t["change"], f"{quote.change:,.2f}", delta=f"{quote.change_pct:.2f}%")
    c3.metric(t["symbol"], selected_company.symbol)

    st.write(f"**{t['exchange']}:** {selected_company.exchange}")
    st.write(f"**{t['market_time']}:** {quote.market_time}")

    if selected_company.notes:
        st.info(f"**{t['notes']}:** {selected_company.notes}")

    st.subheader(t["history"])
    st.line_chart(history["Close"])
    with st.expander("OHLCV", expanded=False):
        st.dataframe(history.tail(HISTORY_WINDOW_ROWS), use_container_width=True)

    st.subheader(t["option_chain"])
    option_dates = fetch_option_dates(selected_company.symbol)
    if not option_dates:
        st.warning(t["no_options"])
        return

    expiration = st.selectbox(t["expiration"], option_dates)
    snapshot = fetch_option_snapshot(selected_company.symbol, expiration)
    calls_col, puts_col = st.columns(2)

    with calls_col:
        st.markdown(f"**{t['calls']}**")
        st.dataframe(snapshot.calls, use_container_width=True, height=OPTIONS_TABLE_HEIGHT)

    with puts_col:
        st.markdown(f"**{t['puts']}**")
        st.dataframe(snapshot.puts, use_container_width=True, height=OPTIONS_TABLE_HEIGHT)
