"""Shared models for package APIs."""

from __future__ import annotations

from dataclasses import dataclass
from json import JSONDecodeError, loads
from typing import Any

from data_curl.errors import InvalidResponseError


@dataclass(slots=True)
class QueryResult:
    """Unified response object returned by queries."""

    url: str
    status_code: int
    body: str
    headers: dict[str, str]
    command: list[str]

    def json(self) -> Any:
        """Parse response body as JSON."""
        try:
            return loads(self.body)
        except JSONDecodeError as exc:
            raise InvalidResponseError("Response body is not valid JSON.") from exc
