"""CLI entry point for data-curl."""

from __future__ import annotations

import argparse
from json import dumps
from sys import stderr

from data_curl.client import DataClient
from data_curl.providers.generic import GenericProvider
from data_curl.registry import build_provider


def _parse_key_value(items: list[str]) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for item in items:
        if "=" not in item:
            raise ValueError(f"Expected KEY=VALUE format, got '{item}'.")
        key, value = item.split("=", 1)
        parsed[key] = value
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="data-curl",
        description="Query internet data through modular curl providers.",
    )
    parser.add_argument("provider", help="Provider name, e.g. generic")
    parser.add_argument("target", nargs="?", help="URL for generic provider")
    parser.add_argument(
        "--param",
        action="append",
        default=[],
        help="Query parameter in KEY=VALUE format. Repeatable.",
    )
    parser.add_argument(
        "--header",
        action="append",
        default=[],
        help="HTTP header in KEY=VALUE format. Repeatable.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Curl timeout in seconds (default: 30).",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        params = _parse_key_value(args.param)
        headers = _parse_key_value(args.header)
    except ValueError as exc:
        parser.error(str(exc))
        return

    client = DataClient(timeout_seconds=args.timeout, default_headers=headers)

    if args.provider == "generic":
        if not args.target:
            parser.error("generic provider requires a target URL.")
            return
        result = GenericProvider(client).query(args.target, params=params)
    else:
        provider = build_provider(args.provider, client)
        if args.provider == "jsonplaceholder":
            result = provider.posts()  # type: ignore[attr-defined]
        else:
            print(f"Provider '{args.provider}' is registered but has no CLI action.", file=stderr)
            raise SystemExit(2)

    try:
        print(dumps(result.json(), indent=2))
    except Exception:
        print(result.body)


if __name__ == "__main__":
    main()
