from __future__ import annotations

import pytest

from data_curl.client import DataClient
from data_curl.registry import build_provider


def test_build_provider_returns_generic():
    provider = build_provider("generic", DataClient())
    assert provider.name == "generic"


def test_build_provider_raises_on_unknown():
    with pytest.raises(ValueError):
        build_provider("unknown", DataClient())
