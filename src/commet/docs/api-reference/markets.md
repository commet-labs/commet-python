# Markets

API version: `2026-08-27`

## get

`commet.markets.get(...)`

`GET /markets/{id}` · operation `get-market`

Deprecated. Markets are no longer available. Always returns 404.

### Parameters

- `id` (`str`, required)

### Returns

`Market`

## update

`commet.markets.update(...)`

`PATCH /markets/{id}` · operation `update-market`

Deprecated. Markets are no longer available. Always returns 410 without changing anything.

### Parameters

- `id` (`str`, required)

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`void`

## delete

`commet.markets.delete(...)`

`DELETE /markets/{id}` · operation `delete-market`

Deprecated. Markets are no longer available. Always returns 410 without changing anything.

### Parameters

- `id` (`str`, required)

### Returns

`void`

## list

`commet.markets.list(...)`

`GET /markets` · operation `list-markets`

Deprecated. Markets are no longer available. Always returns an empty list.

### Returns

`MarketsListResult`

## create

`commet.markets.create(...)`

`POST /markets` · operation `create-market`

Deprecated. Markets are no longer available. Always returns 410 without changing anything.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`void`
