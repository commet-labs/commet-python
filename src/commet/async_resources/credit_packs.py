# ruff: noqa: E501

from __future__ import annotations

from .._async_http import AsyncCommetHTTPClient
from ..types import (
    CreditPacksListResult,
    _data,
    _parse_data,
)


class AsyncCreditPacksResource:
    def __init__(self, http: AsyncCommetHTTPClient) -> None:
        self._http = http

    async def update(self, id: str, *, idempotency_key: str | None = None) -> None:
        """Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit."""
        return _data(await self._http.patch(f"/credit-packs/{id}", idempotency_key=idempotency_key))

    async def delete(self, id: str) -> None:
        """Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit."""
        return _data(await self._http.delete(f"/credit-packs/{id}"))

    async def list(self) -> CreditPacksListResult:
        """Deprecated. Always an empty list: customers buy credits by quantity at the plan's price per credit."""
        return _parse_data(await self._http.get("/credit-packs"), CreditPacksListResult)

    async def create(self, *, idempotency_key: str | None = None) -> None:
        """Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit."""
        return _data(await self._http.post("/credit-packs", idempotency_key=idempotency_key))
