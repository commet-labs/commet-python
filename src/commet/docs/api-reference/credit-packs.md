# Credit Packs

API version: `2026-08-27`

## update

`commet.credit_packs.update(...)`

`PATCH /credit-packs/{id}` · operation `update-credit-pack`

Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit.

### Parameters

- `id` (`str`, required)

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`void`

## delete

`commet.credit_packs.delete(...)`

`DELETE /credit-packs/{id}` · operation `delete-credit-pack`

Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit.

### Parameters

- `id` (`str`, required)

### Returns

`void`

## list

`commet.credit_packs.list(...)`

`GET /credit-packs` · operation `list-credit-packs`

Deprecated. Always an empty list: customers buy credits by quantity at the plan's price per credit.

### Returns

`CreditPacksListResult`

## create

`commet.credit_packs.create(...)`

`POST /credit-packs` · operation `create-credit-pack`

Deprecated. Credit packs no longer exist and nothing changes. Customers buy credits by quantity at the plan's price per credit.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`void`
