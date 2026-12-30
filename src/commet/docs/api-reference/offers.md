# Offers

API version: `2026-08-27`

## get

`commet.offers.get(...)`

`GET /offers/{id}` · operation `get-offer`

Retrieve reusable offer terms by public ID.

### Parameters

- `id` (`str`, required)

### Returns

`Offer`

## update

`commet.offers.update(...)`

`PATCH /offers/{id}` · operation `update-offer`

Update an offer. Prices, benefits, phase order and durations can change until a checkout or subscription first uses the offer, before any payment; a promo code on a new subscription counts once the customer opens the checkout, and a prepayment once it is paid. After that they stay locked, even if the offer is paused or the checkout is abandoned. Include all published prices unchanged when adding missing currencies to a used offer. Replacing or omitting locked terms returns 409 offer_terms_locked. Create another offer for different terms. Accepted applications keep their original terms.

### Parameters

- `id` (`str`, required)
- `name` (`str`, required)
- `phases` (`list[UpdateOfferParamsPhasesItem]`, required)
- `metadata` (`dict[str, Any]`, optional)
- `starts_at` (`str | null`, optional)
- `ends_at` (`str | null`, optional) — After `startsAt`.
- `active` (`bool`, optional)
- `plan_ids` (`list[str]`, optional) — Plans the offer is limited to: it cannot be applied to a subscription on another plan, and an applied offer ends when the subscriber changes to one. An empty list removes the limit. Omit to keep the current limit. Each entry is a plan ID (`pln_…`) or a plan code.
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"] | null`, optional) — Billing interval the offer is limited to: it cannot be applied to a subscription on another interval, and an applied offer ends when the subscriber changes to one. Null removes the limit. Omit to keep the current limit.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`Offer`

## delete

`commet.offers.delete(...)`

`DELETE /offers/{id}` · operation `delete-offer`

Soft-delete an Offer. Existing applications and their accepted terms remain available for billing and audit.

### Parameters

- `id` (`str`, required)

### Returns

`DeletedOffer`

## list

`commet.offers.list(...)`

`GET /offers` · operation `list-offers`

List reusable offer terms. Offers are independent from plans, prices, eligibility, and distribution channels.

### Parameters

- `cursor` (`str`, optional)
- `limit` (`int`, optional)
- `active` (`bool`, optional)

### Returns

`OffersListResult`

## create

`commet.offers.create(...)`

`POST /offers` · operation `create-offer`

Create reusable offer terms. An offer applies to any plan and billing interval unless `planIds` or `billingInterval` limit it. Terms can change until a checkout or subscription first uses the offer.

### Parameters

- `name` (`str`, required)
- `phases` (`list[CreateOfferParamsPhasesItem]`, required)
- `metadata` (`dict[str, Any]`, optional)
- `starts_at` (`str | null`, optional)
- `ends_at` (`str | null`, optional) — After `startsAt`.
- `active` (`bool`, optional)
- `plan_ids` (`list[str]`, optional) — Plans the offer is limited to: it cannot be applied to a subscription on another plan, and an applied offer ends when the subscriber changes to one. An empty list removes the limit. Omit to keep the current limit. Each entry is a plan ID (`pln_…`) or a plan code.
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"] | null`, optional) — Billing interval the offer is limited to: it cannot be applied to a subscription on another interval, and an applied offer ends when the subscriber changes to one. Null removes the limit. Omit to keep the current limit.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`Offer`
