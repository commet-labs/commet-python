# ruff: noqa: E501

from __future__ import annotations

from .._async_http import AsyncCommetHTTPClient
from ..types import (
    Market,
    MarketsListResult,
    _data,
    _parse_data,
)


class AsyncMarketsResource:
    def __init__(self, http: AsyncCommetHTTPClient) -> None:
        self._http = http

    async def get(self, id: str) -> Market:
        """Deprecated. Markets are no longer available. Always returns 404."""
        return _parse_data(await self._http.get(f"/markets/{id}"), Market)

    async def update(self, id: str, *, idempotency_key: str | None = None) -> None:
        """Deprecated. Markets are no longer available. Always returns 410 without changing anything."""
        return _data(await self._http.patch(f"/markets/{id}", idempotency_key=idempotency_key))

    async def delete(self, id: str) -> None:
        """Deprecated. Markets are no longer available. Always returns 410 without changing anything."""
        return _data(await self._http.delete(f"/markets/{id}"))

    async def list(self) -> MarketsListResult:
        """Deprecated. Markets are no longer available. Always returns an empty list."""
        return _parse_data(await self._http.get("/markets"), MarketsListResult)

    async def create(self, *, idempotency_key: str | None = None) -> None:
        """Deprecated. Markets are no longer available. Always returns 410 without changing anything."""
        return _data(await self._http.post("/markets", idempotency_key=idempotency_key))
