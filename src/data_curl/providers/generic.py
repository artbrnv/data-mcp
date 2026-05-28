"""Generic provider for arbitrary URLs."""

from __future__ import annotations

from typing import Mapping

from data_curl.models import QueryResult
from data_curl.providers.base import BaseProvider


class GenericProvider(BaseProvider):
    """Simple provider that queries any URL."""

    name = "generic"

    def query(
        self,
        url: str,
        *,
        params: Mapping[str, str] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> QueryResult:
        return self.client.get(url, params=params, headers=headers)
