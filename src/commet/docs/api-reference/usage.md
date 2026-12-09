# Usage

API version: `2026-08-27`

## check

`commet.usage.check(...)`

`POST /usage/check` · operation `check-usage-availability`

Check if a customer can consume a feature before actual consumption. Returns availability and cost estimates based on the plan's consumption model. When Commet does not answer (a 5xx, a timeout or a network error after the retries), the SDK returns UsageCheckFallback with allowed and fallback set to true instead of failing, so an outage never blocks access.

### Parameters

- `customer_id` (`str`, required)
- `feature_code` (`str`, required)
- `quantity` (`int`, optional)

### Returns

`UsageCheck`

`UsageCheckFallback` when Commet does not answer.

## track

`commet.usage.track(...)`

`POST /usage/events` · operation `track-usage`

Track a usage event for a metered feature. Deducts from balance/credits if applicable.

### Parameters

- `feature_code` (`str`, required)
- `customer_id` (`str`, required)
- `event_id` (`str`, optional)
- `timestamp` (`str`, optional)
- `properties` (`list[TrackUsageParamsPropertiesItem]`, optional)
- `model` (`str`, optional) — Required when `inputTokens`, `outputTokens`, `cacheReadTokens` or `cacheWriteTokens` is sent. Cannot be combined with `value`.
- `input_tokens` (`int`, optional) — Required when `model`, `outputTokens`, `cacheReadTokens` or `cacheWriteTokens` is sent. Cannot be combined with `value`.
- `output_tokens` (`int`, optional) — Required when `model`, `inputTokens`, `cacheReadTokens` or `cacheWriteTokens` is sent. Cannot be combined with `value`.
- `value` (`float`, optional) — Defaults to `1` unless `model` is sent. Cannot be combined with `model`, `inputTokens`, `outputTokens`, `cacheReadTokens` or `cacheWriteTokens`.
- `cache_read_tokens` (`int`, optional) — Requires `model`, `inputTokens` and `outputTokens`. Cannot be combined with `value`.
- `cache_write_tokens` (`int`, optional) — Requires `model`, `inputTokens` and `outputTokens`. Cannot be combined with `value`.

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`UsageEvent`

## set

`commet.usage.set(...)`

`PUT /usage` · operation `set-usage`

Set a metered feature's usage to an exact value for the current period. Use the Idempotency-Key header to make retries safe.

### Parameters

- `customer_id` (`str`, required)
- `feature_code` (`str`, required)
- `value` (`int`, required)
- `reason` (`str`, optional)

### Request options

- `idempotency_key` (`str`, optional) — Unique key used to safely retry this write for 24 hours without applying it twice.

### Returns

`UsageAdjustment`
