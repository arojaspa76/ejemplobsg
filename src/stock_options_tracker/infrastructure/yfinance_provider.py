from __future__ import annotations

from datetime import datetime, timezone

import pandas as pd
import yfinance as yf

from stock_options_tracker.config.settings import CURRENCY_FALLBACK
from stock_options_tracker.domain.models import OptionSnapshot, Quote


class YFinanceMarketDataProvider:
    def get_quote(self, symbol: str) -> Quote:
        ticker = yf.Ticker(symbol)
        history = ticker.history(period="2d", interval="1d")
        if history.empty:
            raise ValueError(f"No quote data found for {symbol}")

        closes = history["Close"].dropna()
        if closes.empty:
            raise ValueError(f"No close price found for {symbol}")

        price = float(closes.iloc[-1])
        previous_close = float(closes.iloc[-2] if len(closes) > 1 else closes.iloc[-1])
        change = price - previous_close
        change_pct = (change / previous_close) * 100 if previous_close else 0.0

        fast_info = getattr(ticker, "fast_info", {}) or {}
        currency = fast_info.get("currency", CURRENCY_FALLBACK)
        market_time = datetime.now(timezone.utc).isoformat()

        return Quote(
            symbol=symbol,
            price=price,
            change=change,
            change_pct=change_pct,
            currency=currency,
            previous_close=previous_close,
            market_time=market_time,
        )

    def get_history(self, symbol: str, period: str, interval: str) -> pd.DataFrame:
        ticker = yf.Ticker(symbol)
        history = ticker.history(period=period, interval=interval)
        if history.empty:
            raise ValueError(f"No historical data found for {symbol}")

        keep_cols = ["Open", "High", "Low", "Close", "Volume"]
        history = history[[col for col in keep_cols if col in history.columns]].copy()
        history.index = pd.to_datetime(history.index).tz_localize(None)
        return history

    def get_option_dates(self, symbol: str) -> list[str]:
        ticker = yf.Ticker(symbol)
        return list(ticker.options or [])

    def get_option_snapshot(self, symbol: str, expiration: str) -> OptionSnapshot:
        ticker = yf.Ticker(symbol)
        chain = ticker.option_chain(expiration)
        return OptionSnapshot(
            symbol=symbol,
            expiration=expiration,
            calls=self._normalize_options_df(chain.calls),
            puts=self._normalize_options_df(chain.puts),
        )

    @staticmethod
    def _normalize_options_df(df: pd.DataFrame) -> pd.DataFrame:
        if df.empty:
            return df

        columns = [
            "contractSymbol",
            "strike",
            "lastPrice",
            "bid",
            "ask",
            "change",
            "percentChange",
            "volume",
            "openInterest",
            "impliedVolatility",
            "inTheMoney",
        ]
        normalized = df[[c for c in columns if c in df.columns]].copy()
        normalized.rename(
            columns={
                "contractSymbol": "contract",
                "lastPrice": "last_price",
                "percentChange": "pct_change",
                "openInterest": "open_interest",
                "impliedVolatility": "implied_volatility",
                "inTheMoney": "in_the_money",
            },
            inplace=True,
        )
        return normalized
