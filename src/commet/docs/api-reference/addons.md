# Addons

API version: `2026-08-27`

## list_active

`commet.addons.list_active(...)`

`GET /active-addons` · operation `list-active-addons`

List all active add-ons for a customer's subscription.

### Parameters

- `customer_id` (`str`, required)

### Returns

`AddonsListActiveResult`

## get

`commet.addons.get(...)`

`GET /addons/{id}` · operation `get-addon`

Retrieve an add-on by its public ID or slug.

### Parameters

- `id` (`str`, required)

### Returns

`Addon`

## update

`commet.addons.update(...)`

`PATCH /addons/{id}` · operation `update-addon`

Update an add-on's name, description, pricing, or the plans that sell it.

### Parameters

- `id` (`str`, required)
- `name` (`str`, optional)
- `description` (`str`, optional)
- `base_price` (`int`, optional)
- `included_units` (`int`, optional) — Only on a metered add-on.
- `overage_rate` (`int`, optional) — Only on a metered or balance add-on.
- `plan_ids` (`list[str]`, optional) — Plans that sell the add-on, replacing the current ones. Empty means every plan; omitted keeps them. Removing a plan is rejected with addon_has_activations while a subscription of that plan has the add-on active. Each entry is a plan ID (`pln_…`) or a plan code.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`Addon`

## delete

`commet.addons.delete(...)`

`DELETE /addons/{id}` · operation `delete-addon`

Soft-delete an add-on. Fails if the add-on has active subscriptions.

### Parameters

- `id` (`str`, required)

### Returns

`DeletedObject`

## list

`commet.addons.list(...)`

`GET /addons` · operation `list-addons`

List all add-ons with cursor-based pagination.

### Parameters

- `cursor` (`str`, optional)
- `limit` (`int`, optional)

### Returns

`AddonsListResult`

## create

`commet.addons.create(...)`

`POST /addons` · operation `create-addon`

Create a new add-on linked to a feature. Each feature can only be assigned to one add-on.

### Parameters

- `consumption_model` (`Literal["boolean", "metered", "credits", "balance"]`, required)
- `name` (`str`, required)
- `description` (`str`, optional)
- `base_price` (`int`, required)
- `feature_id` (`str`, required)
- `plan_ids` (`list[str]`, optional) — Plans that sell the add-on. Omitted or empty, every plan sells it. Plans created later sell it too. Each entry is a plan ID (`pln_…`) or a plan code.
- `included_units` (`int`, optional) — Required when `consumptionModel` is `metered`. Only when `consumptionModel` is `metered`.
- `overage_rate` (`int`, optional) — Required when `consumptionModel` is `metered` or `balance`. Only when `consumptionModel` is `metered` or `balance`.
- `credit_cost` (`int`, optional) — Required when `consumptionModel` is `credits`. Only when `consumptionModel` is `credits`.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`Addon`
