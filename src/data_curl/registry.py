"""Provider registry utilities."""

from __future__ import annotations

from typing import Type

from data_curl.client import DataClient
from data_curl.providers.base import BaseProvider
from data_curl.providers.generic import GenericProvider
from data_curl.providers.json_placeholder import JsonPlaceholderProvider


PROVIDERS: dict[str, Type[BaseProvider]] = {
    GenericProvider.name: GenericProvider,
    JsonPlaceholderProvider.name: JsonPlaceholderProvider,
}


def build_provider(name: str, client: DataClient) -> BaseProvider:
    """Create a provider instance by name."""
    provider_cls = PROVIDERS.get(name)
    if provider_cls is None:
        valid = ", ".join(sorted(PROVIDERS))
        raise ValueError(f"Unknown provider '{name}'. Available providers: {valid}")
    return provider_cls(client)
