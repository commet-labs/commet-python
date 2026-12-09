# ruff: noqa: E501

from __future__ import annotations

from .._http import CommetHTTPClient, is_commet_unavailable
from .._shared import build_body
from ..types import (
    FeatureAccess,
    FeatureAccessFallback,
    FeatureAccessListResult,
    _parse_data,
    _parse_union_data,
)


class FeatureAccessResource:
    def __init__(self, http: CommetHTTPClient) -> None:
        self._http = http

    def get(self, code: str, *, customer_id: str) -> FeatureAccess | FeatureAccessFallback:
        """Get one feature's access and current usage for a customer. To evaluate a prospective consumption, use POST /usage/check. When Commet does not answer (a 5xx, a timeout or a network error after the retries), the SDK returns FeatureAccessFallback with allowed and fallback set to true instead of failing, so an outage never blocks access."""
        query = build_body(customer_id=customer_id)
        try:
            return _parse_union_data(
                self._http.get(f"/feature-access/{code}", query), "FeatureAccess"
            )
        except Exception as error:
            if not is_commet_unavailable(error):
                raise
            return FeatureAccessFallback(allowed=True, fallback=True, code=code)

    def list(self, *, customer_id: str) -> FeatureAccessListResult:
        """List a customer's feature access and current usage."""
        query = build_body(customer_id=customer_id)
        return _parse_data(self._http.get("/feature-access", query), FeatureAccessListResult)
