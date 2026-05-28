"""Example provider for jsonplaceholder.typicode.com."""

from __future__ import annotations

from data_curl.models import QueryResult
from data_curl.providers.base import BaseProvider


class JsonPlaceholderProvider(BaseProvider):
    """Provider with convenience methods for jsonplaceholder endpoints."""

    name = "jsonplaceholder"
    base_url = "https://jsonplaceholder.typicode.com"

    def posts(self) -> QueryResult:
        return self.client.get(f"{self.base_url}/posts")

    def post(self, post_id: int) -> QueryResult:
        return self.client.get(f"{self.base_url}/posts/{post_id}")
