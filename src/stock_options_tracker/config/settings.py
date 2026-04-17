import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Company:
    name: str
    symbol: str
    exchange: str
    notes: str = ""


TRACKED_COMPANIES: tuple[Company, ...] = (
    Company("Gran Tierra Energy", "GTE", "NYSE American"),
    Company("Ecopetrol", "EC", "NYSE"),
    Company("GeoPark", "GPRK", "NYSE"),
    Company(
        "Frontera Energy",
        "FEC.TO",
        "TSX",
        "No NYSE listing was found; TSX symbol is used for tracking.",
    ),
)

DEFAULT_PERIOD = "6mo"
DEFAULT_INTERVAL = "1d"
CURRENCY_FALLBACK = "USD"


def _int_env(name: str, fallback: int) -> int:
    raw = os.getenv(name)
    if raw is None:
        return fallback
    try:
        return int(raw)
    except ValueError:
        return fallback


APP_TITLE = os.getenv("APP_TITLE", "Energy Stocks and Options Tracker")
APP_PAGE_TITLE = os.getenv("APP_PAGE_TITLE", "Energy Stocks Tracker")
DEFAULT_LANGUAGE = os.getenv("DEFAULT_LANGUAGE", "en")
CACHE_TTL_SECONDS = _int_env("CACHE_TTL_SECONDS", 300)
OPTIONS_TABLE_HEIGHT = _int_env("OPTIONS_TABLE_HEIGHT", 360)
HISTORY_WINDOW_ROWS = _int_env("HISTORY_WINDOW_ROWS", 50)
