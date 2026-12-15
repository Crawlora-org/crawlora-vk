"""Typed VK client for the Crawlora hosted API."""

from .platform import VKClient, AsyncVKClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = VKClient
AsyncClient = AsyncVKClient
__version__ = '0.1.0'
DISPLAY_NAME = 'VK'
PLATFORM = 'vk'
CONTRACT_REVISION = 'sha256:b8deca059556d5cb6c38ec1c3a8f7af4f74de6b538c68040fb968a6276f981c0'

__all__ = [
    "VKClient", "AsyncVKClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
