# Feature Access

API version: `2026-08-27`

## get

`commet.feature_access.get(...)`

`GET /feature-access/{code}` · operation `get-feature-access`

Get one feature's access and current usage for a customer. To evaluate a prospective consumption, use POST /usage/check. When Commet does not answer (a 5xx, a timeout or a network error after the retries), the SDK returns FeatureAccessFallback with allowed and fallback set to true instead of failing, so an outage never blocks access.

### Parameters

- `code` (`str`, required)
- `customer_id` (`str`, required)

### Returns

`FeatureAccess`

`FeatureAccessFallback` when Commet does not answer.

## list

`commet.feature_access.list(...)`

`GET /feature-access` · operation `list-feature-access`

List a customer's feature access and current usage.

### Parameters

- `customer_id` (`str`, required)

### Returns

`FeatureAccessListResult`
