from __future__ import annotations

from subprocess import CompletedProcess

from data_curl.client import DataClient
from data_curl.errors import CurlExecutionError


def test_get_builds_query_string(monkeypatch):
    captured: dict[str, object] = {}

    def fake_run(command, capture_output, text, check):
        captured["command"] = command
        return CompletedProcess(args=command, returncode=0, stdout='{"ok":true}\n200', stderr="")

    monkeypatch.setattr("data_curl.client.run", fake_run)

    client = DataClient(timeout_seconds=10)
    result = client.get("https://example.com/data", params={"q": "hello"})

    assert result.status_code == 200
    assert result.json() == {"ok": True}
    command = captured["command"]
    assert isinstance(command, list)
    assert "https://example.com/data?q=hello" in command


def test_raises_when_curl_fails(monkeypatch):
    def fake_run(command, capture_output, text, check):
        return CompletedProcess(args=command, returncode=28, stdout="", stderr="timed out")

    monkeypatch.setattr("data_curl.client.run", fake_run)

    client = DataClient()

    try:
        client.get("https://example.com")
        raise AssertionError("Expected CurlExecutionError")
    except CurlExecutionError as exc:
        assert exc.exit_code == 28
