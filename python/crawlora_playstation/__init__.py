"""Typed PlayStation client for the Crawlora hosted API."""

from .platform import PlayStationClient, AsyncPlayStationClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = PlayStationClient
AsyncClient = AsyncPlayStationClient
__version__ = '0.1.0'
DISPLAY_NAME = 'PlayStation'
PLATFORM = 'playstation'
CONTRACT_REVISION = 'sha256:6f6b5cae509705bf0ab6d6f494682f4372cb003cb20cfc91fb23ce42d7dda04c'

__all__ = [
    "PlayStationClient", "AsyncPlayStationClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
