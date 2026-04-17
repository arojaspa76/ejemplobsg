from dataclasses import dataclass
from typing import Protocol

import pandas as pd


@dataclass(frozen=True)
class Quote:
    symbol: str
    price: float
    change: float
    change_pct: float
    currency: str
    previous_close: float
    market_time: str


@dataclass(frozen=True)
class OptionSnapshot:
    symbol: str
    expiration: str
    calls: pd.DataFrame
    puts: pd.DataFrame


class MarketDataProvider(Protocol):
    def get_quote(self, symbol: str) -> Quote:
        ...

    def get_history(self, symbol: str, period: str, interval: str) -> pd.DataFrame:
        ...

    def get_option_dates(self, symbol: str) -> list[str]:
        ...

    def get_option_snapshot(self, symbol: str, expiration: str) -> OptionSnapshot:
        ...

