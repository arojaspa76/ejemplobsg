import pandas as pd

from stock_options_tracker.application.tracker_service import TrackerService
from stock_options_tracker.domain.models import OptionSnapshot, Quote


class FakeProvider:
    def get_quote(self, symbol: str) -> Quote:
        return Quote(
            symbol=symbol,
            price=10.0,
            change=0.5,
            change_pct=5.0,
            currency="USD",
            previous_close=9.5,
            market_time="2026-01-01T00:00:00+00:00",
        )

    def get_history(self, symbol: str, period: str, interval: str) -> pd.DataFrame:
        return pd.DataFrame({"Close": [1.0, 2.0, 3.0]})

    def get_option_dates(self, symbol: str) -> list[str]:
        return ["2026-06-19"]

    def get_option_snapshot(self, symbol: str, expiration: str) -> OptionSnapshot:
        options = pd.DataFrame({"contract": ["ABC"], "strike": [10.0]})
        return OptionSnapshot(symbol=symbol, expiration=expiration, calls=options, puts=options)


def test_tracker_service_delegates_provider_calls():
    service = TrackerService(provider=FakeProvider())

    quote = service.get_quote("EC")
    history = service.get_history("EC", "1mo", "1d")
    dates = service.get_option_dates("EC")
    chain = service.get_option_snapshot("EC", "2026-06-19")

    assert quote.symbol == "EC"
    assert quote.price == 10.0
    assert not history.empty
    assert dates == ["2026-06-19"]
    assert chain.expiration == "2026-06-19"
    assert list(chain.calls.columns) == ["contract", "strike"]

