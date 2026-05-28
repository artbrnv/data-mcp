"""Bundled providers."""

from data_curl.providers.base import BaseProvider
from data_curl.providers.generic import GenericProvider
from data_curl.providers.json_placeholder import JsonPlaceholderProvider

__all__ = ["BaseProvider", "GenericProvider", "JsonPlaceholderProvider"]
