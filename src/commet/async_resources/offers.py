# ruff: noqa: E501

from __future__ import annotations

import builtins
from typing import Any, Literal

from .._async_http import AsyncCommetHTTPClient
from .._shared import build_body
from ..types import (
    CreateOfferParamsPhasesItem,
    DeletedOffer,
    Offer,
    OffersListResult,
    UpdateOfferParamsPhasesItem,
    _parse_data,
)


class AsyncOffersResource:
    def __init__(self, http: AsyncCommetHTTPClient) -> None:
        self._http = http

    async def get(self, id: str) -> Offer:
        """Retrieve reusable offer terms by public ID."""
        return _parse_data(await self._http.get(f"/offers/{id}"), Offer)

    async def update(
        self,
        id: str,
        *,
        name: str,
        phases: builtins.list[UpdateOfferParamsPhasesItem],
        metadata: dict[str, Any] | None = None,
        starts_at: str | None = None,
        ends_at: str | None = None,
        active: bool | None = None,
        plan_ids: builtins.list[str] | None = None,
        billing_interval: Literal[
            "weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"
        ]
        | None = None,
        idempotency_key: str | None = None,
    ) -> Offer:
        """Update an offer. Prices, benefits, phase order and durations can change until a checkout or subscription first uses the offer, before any payment; a promo code on a new subscription counts once the customer opens the checkout, and a prepayment once it is paid. After that they stay locked, even if the offer is paused or the checkout is abandoned. Include all published prices unchanged when adding missing currencies to a used offer. Replacing or omitting locked terms returns 409 offer_terms_locked. Create another offer for different terms. Accepted applications keep their original terms."""
        body = build_body(
            name=name,
            phases=phases,
            metadata=metadata,
            starts_at=starts_at,
            ends_at=ends_at,
            active=active,
            plan_ids=plan_ids,
            billing_interval=billing_interval,
        )
        return _parse_data(
            await self._http.patch(f"/offers/{id}", body, idempotency_key=idempotency_key), Offer
        )

    async def delete(self, id: str) -> DeletedOffer:
        """Soft-delete an Offer. Existing applications and their accepted terms remain available for billing and audit."""
        return _parse_data(await self._http.delete(f"/offers/{id}"), DeletedOffer)

    async def list(
        self, *, cursor: str | None = None, limit: int | None = None, active: bool | None = None
    ) -> OffersListResult:
        """List reusable offer terms. Offers are independent from plans, prices, eligibility, and distribution channels."""
        query = build_body(cursor=cursor, limit=limit, active=active)
        return _parse_data(await self._http.get("/offers", query), OffersListResult)

    async def create(
        self,
        *,
        name: str,
        phases: builtins.list[CreateOfferParamsPhasesItem],
        metadata: dict[str, Any] | None = None,
        starts_at: str | None = None,
        ends_at: str | None = None,
        active: bool | None = None,
        plan_ids: builtins.list[str] | None = None,
        billing_interval: Literal[
            "weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"
        ]
        | None = None,
        idempotency_key: str | None = None,
    ) -> Offer:
        """Create reusable offer terms. An offer applies to any plan and billing interval unless `planIds` or `billingInterval` limit it. Terms can change until a checkout or subscription first uses the offer."""
        body = build_body(
            name=name,
            phases=phases,
            metadata=metadata,
            starts_at=starts_at,
            ends_at=ends_at,
            active=active,
            plan_ids=plan_ids,
            billing_interval=billing_interval,
        )
        return _parse_data(
            await self._http.post("/offers", body, idempotency_key=idempotency_key), Offer
        )
