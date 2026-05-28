"""Base classes for data providers."""

from __future__ import annotations

from abc import ABC

from data_curl.client import DataClient


class BaseProvider(ABC):
    """Base provider abstraction."""

    name = "base"

    def __init__(self, client: DataClient) -> None:
        self.client = client
