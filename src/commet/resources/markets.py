# ruff: noqa: E501

from __future__ import annotations

from .._http import CommetHTTPClient
from ..types import (
    Market,
    MarketsListResult,
    _data,
    _parse_data,
)


class MarketsResource:
    def __init__(self, http: CommetHTTPClient) -> None:
        self._http = http

    def get(self, id: str) -> Market:
        """Deprecated. Markets are no longer available. Always returns 404."""
        return _parse_data(self._http.get(f"/markets/{id}"), Market)

    def update(self, id: str, *, idempotency_key: str | None = None) -> None:
        """Deprecated. Markets are no longer available. Always returns 410 without changing anything."""
        return _data(self._http.patch(f"/markets/{id}", idempotency_key=idempotency_key))

    def delete(self, id: str) -> None:
        """Deprecated. Markets are no longer available. Always returns 410 without changing anything."""
        return _data(self._http.delete(f"/markets/{id}"))

    def list(self) -> MarketsListResult:
        """Deprecated. Markets are no longer available. Always returns an empty list."""
        return _parse_data(self._http.get("/markets"), MarketsListResult)

    def create(self, *, idempotency_key: str | None = None) -> None:
        """Deprecated. Markets are no longer available. Always returns 410 without changing anything."""
        return _data(self._http.post("/markets", idempotency_key=idempotency_key))
