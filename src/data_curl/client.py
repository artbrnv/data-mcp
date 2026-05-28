"""Curl-backed HTTP querying client."""

from __future__ import annotations

from subprocess import CompletedProcess, run
from typing import Mapping
from urllib.parse import urlencode

from data_curl.errors import CurlExecutionError
from data_curl.models import QueryResult


class DataClient:
    """Client that executes curl commands and returns structured results."""

    def __init__(
        self,
        *,
        curl_binary: str = "curl",
        timeout_seconds: int = 30,
        default_headers: Mapping[str, str] | None = None,
    ) -> None:
        self.curl_binary = curl_binary
        self.timeout_seconds = timeout_seconds
        self.default_headers = dict(default_headers or {})

    def get(
        self,
        url: str,
        *,
        params: Mapping[str, str] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> QueryResult:
        """Perform a GET request."""
        final_url = self._build_url(url, params)
        return self.request("GET", final_url, headers=headers)

    def request(
        self,
        method: str,
        url: str,
        *,
        headers: Mapping[str, str] | None = None,
        data: str | None = None,
    ) -> QueryResult:
        """Perform a request by invoking curl."""
        header_list = self._merge_headers(headers)

        command: list[str] = [
            self.curl_binary,
            "-sS",
            "-L",
            "-X",
            method.upper(),
            "-m",
            str(self.timeout_seconds),
            "-w",
            "\n%{http_code}",
        ]

        for key, value in header_list.items():
            command.extend(["-H", f"{key}: {value}"])

        if data is not None:
            command.extend(["--data", data])

        command.append(url)

        completed = run(command, capture_output=True, text=True, check=False)
        return self._parse_response(completed, command, url)

    @staticmethod
    def _build_url(url: str, params: Mapping[str, str] | None) -> str:
        if not params:
            return url
        query = urlencode(params)
        delimiter = "&" if "?" in url else "?"
        return f"{url}{delimiter}{query}"

    def _merge_headers(self, headers: Mapping[str, str] | None) -> dict[str, str]:
        merged = dict(self.default_headers)
        if headers:
            merged.update(headers)
        return merged

    @staticmethod
    def _parse_response(
        completed: CompletedProcess[str], command: list[str], url: str
    ) -> QueryResult:
        if completed.returncode != 0:
            raise CurlExecutionError(
                "curl execution failed.",
                exit_code=completed.returncode,
                stderr=completed.stderr or "",
            )

        output = completed.stdout or ""
        body, code = DataClient._split_body_status(output)

        return QueryResult(
            url=url,
            status_code=code,
            body=body,
            headers={},
            command=command,
        )

    @staticmethod
    def _split_body_status(output: str) -> tuple[str, int]:
        lines = output.splitlines()
        if not lines:
            return "", 0
        status_line = lines[-1].strip()
        body = "\n".join(lines[:-1])
        if not status_line.isdigit():
            return output, 0
        return body, int(status_line)
