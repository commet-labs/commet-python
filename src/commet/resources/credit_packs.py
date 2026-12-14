# ruff: noqa: E501

from __future__ import annotations

from .._http import CommetHTTPClient
from ..types import (
    CreditPacksListResult,
    _data,
    _parse_data,
)


class CreditPacksResource:
    def __init__(self, http: CommetHTTPClient) -> None:
        self._http = http

    def update(self, id: str, *, idempotency_key: str | None = None) -> None:
        """Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit."""
        return _data(self._http.patch(f"/credit-packs/{id}", idempotency_key=idempotency_key))

    def delete(self, id: str) -> None:
        """Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit."""
        return _data(self._http.delete(f"/credit-packs/{id}"))

    def list(self) -> CreditPacksListResult:
        """Deprecated. Always an empty list: customers buy credits by quantity at the plan's price per credit."""
        return _parse_data(self._http.get("/credit-packs"), CreditPacksListResult)

    def create(self, *, idempotency_key: str | None = None) -> None:
        """Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit."""
        return _data(self._http.post("/credit-packs", idempotency_key=idempotency_key))
