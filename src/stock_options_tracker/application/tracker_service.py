from __future__ import annotations

from dataclasses import dataclass

from stock_options_tracker.config.settings import (
    DEFAULT_INTERVAL,
    DEFAULT_PERIOD,
    TRACKED_COMPANIES,
    Company,
)
from stock_options_tracker.domain.models import MarketDataProvider, OptionSnapshot, Quote
from stock_options_tracker.infrastructure.yfinance_provider import YFinanceMarketDataProvider


@dataclass(frozen=True)
class TrackerService:
    provider: MarketDataProvider

    @classmethod
    def build_default(cls) -> "TrackerService":
        # Factory method keeps the UI layer decoupled from concrete providers.
        return cls(provider=YFinanceMarketDataProvider())

    def get_companies(self) -> tuple[Company, ...]:
        return TRACKED_COMPANIES

    def get_quote(self, symbol: str) -> Quote:
        return self.provider.get_quote(symbol)

    def get_history(self, symbol: str, period: str = DEFAULT_PERIOD, interval: str = DEFAULT_INTERVAL):
        return self.provider.get_history(symbol=symbol, period=period, interval=interval)

    def get_option_dates(self, symbol: str) -> list[str]:
        return self.provider.get_option_dates(symbol)

    def get_option_snapshot(self, symbol: str, expiration: str) -> OptionSnapshot:
        return self.provider.get_option_snapshot(symbol, expiration)

