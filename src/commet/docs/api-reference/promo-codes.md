# Promo Codes

API version: `2026-08-27`

## get

`commet.promo_codes.get(...)`

`GET /promo-codes/{id}` · operation `get-promo-code`

Retrieve a promo code by its public ID or by the code customers enter, in any letter case.

### Parameters

- `id` (`str`, required)

### Returns

`PromoCode`

## update

`commet.promo_codes.update(...)`

`PATCH /promo-codes/{id}` · operation `update-promo-code`

Update a promo code's billing interval, redemption limits, expiration, active status, or plan restrictions.

### Parameters

- `id` (`str`, required)
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"] | null`, optional)
- `max_redemptions` (`int | null`, optional)
- `expires_at` (`str | null`, optional)
- `active` (`bool`, optional)
- `plan_ids` (`list[str]`, optional) — Each entry is a plan ID (`pln_…`) or a plan code.
- `first_purchase_only` (`bool`, optional) — Whether the code only applies to a customer's first purchase: one with no paid invoice above zero and no paid subscription.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`PromoCode`

## list

`commet.promo_codes.list(...)`

`GET /promo-codes` · operation `list-promo-codes`

List promo codes with cursor-based pagination.

### Parameters

- `cursor` (`str`, optional)
- `limit` (`int`, optional)

### Returns

`PromoCodesListResult`

## create

`commet.promo_codes.create(...)`

`POST /promo-codes` · operation `create-promo-code`

Create a distribution code for an existing Offer with one or more sequential discount phases. The code owns redemption restrictions.

### Parameters

- `code` (`str`, required)
- `offer_id` (`str`, required)
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"] | null`, optional)
- `max_redemptions` (`int`, optional)
- `expires_at` (`str`, optional)
- `plan_ids` (`list[str]`, optional) — Each entry is a plan ID (`pln_…`) or a plan code.
- `first_purchase_only` (`bool`, optional) — Whether the code only applies to a customer's first purchase: one with no paid invoice above zero and no paid subscription. Defaults to false.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`PromoCode`
