# Schemas

Generated from Commet API version `2026-08-27`.

## Enums

### BillingInterval

- `"weekly"`
- `"monthly"`
- `"quarterly"`
- `"semiannual"`
- `"yearly"`
- `"one_time"`

### ConsumptionModel

- `"metered"`
- `"credits"`
- `"balance"`

### FeatureType

- `"boolean"`
- `"usage"`
- `"seats"`
- `"quota"`

### InvoiceType

- `"recurring"`
- `"overage"`
- `"plan_change"`
- `"adjustment"`
- `"credit_purchase"`
- `"balance_topup"`
- `"addon_activation"`
- `"one_time_payment"`
- `"reactivation"`
- `"resume"`
- `"prepayment"`

### PaymentMethod

- `"card"`
- `"oxxo"`
- `"mercado_pago"`
- `"google_pay"`
- `"smartpix"`
- `"apple_pay"`
- `"link"`
- `"nequi"`

### PaymentProvider

- `"stripe"`
- `"commet"`
- `"dlocal"`

### SubPaymentMethod

- `"credit_card"`
- `"debit_card"`
- `"prepaid_card"`
- `"bank_transfer"`
- `"account_money"`

### SubscriptionStatus

- `"draft"`
- `"pending_payment"`
- `"trialing"`
- `"active"`
- `"past_due"`
- `"paused"`
- `"canceled"`

### Timezone

- `"UTC"`
- `"America/New_York"`
- `"America/Chicago"`
- `"America/Denver"`
- `"America/Los_Angeles"`
- `"America/Sao_Paulo"`
- `"America/Mexico_City"`
- `"America/Buenos_Aires"`
- `"America/Santiago"`
- `"America/Bogota"`
- `"America/Lima"`
- `"America/Asuncion"`
- `"Europe/London"`
- `"Europe/Paris"`
- `"Europe/Berlin"`
- `"Europe/Madrid"`
- `"Asia/Tokyo"`
- `"Asia/Shanghai"`
- `"Asia/Singapore"`
- `"Asia/Dubai"`
- `"Australia/Sydney"`

### TransactionStatus

- `"pending"`
- `"succeeded"`
- `"failed"`
- `"refunded"`
- `"disputed"`

## Models

### ActiveAddon

- `slug` (`str`, required)
- `name` (`str`, required)
- `base_price` (`int`, required)
- `feature_code` (`str`, required)
- `feature_name` (`str`, required)
- `feature_type` (`FeatureType`, required)
- `consumption_model` (`Literal["boolean", "metered", "credits", "balance"]`, required)
- `activated_at` (`str`, required)
- `object` (`Literal["subscription_addon"]`, required)
- `livemode` (`bool`, required)

### AddedPlanToGroup

- `success` (`bool`, required)
- `object` (`Literal["plan_group_membership"]`, required)
- `livemode` (`bool`, required)

### Addon

- `id` (`str`, required)
- `name` (`str`, required)
- `slug` (`str`, required)
- `description` (`str | null`, required)
- `base_price` (`int`, required)
- `feature_code` (`str`, required)
- `feature_name` (`str`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `consumption_model` (`Literal["boolean", "metered", "credits", "balance"]`, required)
- `included_units` (`int | null`, required)
- `overage_rate` (`int | null`, required)
- `credit_cost` (`int | null`, required)
- `plan_ids` (`list[str]`, required) — Plans that sell the add-on.
- `object` (`Literal["addon"]`, required)
- `livemode` (`bool`, required)

### AddonsListActiveResult

- `object` (`Literal["list"]`, required)
- `data` (`list[ActiveAddon]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### AddonsListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[Addon]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### AddPlanFeatureParamsOverage

- `enabled` (`bool`, optional)
- `unit_price` (`int`, optional) — Must be above 0 when `enabled` is true, `pricingMode` is `fixed` and the plan is metered or balance.

### AddPlanPriceParamsMarketPricesItem

- `market_group_id` (`str`, required) — Public ID of a reusable pricing market group.
- `currency` (`Literal["usd", "ars", "brl", "clp", "cop", "pen", "uyu", "pyg", "bob", "mxn", "cad", "eur", "gbp", "jpy", "cny", "krw", "hkd", "sgd", "twd", "inr", "thb"]`, required) — Presentment currency configured for this plan and market.
- `price` (`int`, required) — Market price in the currency's minor unit.

### ApiKey

- `id` (`str`, required)
- `name` (`str`, required)
- `prefix` (`str`, required)
- `expires_at` (`str | null`, required)
- `last_used_at` (`str | null`, required)
- `created_at` (`str`, required)
- `object` (`Literal["api_key"]`, required)
- `livemode` (`bool`, required)

### ApiKeysListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[ApiKey]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### ArchivePlanExperimentParamsChangesItem

- `subscription_id` (`str`, required)
- `keep_on_version` (`Literal[True]`, optional) — Leave this subscriber on its version.
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"]`, optional)
- `seat_limit` (`Literal[True]`, optional) — Lower its seats to the version's limit at renewal.
- `remove_addon_ids` (`list[str]`, optional) — Add-ons it stops paying at renewal.
- `currency` (`str`, optional) — usd to charge it in USD from its renewal when the version does not sell the currency it pays, or the USD price of its country.

### BalanceAdjustment

- `amount` (`int`, required)
- `new_balance` (`int`, required)
- `reason` (`str | null`, required)
- `object` (`Literal["balance_transaction"]`, required)
- `livemode` (`bool`, required)

### BalanceTopup

- `amount` (`int`, required)
- `status` (`Literal["succeeded", "processing", "requires_checkout"]`, required) — `succeeded` when the payment was confirmed and the balance was added. `processing` when the payment method confirms later: the balance is added once the payment is confirmed, and nothing is added if it is declined. `requires_checkout` when `successUrl` was sent and the subscription has no saved payment method or the saved one was declined: the balance is added once the customer pays at `checkoutUrl`.
- `checkout_url` (`str`, optional) — Hosted checkout where the customer pays the purchase and saves the payment method. Present only when `status` is `requires_checkout`.
- `object` (`Literal["balance_topup"]`, required)
- `livemode` (`bool`, required)

### BatchCreateCustomersParamsCustomersItem

- `email` (`str`, required)
- `id` (`str`, optional)
- `external_id` (`str`, optional)
- `full_name` (`str`, optional)
- `tax_document` (`str`, optional)
- `business_tax_id` (`str`, optional) — Business tax ID, such as an EU VAT number, a Peruvian RUC or an Argentine CUIT, for the country of the customer's address; its type comes from that country. Where Commet collects tax and that ID exempts business buyers, a valid ID replaces consumer tax with the business treatment; elsewhere it is stored as sent and does not change any charge.
- `timezone` (`Timezone`, optional)
- `metadata` (`dict[str, Any]`, optional)
- `address` (`BatchCreateCustomersParamsCustomersItemAddress`, optional)

### BatchCreateCustomersParamsCustomersItemAddress

- `line1` (`str`, required)
- `line2` (`str`, optional)
- `city` (`str`, required)
- `state` (`str`, optional)
- `postal_code` (`str`, required)
- `country` (`str`, required)
- `region` (`str`, optional)

### BusinessTaxId

- `country` (`str`, required)
- `type` (`str`, required)
- `value` (`str`, required)

### ClaimLink

- `url` (`str`, required)
- `expires_at` (`str`, required)
- `object` (`Literal["claim_link"]`, required)
- `livemode` (`bool`, required)

### CreateApiKeyParamsPermissions

- `customer` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `subscription` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `invoice` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `usage` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `seat` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `plan` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `plan_group` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `feature` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `addon` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `offer` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `promo_code` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `payment` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `transaction` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `payout` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `test_clock` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `organization` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `api_key` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `credit_pack` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.
- `market_group` (`list[Literal["read", "write"]]`, optional) — Empty for no access, `read` to read, or `read` and `write`, in either order, to read and write. `write` requires `read`.

### CreateCustomerParamsAddress

- `line1` (`str`, required)
- `line2` (`str`, optional)
- `city` (`str`, required)
- `state` (`str`, optional)
- `postal_code` (`str`, required)
- `country` (`str`, required)
- `region` (`str`, optional)

### CreatedApiKey

- `id` (`str`, required)
- `name` (`str`, required)
- `api_key` (`str`, required)
- `prefix` (`str`, required)
- `expires_at` (`str`, required)
- `created_at` (`str`, required)
- `object` (`Literal["api_key"]`, required)
- `livemode` (`bool`, required)

### CreatedSubscription

- `id` (`str`, required)
- `customer_id` (`str`, required)
- `plan` (`CreatedSubscriptionPlan`, required)
- `name` (`str`, required)
- `description` (`str | null`, required)
- `status` (`SubscriptionStatus`, required)
- `billing_interval` (`BillingInterval | null`, required)
- `trial_ends_at` (`str | null`, required)
- `current_period` (`CreatedSubscriptionCurrentPeriod | null`, required)
- `cancellation` (`CreatedSubscriptionCancellation | null`, required)
- `cancel_at_period_end` (`bool`, required)
- `scheduled_plan_change` (`CreatedSubscriptionScheduledPlanChange | null`, required)
- `start_date` (`str`, required)
- `end_date` (`str | null`, required)
- `billing_day_of_month` (`int | null`, required)
- `next_billing_date` (`str | null`, required)
- `checkout_url` (`str | null`, required)
- `has_payment_method` (`bool`, required) — Whether Commet can charge this subscription on its own at its next charge (the trial end or the renewal). A trial that started without a payment method reports false until the customer adds one for this subscription; a payment method saved for another subscription does not count. A subscription on a free plan reports false.
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `plan_version` (`CreatedSubscriptionPlanVersion | null`, required) — The plan version whose terms the subscription has now. It keeps paying and receiving everything from this version until it is moved.
- `offer_applications` (`list[SubscriptionOfferApplication]`, required)
- `pause` (`CreatedSubscriptionPause | null`, required)
- `checkout_provider` (`PaymentProvider | null`, required) — Payment provider resolved for this checkout when the subscription response was created. This is an informational snapshot and may differ when the checkout is loaded if its country or the organization's routing changes.
- `price_id` (`str | null`, required)
- `object` (`Literal["subscription"]`, required)
- `livemode` (`bool`, required)

### CreatedSubscriptionCancellation

- `scheduled_at` (`str`, required)
- `reason` (`str | null`, required)
- `effective_at` (`str`, required)

### CreatedSubscriptionCurrentPeriod

- `start` (`str`, required)
- `end` (`str`, required)
- `days_remaining` (`float`, required)

### CreatedSubscriptionPause

Variants:

- `CreatedSubscriptionPauseVariant1`
- `CreatedSubscriptionPauseVariant2`

Discriminator: `status`

- `"scheduled"` → `CreatedSubscriptionPauseVariant1`
- `"active"` → `CreatedSubscriptionPauseVariant2`

### CreatedSubscriptionPauseVariant1

- `status` (`Literal["scheduled"]`, required)
- `mode` (`Literal["period_end"]`, required)
- `requested_at` (`str`, required)
- `effective_at` (`str`, required)
- `resume_at` (`str | null`, required)

### CreatedSubscriptionPauseVariant2

- `status` (`Literal["active"]`, required)
- `mode` (`Literal["immediate", "period_end"]`, required)
- `requested_at` (`str`, required)
- `effective_at` (`str`, required)
- `resume_at` (`str | null`, required)

### CreatedSubscriptionPlan

- `id` (`str`, required)
- `name` (`str`, required)

### CreatedSubscriptionPlanVersion

- `id` (`str`, required) — Public plan version ID.
- `label` (`str`, required) — Main versions are 1, 2, 3; an experiment's versions carry its own code, like price-test 2.

### CreatedSubscriptionScheduledPlanChange

- `change_type` (`Literal["plan_downgrade", "interval_change"]`, required) — plan_downgrade for a change to another plan that waits for the renewal, whatever the order of the plans; interval_change for a change of billing interval.
- `new_plan_id` (`str | null`, required)
- `new_plan_name` (`str | null`, required)
- `new_billing_interval` (`str | null`, required)
- `scheduled_for` (`str`, required)

### CreatedWebhook

- `id` (`str`, required)
- `url` (`str`, required)
- `events` (`list[str]`, required)
- `description` (`str | null`, required)
- `is_active` (`bool`, required)
- `api_version` (`str | null`, required)
- `created_at` (`str`, required)
- `secret_key` (`str`, required)
- `object` (`Literal["webhook"]`, required)
- `livemode` (`bool`, required)

### CreateOfferParamsPhasesItem

- `type` (`Literal["percentage", "amount_off", "fixed_price"]`, required)
- `duration_cycles` (`int | null`, required) — Cycles the phase lasts. `null` for a phase that never ends, which must be the last phase.
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, optional) — Unit the phase duration is counted in. Only a fixed-price phase may set it, because its amount is declared rather than derived from the plan. Defaults to the plan's own billing interval.
- `percentage` (`int`, optional) — Discount in basis points. 5000 means 50%. Required when `type` is `percentage`. Ignored when `type` is `amount_off` or `fixed_price`.
- `amounts` (`list[CreateOfferParamsPhasesItemAmountsItem]`, optional) — Each currency at most once, including a USD value. Each amount off is greater than 0. Required when `type` is `amount_off`. Ignored when `type` is `percentage` or `fixed_price`.
- `prices` (`list[CreateOfferParamsPhasesItemPricesItem]`, optional) — Each currency at most once, including a USD value. Each price meets its currency's minimum charge, unless every price is 0 (a gifted phase). Required when `type` is `fixed_price`. Ignored when `type` is `percentage` or `amount_off`.

### CreateOfferParamsPhasesItemAmountsItem

- `currency` (`str`, required) — One of usd, ars, brl, clp, cop, pen, uyu, pyg, bob, mxn, cad, eur, gbp, jpy, cny, krw, hkd, sgd, twd, inr, thb, in any case.
- `amount` (`int`, required) — Amount in the currency's minor unit (for example, cents for USD).

### CreateOfferParamsPhasesItemPricesItem

- `currency` (`str`, required) — One of usd, ars, brl, clp, cop, pen, uyu, pyg, bob, mxn, cad, eur, gbp, jpy, cny, krw, hkd, sgd, twd, inr, thb, in any case.
- `amount` (`int`, required) — Amount in the currency's minor unit (for example, cents for USD).

### CreatePlanExperimentParamsCurrenciesItem

- `currency` (`str`, required)
- `exchange_rate` (`float`, required)

### CreatePlanExperimentParamsPricesItem

- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"]`, required) — An interval the plan already sells. Prices not listed are copied unchanged from the current version.
- `price` (`int`, required) — USD price in the currency's minor unit (cents).
- `included_credits` (`int | null`, optional)
- `included_balance` (`int | null`, optional)
- `regional_prices` (`list[CreatePlanExperimentParamsPricesItemRegionalPricesItem]`, optional) — Per-currency amounts. A currency the current version does not sell also needs its exchangeRate in currencies; its amounts not listed here are derived from the USD price.

### CreatePlanExperimentParamsPricesItemRegionalPricesItem

- `currency` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int | null`, optional)

### CreatePlanExperimentVersionParamsCurrenciesItem

- `currency` (`str`, required)
- `exchange_rate` (`float`, required)

### CreatePlanExperimentVersionParamsPricesItem

- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"]`, required) — An interval the plan already sells. Prices not listed are copied unchanged from the current version.
- `price` (`int`, required) — USD price in the currency's minor unit (cents).
- `included_credits` (`int | null`, optional)
- `included_balance` (`int | null`, optional)
- `regional_prices` (`list[CreatePlanExperimentVersionParamsPricesItemRegionalPricesItem]`, optional) — Per-currency amounts. A currency the current version does not sell also needs its exchangeRate in currencies; its amounts not listed here are derived from the USD price.

### CreatePlanExperimentVersionParamsPricesItemRegionalPricesItem

- `currency` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int | null`, optional)

### CreatePlanMoveParamsChangesItem

- `subscription_id` (`str`, required)
- `keep_on_version` (`Literal[True]`, optional) — Leave this subscriber on its version.
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"]`, optional)
- `seat_limit` (`Literal[True]`, optional) — Lower its seats to the version's limit at renewal.
- `remove_addon_ids` (`list[str]`, optional) — Add-ons it stops paying at renewal.
- `currency` (`str`, optional) — usd to charge it in USD from its renewal when the version does not sell the currency it pays, or the USD price of its country.

### CreatePlanParamsPlanBalanceLimit

- `amount` (`int`, required) — The most plan balance a subscription spends in one window, in USD cents. Other currencies convert it with the plan's exchange rate unless the dashboard sets a custom amount for that currency.
- `interval` (`Literal["day", "week"]`, required) — The window length: `day` is 24 hours and `week` is 7 days, starting at the time of day of the subscription's billing anchor.

### CreatePlanParamsPlanCreditLimit

- `credits` (`int`, required) — The most plan credits a subscription spends in one window.
- `interval` (`Literal["day", "week"]`, required) — The window length: `day` is 24 hours and `week` is 7 days, starting at the time of day of the subscription's billing anchor.

### CreatePlanParamsPurchaseExpiry

- `count` (`int`, required) — How many intervals after each purchase it expires, from 1 to 120 months.
- `interval` (`Literal["month"]`, required) — The interval: `month`. A purchase made on a day the expiry month does not have expires on that month's last day.

### CreatePlanParamsUnusedPlanBalance

- `type` (`Literal["expire", "roll_over"]`, required) — `expire`: each reset replaces unused plan balance with the price's included balance. `roll_over`: unused plan balance rolls over: each reset adds the price's included balance to it.
- `max_plan_balance` (`int | null`, optional) — The most plan balance a subscription holds after a reset, in USD cents, including the balance that reset grants; balance above it expires. At least the included balance of every price. Other currencies convert it with the plan's exchange rate unless the dashboard sets a custom amount for that currency. null means no limit other than the largest storable amount, 2,147,483,647 cents. Required when `type` is `roll_over`. Ignored when `type` is `expire`.

### CreatePlanParamsUnusedPlanCredits

- `type` (`Literal["expire", "roll_over"]`, required) — `expire`: each reset replaces unused plan credits with the price's included credits. `roll_over`: unused plan credits roll over: each reset adds the price's included credits to them.
- `max_plan_credits` (`int | null`, optional) — The most plan credits a subscription holds after a reset, including the credits that reset grants; credits above it expire. At least the included credits of every price. null means no limit other than the largest storable balance, 2,147,483,647 plan credits. Required when `type` is `roll_over`. Ignored when `type` is `expire`.

### CreatePlanVersionParamsCurrenciesItem

- `currency` (`str`, required)
- `exchange_rate` (`float`, required)

### CreatePlanVersionParamsPricesItem

- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"]`, required) — An interval the plan already sells. Prices not listed are copied unchanged from the current version.
- `price` (`int`, required) — USD price in the currency's minor unit (cents).
- `included_credits` (`int | null`, optional)
- `included_balance` (`int | null`, optional)
- `regional_prices` (`list[CreatePlanVersionParamsPricesItemRegionalPricesItem]`, optional) — Per-currency amounts. A currency the current version does not sell also needs its exchangeRate in currencies; its amounts not listed here are derived from the USD price.

### CreatePlanVersionParamsPricesItemRegionalPricesItem

- `currency` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int | null`, optional)

### CreditGrant

- `credits` (`int`, required)
- `status` (`Literal["succeeded", "processing", "requires_checkout"]`, required) — `succeeded` when the payment was confirmed and the credits were added. `processing` when the payment method confirms later: the credits are added once the payment is confirmed, and nothing is added if it is declined. `requires_checkout` when `successUrl` was sent and the subscription has no saved payment method or the saved one was declined: the credits are added once the customer pays at `checkoutUrl`.
- `checkout_url` (`str`, optional) — Hosted checkout where the customer pays the purchase and saves the payment method. Present only when `status` is `requires_checkout`.
- `object` (`Literal["credit_grant"]`, required)
- `livemode` (`bool`, required)

### CreditPackListItem

- `id` (`str`, required)
- `name` (`str`, required)
- `description` (`str | null`, required)
- `credits` (`int`, required)
- `price` (`int`, required)
- `plan_ids` (`list[str]`, required) — Plans that sell the credit pack.
- `currency` (`str`, required)
- `object` (`Literal["credit_pack"]`, required)
- `livemode` (`bool`, required)

### CreditPacksListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[CreditPackListItem]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### Customer

- `id` (`str`, required)
- `external_id` (`str | null`, required)
- `full_name` (`str | null`, required)
- `email` (`str`, required)
- `tax_document` (`str | null`, required)
- `document_type` (`str | null`, required)
- `business_tax_id` (`BusinessTaxId | null`, required)
- `timezone` (`str | null`, required)
- `metadata` (`dict[str, Any] | null`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["customer"]`, required)
- `livemode` (`bool`, required)

### CustomerBatch

- `successful` (`list[CustomerBatchSuccessfulItem]`, required)
- `failed` (`list[CustomerBatchFailedItem]`, required)
- `object` (`Literal["customer_batch"]`, required)
- `livemode` (`bool`, required)

### CustomerBatchFailedItem

- `index` (`int`, required)
- `error` (`str`, required)
- `data` (`CustomerBatchFailedItemData`, required)

### CustomerBatchFailedItemData

- `id` (`str`, optional)
- `external_id` (`str`, optional)
- `email` (`str`, required)
- `full_name` (`str | null`, optional)
- `tax_document` (`str | null`, optional)
- `business_tax_id` (`str`, optional)
- `timezone` (`str`, optional)
- `metadata` (`dict[str, Any] | null`, optional)
- `address` (`CustomerBatchFailedItemDataAddress`, optional)

### CustomerBatchFailedItemDataAddress

- `line1` (`str`, required)
- `line2` (`str`, optional)
- `city` (`str`, required)
- `state` (`str`, optional)
- `postal_code` (`str`, required)
- `country` (`str`, required)
- `region` (`str`, optional)

### CustomerBatchSuccessfulItem

- `id` (`str`, required)
- `external_id` (`str | null`, required)
- `email` (`str`, required)

### CustomerCredit

- `id` (`str`, required)
- `amount` (`int`, required) — Original grant amount in the currency's smallest unit.
- `applied_amount` (`int`, required)
- `reversed_amount` (`int`, required)
- `revoked_amount` (`int`, required)
- `remaining_amount` (`int`, required)
- `currency` (`str`, required)
- `reason` (`str`, required)
- `source` (`Literal["dashboard", "api", "plan_change", "migration"]`, required)
- `expires_at` (`str | null`, required)
- `created_at` (`str`, required)
- `object` (`Literal["customer_credit"]`, required)
- `livemode` (`bool`, required)

### CustomerCreditRevocation

- `id` (`str`, required)
- `remaining_amount` (`int`, required)
- `revoked_amount` (`int`, required)
- `currency` (`str`, required)
- `object` (`Literal["customer_credit"]`, required)
- `livemode` (`bool`, required)

### CustomersListCreditsResult

- `object` (`Literal["list"]`, required)
- `data` (`list[CustomerCredit]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### CustomersListPlanGrantsResult

- `object` (`Literal["list"]`, required)
- `data` (`list[PlanGrant]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### CustomersListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[Customer]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### DeletedObject

- `id` (`str`, required)
- `deleted` (`Literal[True]`, required)
- `object` (`str`, required)
- `livemode` (`bool`, required)

### DeletedOffer

- `deleted` (`Literal[True]`, required)
- `object` (`Literal["offer"]`, required)
- `livemode` (`bool`, required)

### DeletedPlanRegionalPricing

- `deleted` (`Literal[True]`, required)
- `object` (`Literal["plan_regional_pricing"]`, required)
- `livemode` (`bool`, required)

### DeletedSubscriptionAddon

- `id` (`str`, required)
- `status` (`Literal["inactive"]`, required)
- `deactivated_at` (`str | null`, required)
- `object` (`Literal["subscription_addon"]`, required)
- `livemode` (`bool`, required)

### Feature

- `id` (`str`, required)
- `name` (`str`, required)
- `code` (`str`, required)
- `type` (`FeatureType`, required)
- `description` (`str | null`, required)
- `unit_name` (`str | null`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["feature"]`, required)
- `livemode` (`bool`, required)

### FeatureAccess

Variants:

- `FeatureAccessVariant1`
- `FeatureAccessVariant2`
- `FeatureAccessVariant3`
- `FeatureAccessVariant4`

Discriminator: `type`

- `"boolean"` → `FeatureAccessVariant1`
- `"usage"` → `FeatureAccessVariant2`
- `"seats"` → `FeatureAccessVariant3`
- `"quota"` → `FeatureAccessVariant4`

### FeatureAccessFallback

What the SDK returns in place of FeatureAccess when Commet does not answer: a 5xx, a timeout or a network error after the SDK's retries. Access is granted so an outage never blocks your product.

- `allowed` (`Literal[True]`, required) — Always true: the SDK grants access while Commet does not answer.
- `fallback` (`Literal[True]`, required) — Always true: the SDK built this answer because Commet did not answer.
- `code` (`str`, required) — The code the call sent.

### FeatureAccessListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[FeatureAccess]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### FeatureAccessVariant1

- `code` (`str`, required) — Unique feature code.
- `name` (`str`, required) — Display name of the feature.
- `unit_name` (`str | null`, required) — Display name for one product unit, or null when not applicable.
- `allowed` (`bool`, required) — Whether the customer can currently access or consume the feature.
- `type` (`Literal["boolean"]`, required)
- `enabled` (`bool`, required) — Whether the feature is enabled.
- `base_access` (`FeatureAccessVariant1BaseAccess | null`, optional)
- `object` (`Literal["feature_access"]`, required)
- `livemode` (`bool`, required)

### FeatureAccessVariant1BaseAccess

- `enabled` (`bool`, required)

### FeatureAccessVariant2

- `code` (`str`, required) — Unique feature code.
- `name` (`str`, required) — Display name of the feature.
- `unit_name` (`str | null`, required) — Display name for one product unit, or null when not applicable.
- `allowed` (`bool`, required) — Whether the customer can currently access or consume the feature.
- `type` (`Literal["usage"]`, required)
- `consumption` (`FeatureAccessVariant2Consumption`, required)
- `base_access` (`FeatureAccessVariant2BaseAccess | null`, optional)
- `object` (`Literal["feature_access"]`, required)
- `livemode` (`bool`, required)

### FeatureAccessVariant2BaseAccess

- `included_units` (`float`, required)
- `unlimited` (`bool`, required)

### FeatureAccessVariant2Consumption

Variants:

- `FeatureAccessVariant2ConsumptionVariant1`
- `FeatureAccessVariant2ConsumptionVariant2`
- `FeatureAccessVariant2ConsumptionVariant3`

Discriminator: `model`

- `"metered"` → `FeatureAccessVariant2ConsumptionVariant1`
- `"credits"` → `FeatureAccessVariant2ConsumptionVariant2`
- `"balance"` → `FeatureAccessVariant2ConsumptionVariant3`

### FeatureAccessVariant2ConsumptionVariant1

- `model` (`Literal["metered"]`, required) — Usage is measured against an included allowance and overage.
- `period` (`FeatureAccessVariant2ConsumptionVariant1Period`, required) — Time range used to calculate this feature's consumption.
- `units_used` (`float`, required) — Product units recorded during the period.
- `included_units` (`float`, required) — Product units included in the subscription for the period.
- `remaining_units` (`float`, optional) — Included units not yet consumed. Absent when usage is unlimited.
- `unlimited` (`bool`, required) — Whether the feature has no usage limit.
- `overage` (`FeatureAccessVariant2ConsumptionVariant1Overage`, required)

### FeatureAccessVariant2ConsumptionVariant1Overage

- `enabled` (`bool`, required) — Whether usage above the included amount is allowed and billed.
- `units` (`float`, required) — Units consumed above the included amount.
- `unit_price` (`FeatureAccessVariant2ConsumptionVariant1OverageUnitPrice`, optional) — Price for one additional product unit.

### FeatureAccessVariant2ConsumptionVariant1OverageUnitPrice

- `amount` (`int`, required) — Integer rate amount. Divide by scale to obtain the price.
- `currency` (`str`, required) — Lowercase ISO 4217 currency code.
- `scale` (`Literal[10000]`, required) — Divide amount by scale to obtain the major-unit price.

### FeatureAccessVariant2ConsumptionVariant1Period

- `start` (`str`, required) — Inclusive usage period start.
- `end` (`str`, required) — Exclusive usage period end.

### FeatureAccessVariant2ConsumptionVariant2

- `model` (`Literal["credits"]`, required) — Product usage consumes credits from a shared pool.
- `period` (`FeatureAccessVariant2ConsumptionVariant2Period`, required) — Time range used to calculate this feature's consumption.
- `units_used` (`float`, required) — Product units recorded during the period.
- `credits_per_unit` (`int`, required) — Credits deducted for each product unit.
- `credits_consumed` (`float`, required) — Actual credits deducted by this feature during the period.
- `unlimited` (`bool`, required) — Whether the plan credits are unlimited: usage never spends them and only the plan credit limit caps it.
- `available_units` (`int`, optional) — Additional product units available from the current shared credit pool at this feature's conversion rate. Absent when unlimited is true.

### FeatureAccessVariant2ConsumptionVariant2Period

- `start` (`str`, required) — Inclusive usage period start.
- `end` (`str`, required) — Exclusive usage period end.

### FeatureAccessVariant2ConsumptionVariant3

- `model` (`Literal["balance"]`, required) — Product usage deducts money from a shared balance.
- `period` (`FeatureAccessVariant2ConsumptionVariant3Period`, required) — Time range used to calculate this feature's consumption.
- `units_used` (`float`, required) — Product units recorded during the period.
- `spent` (`FeatureAccessVariant2ConsumptionVariant3Spent`, required) — Actual money deducted for this feature during the period.
- `unlimited` (`bool`, required) — Whether the plan balance is unlimited: usage never spends it and only the plan balance limit caps it.
- `available_units` (`int`, optional) — Estimated additional units available from the current shared balance at this feature's fixed price. Absent for dynamic pricing and when unlimited is true.
- `unit_price` (`FeatureAccessVariant2ConsumptionVariant3UnitPrice`, optional) — Price for one additional product unit.

### FeatureAccessVariant2ConsumptionVariant3Period

- `start` (`str`, required) — Inclusive usage period start.
- `end` (`str`, required) — Exclusive usage period end.

### FeatureAccessVariant2ConsumptionVariant3Spent

- `amount` (`int`, required) — Amount in the currency's smallest unit.
- `currency` (`str`, required) — Lowercase ISO 4217 currency code.

### FeatureAccessVariant2ConsumptionVariant3UnitPrice

- `amount` (`int`, required) — Integer rate amount. Divide by scale to obtain the price.
- `currency` (`str`, required) — Lowercase ISO 4217 currency code.
- `scale` (`Literal[10000]`, required) — Divide amount by scale to obtain the major-unit price.

### FeatureAccessVariant3

- `code` (`str`, required) — Unique feature code.
- `name` (`str`, required) — Display name of the feature.
- `unit_name` (`str | null`, required) — Display name for one product unit, or null when not applicable.
- `allowed` (`bool`, required) — Whether the customer can currently access or consume the feature.
- `type` (`Literal["seats"]`, required)
- `usage` (`FeatureAccessVariant3Usage`, required)
- `base_access` (`FeatureAccessVariant3BaseAccess | null`, optional)
- `object` (`Literal["feature_access"]`, required)
- `livemode` (`bool`, required)

### FeatureAccessVariant3BaseAccess

- `included_units` (`float`, required)
- `unlimited` (`bool`, required)

### FeatureAccessVariant3Usage

- `period` (`FeatureAccessVariant3UsagePeriod`, required) — Time range used to calculate this feature's consumption.
- `units_used` (`float`, required) — Current units assigned or in use.
- `included_units` (`float`, required) — Units included in the subscription for the period.
- `remaining_units` (`float`, optional) — Included units still available. Absent when usage is unlimited.
- `unlimited` (`bool`, required) — Whether the feature has no usage limit.
- `overage` (`FeatureAccessVariant3UsageOverage`, required)

### FeatureAccessVariant3UsageOverage

- `enabled` (`bool`, required) — Whether usage above the included amount is allowed and billed.
- `units` (`float`, required) — Units consumed above the included amount.
- `unit_price` (`FeatureAccessVariant3UsageOverageUnitPrice`, optional) — Price for one additional product unit.

### FeatureAccessVariant3UsageOverageUnitPrice

- `amount` (`int`, required) — Integer rate amount. Divide by scale to obtain the price.
- `currency` (`str`, required) — Lowercase ISO 4217 currency code.
- `scale` (`Literal[10000]`, required) — Divide amount by scale to obtain the major-unit price.

### FeatureAccessVariant3UsagePeriod

- `start` (`str`, required) — Inclusive usage period start.
- `end` (`str`, required) — Exclusive usage period end.

### FeatureAccessVariant4

- `code` (`str`, required) — Unique feature code.
- `name` (`str`, required) — Display name of the feature.
- `unit_name` (`str | null`, required) — Display name for one product unit, or null when not applicable.
- `allowed` (`bool`, required) — Whether the customer can currently access or consume the feature.
- `type` (`Literal["quota"]`, required)
- `usage` (`FeatureAccessVariant4Usage`, required)
- `base_access` (`FeatureAccessVariant4BaseAccess | null`, optional)
- `object` (`Literal["feature_access"]`, required)
- `livemode` (`bool`, required)

### FeatureAccessVariant4BaseAccess

- `included_units` (`float`, required)
- `unlimited` (`bool`, required)

### FeatureAccessVariant4Usage

- `period` (`FeatureAccessVariant4UsagePeriod`, required) — Time range used to calculate this feature's consumption.
- `units_used` (`float`, required) — Current units assigned or in use.
- `included_units` (`float`, required) — Units included in the subscription for the period.
- `remaining_units` (`float`, optional) — Included units still available. Absent when usage is unlimited.
- `unlimited` (`bool`, required) — Whether the feature has no usage limit.
- `overage` (`FeatureAccessVariant4UsageOverage`, required)
- `billed_units` (`float`, required) — Highest quota reached during the period and used for billing.

### FeatureAccessVariant4UsageOverage

- `enabled` (`bool`, required) — Whether usage above the included amount is allowed and billed.
- `units` (`float`, required) — Units consumed above the included amount.
- `unit_price` (`FeatureAccessVariant4UsageOverageUnitPrice`, optional) — Price for one additional product unit.

### FeatureAccessVariant4UsageOverageUnitPrice

- `amount` (`int`, required) — Integer rate amount. Divide by scale to obtain the price.
- `currency` (`str`, required) — Lowercase ISO 4217 currency code.
- `scale` (`Literal[10000]`, required) — Divide amount by scale to obtain the major-unit price.

### FeatureAccessVariant4UsagePeriod

- `start` (`str`, required) — Inclusive usage period start.
- `end` (`str`, required) — Exclusive usage period end.

### FeaturesListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[Feature]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### Invoice

- `id` (`str`, required)
- `customer_id` (`str`, required)
- `subscription_id` (`str | null`, required)
- `invoice_number` (`str`, required)
- `status` (`Literal["draft", "outstanding", "paid", "void", "uncollectible"]`, required)
- `invoice_type` (`InvoiceType`, required)
- `currency` (`str`, required)
- `subtotal` (`int`, required)
- `discount_amount` (`int`, required)
- `tax_amount` (`int`, required)
- `total` (`int`, required)
- `period_start` (`str`, required)
- `period_end` (`str`, required)
- `issue_date` (`str`, required)
- `due_date` (`str`, required)
- `memo` (`str | null`, required)
- `metadata` (`dict[str, Any]`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `credit_applied` (`int`, required)
- `plan_name` (`str | null`, required)
- `po_number` (`str | null`, required)
- `reference` (`str | null`, required)
- `line_items` (`list[InvoiceLineItemsItem]`, required)
- `object` (`Literal["invoice"]`, required)
- `livemode` (`bool`, required)

### InvoiceDownload

- `url` (`str`, required)
- `expires_at` (`str`, required)
- `object` (`Literal["invoice_download_link"]`, required)
- `livemode` (`bool`, required)

### InvoiceLineItemsItem

- `line_type` (`Literal["plan_base", "feature_overage", "feature_seats", "feature_quota", "discount", "promo_code_discount", "credit", "balance_overage", "addon_base", "one_time", "prepaid_period"]`, required)
- `feature_name` (`str | null`, required)
- `description` (`str`, required)
- `quantity` (`int`, required)
- `unit_amount` (`int`, required)
- `amount` (`int`, required)
- `included_amount` (`int | null`, required)
- `used_amount` (`int | null`, required)
- `overage_amount` (`int | null`, required)
- `discount_type` (`str | null`, required)
- `discount_value` (`int | null`, required)
- `discount_name` (`str | null`, required)
- `charge_type` (`Literal["standard", "advance", "true_up"]`, required)

### InvoiceListItem

- `id` (`str`, required)
- `customer_id` (`str`, required)
- `subscription_id` (`str | null`, required)
- `invoice_number` (`str`, required)
- `status` (`Literal["draft", "outstanding", "paid", "void", "uncollectible"]`, required)
- `invoice_type` (`InvoiceType`, required)
- `currency` (`str`, required)
- `subtotal` (`int`, required)
- `discount_amount` (`int`, required)
- `tax_amount` (`int`, required)
- `total` (`int`, required)
- `period_start` (`str`, required)
- `period_end` (`str`, required)
- `issue_date` (`str`, required)
- `due_date` (`str`, required)
- `memo` (`str | null`, required)
- `metadata` (`dict[str, Any]`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["invoice"]`, required)
- `livemode` (`bool`, required)

### InvoicesListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[InvoiceListItem]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### KeptOnVersion

- `subscription_id` (`str`, required)
- `kept_on_version` (`Literal[True]`, required)
- `object` (`Literal["kept_on_version"]`, required)
- `livemode` (`bool`, required)

### ManagedBy

Variants:

- `Literal["dub"]`
- `None`

### Market

- `id` (`str`, required)
- `name` (`str`, required)
- `country_codes` (`list[str]`, required)
- `metadata` (`dict[str, Any]`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["market"]`, required)
- `livemode` (`bool`, required)

### MarketsListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[Market]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### Offer

- `id` (`str`, required)
- `name` (`str`, required)
- `phases` (`list[OfferPhasesItem]`, required)
- `metadata` (`dict[str, Any]`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `active` (`bool`, required)
- `plan_ids` (`list[str]`, required) — Plans the offer is limited to. Empty when it applies to any plan.
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"] | null`, required) — Billing interval the offer is limited to. Null when it applies to any interval.
- `managed_by` (`ManagedBy`, required) — Integration that manages this record, or null when the merchant does. While an integration manages it, its terms change only in that integration and edits answer 409 managed_by_integration.
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["offer"]`, required)
- `livemode` (`bool`, required)

### OfferPhasesItem

Variants:

- `OfferPhasesItemVariant1`
- `OfferPhasesItemVariant2`
- `OfferPhasesItemVariant3`

Discriminator: `type`

- `"percentage"` → `OfferPhasesItemVariant1`
- `"amount_off"` → `OfferPhasesItemVariant2`
- `"fixed_price"` → `OfferPhasesItemVariant3`

### OfferPhasesItemVariant1

- `type` (`Literal["percentage"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required) — Unit the phase duration is counted in. Only a fixed-price phase may set it, because its amount is declared rather than derived from the plan. Defaults to the plan's own billing interval.
- `percentage` (`int`, required) — Discount in basis points. 5000 means 50%.

### OfferPhasesItemVariant2

- `type` (`Literal["amount_off"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required) — Unit the phase duration is counted in. Only a fixed-price phase may set it, because its amount is declared rather than derived from the plan. Defaults to the plan's own billing interval.
- `amounts` (`list[OfferPhasesItemVariant2AmountsItem]`, required)

### OfferPhasesItemVariant2AmountsItem

- `currency` (`str`, required)
- `amount` (`int`, required) — Amount in the currency's minor unit (for example, cents for USD).

### OfferPhasesItemVariant3

- `type` (`Literal["fixed_price"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required) — Unit the phase duration is counted in. Only a fixed-price phase may set it, because its amount is declared rather than derived from the plan. Defaults to the plan's own billing interval.
- `prices` (`list[OfferPhasesItemVariant3PricesItem]`, required)

### OfferPhasesItemVariant3PricesItem

- `currency` (`str`, required)
- `amount` (`int`, required) — Amount in the currency's minor unit (for example, cents for USD).

### OffersListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[Offer]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### Payment

- `payment_context` (`PaymentPaymentContext | null`, required) — Charge context captured for new payments. Null for historical payments with no captured context.
- `id` (`str`, required)
- `customer_id` (`str | null`, required)
- `kind` (`Literal["link", "charge"]`, required)
- `status` (`Literal["pending", "processing", "succeeded", "requires_action", "failed", "canceled"]`, required)
- `provider` (`Literal["stripe", "commet", "dlocal"]`, required)
- `amount_subtotal` (`int`, required)
- `tax_amount` (`int`, required)
- `amount_total` (`int`, required)
- `currency` (`str`, required)
- `description` (`str`, required)
- `metadata` (`dict[str, Any] | null`, required)
- `url` (`str | null`, required)
- `expires_at` (`str | null`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["payment"]`, required)
- `livemode` (`bool`, required)

### PaymentMethodUpdateCheckout

- `checkout_url` (`str`, required)
- `object` (`Literal["checkout_session"]`, required)
- `livemode` (`bool`, required)

### PaymentPaymentContext

- `reason` (`Literal["first_subscription_payment", "trial_conversion", "recurring_billing", "plan_change", "reactivation", "subscription_resume", "one_time_payment", "overage", "adjustment", "addon_activation", "prepayment"]`, required) — The original reason for the charge. Recovery never replaces this reason.
- `payment_link_id` (`str | null`, required) — The public payment link ID, independently of the reason, or null when no payment link originated the charge.
- `recovery` (`PaymentPaymentContextRecovery | null`, required)

### PaymentPaymentContextRecovery

Variants:

- `PaymentPaymentContextRecoveryVariant1`
- `PaymentPaymentContextRecoveryVariant2`

Discriminator: `type`

- `"payment_recovery"` → `PaymentPaymentContextRecoveryVariant1`
- `"dunning_retry"` → `PaymentPaymentContextRecoveryVariant2`

### PaymentPaymentContextRecoveryVariant1

- `type` (`Literal["payment_recovery"]`, required)

### PaymentPaymentContextRecoveryVariant2

- `type` (`Literal["dunning_retry"]`, required)
- `attempt` (`int`, required) — Current retry, starting at 1. The original decline is not a retry.
- `max_attempts` (`int`, required) — Total retries applicable to this charge's dunning schedule.

### PaymentsListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[Payment]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### Payout

- `id` (`str`, required)
- `status` (`Literal["pending", "in_transit", "paid", "failed", "canceled"]`, required)
- `amount` (`int`, required)
- `fee` (`int`, required)
- `net_amount` (`int`, required)
- `currency` (`str`, required)
- `description` (`str | null`, required)
- `provider_transfer_id` (`str`, required)
- `created_at` (`str`, required)
- `object` (`Literal["payout"]`, required)
- `livemode` (`bool`, required)

### PayoutBankAccount

- `id` (`str`, required)
- `provider_external_account_id` (`str | null`, required)
- `holder_name` (`str`, required)
- `last4` (`str`, required)
- `bank_name` (`str | null`, required)
- `country` (`str`, required)
- `currency` (`str`, required)
- `account_type` (`Literal["checking", "savings"] | null`, required)
- `is_default` (`bool`, required)
- `status` (`Literal["active", "errored"]`, required)
- `created_at` (`str`, required)
- `object` (`Literal["payout_bank_account"]`, required)
- `livemode` (`bool`, required)

### Plan

- `id` (`str`, required)
- `name` (`str`, required)
- `code` (`str`, required)
- `description` (`str | null`, required)
- `consumption_model` (`ConsumptionModel | null`, required)
- `is_public` (`bool`, required)
- `is_default` (`bool`, required)
- `is_free` (`bool`, required)
- `block_on_exhaustion` (`bool | null`, required) — Credits and balance plans: true stops usage when the plan and purchased amounts run out; false lets usage continue and bills the missing amount as overage at the next renewal (credits at the price per credit). Trials and free plans always stop.
- `unused_plan_credits` (`PlanUnusedPlanCredits | null`, required) — Credits plans only; null for other consumption models. What happens to unused plan credits at each reset. Purchased credits never count toward maxPlanCredits and expire only under purchaseExpiry.
- `unlimited_plan_credits` (`bool | null`, required) — Credits plans only; null for other consumption models. true when the plan credits are unlimited: usage never spends them and only planCreditLimit caps it.
- `plan_credit_limit` (`PlanPlanCreditLimit | null`, required) — Credits plans only. The most plan credits a subscription spends per day or per week; null means no limit.
- `unused_plan_balance` (`PlanUnusedPlanBalance | null`, required) — Balance plans only; null for other consumption models. What happens to unused plan balance at each reset. Purchased balance never counts toward maxPlanBalance and expires only under purchaseExpiry.
- `unlimited_plan_balance` (`bool | null`, required) — Balance plans only; null for other consumption models. true when the plan balance is unlimited: usage never spends it and only planBalanceLimit caps it.
- `plan_balance_limit` (`PlanPlanBalanceLimit | null`, required) — Balance plans only. The most plan balance a subscription spends per day or per week, in USD cents; null means no limit.
- `purchase_expiry` (`PlanPurchaseExpiry | null`, required) — Credits and balance plans. How long after each purchase the purchased credits or loaded balance expire; null means they never expire.
- `sort_order` (`int`, required)
- `plan_group_id` (`str | null`, required)
- `metadata` (`dict[str, Any] | null`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `features` (`list[PlanFeaturesItem]`, required)
- `prices` (`list[PlanPricesItem]`, required)
- `exchange_rates` (`list[PlanExchangeRatesItem]`, required)
- `countries` (`list[PlanCountriesItem]`, required) — Countries with their own currency or prices in the current version. Buyers from any other country pay the USD prices.
- `object` (`Literal["plan"]`, required)
- `livemode` (`bool`, required)

### PlanChange

Variants:

- `PlanChangeVariant1`
- `PlanChangeVariant2`
- `PlanChangeVariant3`
- `PlanChangeVariant4`

Discriminator: `outcome`

- `"requires_checkout"` → `PlanChangeVariant1`
- `"scheduled"` → `PlanChangeVariant2`
- `"completed"` → `PlanChangeVariant3`
- `"processing"` → `PlanChangeVariant4`

### PlanChangeVariant1

- `outcome` (`Literal["requires_checkout"]`, required)
- `requires_checkout` (`Literal[True]`, required)
- `checkout_url` (`str`, required)
- `offer_application` (`PlanChangeVariant1OfferApplication`, optional)
- `object` (`Literal["plan_change"]`, required)
- `livemode` (`bool`, required)

### PlanChangeVariant1OfferApplication

- `id` (`str`, required)
- `offer_id` (`str`, required)
- `name` (`str`, required)
- `currency` (`str`, required)
- `subtotal` (`int`, required) — Subtotal in the currency's minor unit.
- `discount_amount` (`int`, required) — Discount in the currency's minor unit.
- `total` (`int`, required) — Total in the currency's minor unit.
- `phases` (`list[PlanChangeVariant1OfferApplicationPhasesItem]`, required)
- `applies_to` (`PlanChangeVariant1OfferApplicationAppliesTo`, required)

### PlanChangeVariant1OfferApplicationAppliesTo

Variants:

- `PlanChangeVariant1OfferApplicationAppliesToVariant1`
- `PlanChangeVariant1OfferApplicationAppliesToVariant2`
- `PlanChangeVariant1OfferApplicationAppliesToVariant3`

Discriminator: `type`

- `"plan_price"` → `PlanChangeVariant1OfferApplicationAppliesToVariant1`
- `"addon"` → `PlanChangeVariant1OfferApplicationAppliesToVariant2`
- `"credit_pack"` → `PlanChangeVariant1OfferApplicationAppliesToVariant3`

### PlanChangeVariant1OfferApplicationAppliesToVariant1

- `type` (`Literal["plan_price"]`, required)
- `id` (`str`, required)

### PlanChangeVariant1OfferApplicationAppliesToVariant2

- `type` (`Literal["addon"]`, required)
- `id` (`str`, required)

### PlanChangeVariant1OfferApplicationAppliesToVariant3

- `type` (`Literal["credit_pack"]`, required)
- `id` (`str`, required)

### PlanChangeVariant1OfferApplicationPhasesItem

Variants:

- `PlanChangeVariant1OfferApplicationPhasesItemVariant1`
- `PlanChangeVariant1OfferApplicationPhasesItemVariant2`
- `PlanChangeVariant1OfferApplicationPhasesItemVariant3`
- `PlanChangeVariant1OfferApplicationPhasesItemVariant4`

Discriminator: `type`

- `"free_trial"` → `PlanChangeVariant1OfferApplicationPhasesItemVariant1`
- `"percentage"` → `PlanChangeVariant1OfferApplicationPhasesItemVariant2`
- `"amount_off"` → `PlanChangeVariant1OfferApplicationPhasesItemVariant3`
- `"fixed_price"` → `PlanChangeVariant1OfferApplicationPhasesItemVariant4`

### PlanChangeVariant1OfferApplicationPhasesItemVariant1

- `type` (`Literal["free_trial"]`, required)
- `duration_days` (`int`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)

### PlanChangeVariant1OfferApplicationPhasesItemVariant2

- `type` (`Literal["percentage"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `percentage` (`int`, required) — Discount in basis points. 5000 means 50%.

### PlanChangeVariant1OfferApplicationPhasesItemVariant3

- `type` (`Literal["amount_off"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `amount` (`int`, required) — Discount in the application currency's minor unit.

### PlanChangeVariant1OfferApplicationPhasesItemVariant4

- `type` (`Literal["fixed_price"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `price` (`int`, required) — Fixed price in the application currency's minor unit.

### PlanChangeVariant2

- `outcome` (`Literal["scheduled"]`, required)
- `id` (`str`, required)
- `scheduled` (`Literal[True]`, required)
- `scheduled_for` (`str`, required)
- `change_type` (`Literal["subscription.plan_downgrade", "subscription.interval_change", "subscription.cancel"]`, required) — subscription.plan_downgrade for a change to another plan that waits for the renewal, whatever the order of the plans; subscription.interval_change for a change of billing interval.
- `customer_id` (`str`, required)
- `new_plan_id` (`str`, optional)
- `new_plan_name` (`str`, optional)
- `new_billing_interval` (`str`, optional)
- `seat_limit_warning` (`PlanChangeVariant2SeatLimitWarning`, optional)
- `object` (`Literal["plan_change"]`, required)
- `livemode` (`bool`, required)

### PlanChangeVariant2SeatLimitWarning

- `feature_code` (`str`, required)
- `feature_name` (`str`, required)
- `current_seats` (`int`, required)
- `included` (`int`, required)
- `new_plan_name` (`str`, required)
- `effective_date` (`str`, required)

### PlanChangeVariant3

- `outcome` (`Literal["completed"]`, required)
- `id` (`str`, required)
- `scheduled` (`Literal[False]`, required)
- `customer_id` (`str`, required)
- `previous_plan` (`PlanChangeVariant3PreviousPlan`, required)
- `current_plan` (`PlanChangeVariant3CurrentPlan`, required)
- `billing_interval` (`str`, required)
- `billing` (`PlanChangeVariant3Billing`, required)
- `invoice_id` (`str`, optional)
- `offer_application` (`PlanChangeVariant3OfferApplication`, optional)
- `object` (`Literal["plan_change"]`, required)
- `livemode` (`bool`, required)

### PlanChangeVariant3Billing

- `credit` (`int`, required)
- `credits_applied` (`int`, required)
- `charge` (`int`, required)
- `tax_amount` (`int`, required)
- `net_amount` (`int`, required)
- `total_charged` (`int`, required)
- `remaining_credit_balance` (`int`, required) — Amount, in cents of the subscription's currency, that this change added to the customer's balance: credit for unused prepaid periods plus the credit left from the previous plan after paying the new one. 0 when nothing was added.

### PlanChangeVariant3CurrentPlan

- `id` (`str`, required)
- `name` (`str`, required)
- `price` (`int`, required)

### PlanChangeVariant3OfferApplication

- `id` (`str`, required)
- `offer_id` (`str`, required)
- `name` (`str`, required)
- `currency` (`str`, required)
- `subtotal` (`int`, required) — Subtotal in the currency's minor unit.
- `discount_amount` (`int`, required) — Discount in the currency's minor unit.
- `total` (`int`, required) — Total in the currency's minor unit.
- `phases` (`list[PlanChangeVariant3OfferApplicationPhasesItem]`, required)
- `applies_to` (`PlanChangeVariant3OfferApplicationAppliesTo`, required)

### PlanChangeVariant3OfferApplicationAppliesTo

Variants:

- `PlanChangeVariant3OfferApplicationAppliesToVariant1`
- `PlanChangeVariant3OfferApplicationAppliesToVariant2`
- `PlanChangeVariant3OfferApplicationAppliesToVariant3`

Discriminator: `type`

- `"plan_price"` → `PlanChangeVariant3OfferApplicationAppliesToVariant1`
- `"addon"` → `PlanChangeVariant3OfferApplicationAppliesToVariant2`
- `"credit_pack"` → `PlanChangeVariant3OfferApplicationAppliesToVariant3`

### PlanChangeVariant3OfferApplicationAppliesToVariant1

- `type` (`Literal["plan_price"]`, required)
- `id` (`str`, required)

### PlanChangeVariant3OfferApplicationAppliesToVariant2

- `type` (`Literal["addon"]`, required)
- `id` (`str`, required)

### PlanChangeVariant3OfferApplicationAppliesToVariant3

- `type` (`Literal["credit_pack"]`, required)
- `id` (`str`, required)

### PlanChangeVariant3OfferApplicationPhasesItem

Variants:

- `PlanChangeVariant3OfferApplicationPhasesItemVariant1`
- `PlanChangeVariant3OfferApplicationPhasesItemVariant2`
- `PlanChangeVariant3OfferApplicationPhasesItemVariant3`
- `PlanChangeVariant3OfferApplicationPhasesItemVariant4`

Discriminator: `type`

- `"free_trial"` → `PlanChangeVariant3OfferApplicationPhasesItemVariant1`
- `"percentage"` → `PlanChangeVariant3OfferApplicationPhasesItemVariant2`
- `"amount_off"` → `PlanChangeVariant3OfferApplicationPhasesItemVariant3`
- `"fixed_price"` → `PlanChangeVariant3OfferApplicationPhasesItemVariant4`

### PlanChangeVariant3OfferApplicationPhasesItemVariant1

- `type` (`Literal["free_trial"]`, required)
- `duration_days` (`int`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)

### PlanChangeVariant3OfferApplicationPhasesItemVariant2

- `type` (`Literal["percentage"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `percentage` (`int`, required) — Discount in basis points. 5000 means 50%.

### PlanChangeVariant3OfferApplicationPhasesItemVariant3

- `type` (`Literal["amount_off"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `amount` (`int`, required) — Discount in the application currency's minor unit.

### PlanChangeVariant3OfferApplicationPhasesItemVariant4

- `type` (`Literal["fixed_price"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `price` (`int`, required) — Fixed price in the application currency's minor unit.

### PlanChangeVariant3PreviousPlan

- `id` (`str`, required)
- `name` (`str`, required)

### PlanChangeVariant4

- `outcome` (`Literal["processing"]`, required)
- `invoice_id` (`str`, required)
- `object` (`Literal["plan_change"]`, required)
- `livemode` (`bool`, required)

### PlanCountriesItem

- `country` (`str`, required) — ISO country code.
- `currency` (`str`, required) — The currency buyers from the country pay, USD included.
- `prices` (`list[PlanCountriesItemPricesItem]`, required)
- `addons` (`list[PlanCountriesItemAddonsItem]`, required) — Every add-on the version sells, priced for the country.
- `credit_packs` (`list[PlanCountriesItemCreditPacksItem]`, required) — Deprecated: always empty. Credit packs no longer exist; customers buy credits by quantity at the plan's price per credit.

### PlanCountriesItemAddonsItem

- `addon_id` (`str`, required)
- `price` (`int`, required) — What buyers from the country pay for the add-on, in the currency's minor unit.
- `manual` (`bool`, required) — True when set by hand; false when it follows the add-on's USD price at the exchange rate.

### PlanCountriesItemCreditPacksItem

- `credit_pack_id` (`str`, required)
- `price` (`int`, required)
- `manual` (`bool`, required)

### PlanCountriesItemPricesItem

- `billing_interval` (`BillingInterval`, required)
- `price` (`int`, required) — The country's price in the currency's minor unit.
- `manual` (`bool`, required) — True when set by hand; false when it follows the USD base at the exchange rate.

### PlanDraft

- `id` (`str`, required) — Public plan draft ID.
- `from_version_id` (`str`, required) — The version the draft started from.
- `changes` (`list[PlanDraftChangesItem]`, required) — What the draft changes against the version it started from.
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["plan_draft"]`, required)
- `livemode` (`bool`, required)

### PlanDraftChangesItem

- `key` (`str`, required) — Identifies the change; send it to undo just this change.
- `section` (`str`, required) — Where the change is: Price, Trial, a rules section, Add-ons, or a country.
- `country` (`str | null`, required) — ISO country code when the change belongs to one country.
- `label` (`str`, required) — What changed, such as Monthly price.
- `before` (`str | null`, required) — The value before, formatted.
- `after` (`str | null`, required) — The value now, formatted.

### PlanDraftPublication

- `preview` (`bool`, required)
- `version` (`PlanDraftPublicationVersion | null`, required) — The published version. Null for a preview.
- `move_id` (`str | null`, required) — The move of subscribers, if any.
- `subscribers` (`PlanDraftPublicationSubscribers | null`, required)
- `object` (`Literal["plan_draft_publication"]`, required)
- `livemode` (`bool`, required)

### PlanDraftPublicationSubscribers

- `moving` (`int`, required)
- `kept_on_version` (`int`, required)
- `needs_achange` (`int`, required) — Left on their version because no change makes them fit; they show among the subscribers that need a change.
- `left_out` (`list[PlanDraftPublicationSubscribersLeftOutItem]`, required)

### PlanDraftPublicationSubscribersLeftOutItem

- `subscription_id` (`str`, required)
- `code` (`str`, required)
- `message` (`str`, required)

### PlanDraftPublicationVersion

- `id` (`str`, required) — Public plan version ID.
- `label` (`str`, required) — The plan's versions are numbered 1, 2, 3; an experiment's own versions read with its code, such as price-test 2.
- `number` (`int | null`, required) — The plan's version number. Null for a version that only belongs to an experiment; an experiment version made current takes the next number.
- `experiment` (`PlanDraftPublicationVersionExperiment | null`, required) — The experiment this version belongs to, if any.
- `is_current` (`bool`, required) — Whether new buyers get this version.
- `parent_version_id` (`str | null`, required) — The version this one was created from.
- `subscription_count` (`int`, required) — Active, trialing, past due and paused subscriptions on it.
- `max_plan_credits` (`int | null`, required)
- `max_plan_balance` (`int | null`, required)
- `prices` (`list[PlanDraftPublicationVersionPricesItem]`, required)
- `created_at` (`str`, required)

### PlanDraftPublicationVersionExperiment

- `code` (`str`, required) — The experiment's code, as sold with planCode.
- `version` (`int`, required) — Its number within the experiment.

### PlanDraftPublicationVersionPricesItem

- `id` (`str`, required) — Public plan price ID.
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"]`, required)
- `price` (`int`, required)
- `included_credits` (`int | null`, required)
- `included_balance` (`int | null`, required)
- `regional_prices` (`list[PlanDraftPublicationVersionPricesItemRegionalPricesItem]`, required)

### PlanDraftPublicationVersionPricesItemRegionalPricesItem

- `currency` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int | null`, required)

### PlanExchangeRatesItem

- `currency` (`str`, required)
- `exchange_rate` (`float`, required)

### PlanExperiment

- `id` (`str`, required) — Public plan experiment ID.
- `code` (`str`, required) — The code to sell it with as planCode, such as pro:price-test. It always sells the experiment's latest version while running, and the plan's current version once closed.
- `status` (`Literal["running", "won", "archived"]`, required) — running sells its latest version; won became the plan's current version; archived stopped selling.
- `started_from_version_id` (`str`, required) — The plan's version that was current when it started.
- `latest_version_id` (`str`, required) — Its latest version.
- `sells_version_id` (`str`, required) — The version its code sells to new buyers today.
- `subscription_count` (`int`, required) — Active, trialing, past due and paused subscriptions on its versions.
- `created_at` (`str`, required)
- `closed_at` (`str | null`, required)
- `object` (`Literal["plan_experiment"]`, required)
- `livemode` (`bool`, required)

### PlanExperimentArchive

- `experiment` (`PlanExperimentArchiveExperiment`, required)
- `move_id` (`str | null`, required) — The move of its subscribers, or null when they stay.
- `object` (`Literal["plan_experiment_archive"]`, required)
- `livemode` (`bool`, required)

### PlanExperimentArchiveExperiment

- `id` (`str`, required) — Public plan experiment ID.
- `code` (`str`, required) — The code to sell it with as planCode, such as pro:price-test. It always sells the experiment's latest version while running, and the plan's current version once closed.
- `status` (`Literal["running", "won", "archived"]`, required) — running sells its latest version; won became the plan's current version; archived stopped selling.
- `started_from_version_id` (`str`, required) — The plan's version that was current when it started.
- `latest_version_id` (`str`, required) — Its latest version.
- `sells_version_id` (`str`, required) — The version its code sells to new buyers today.
- `subscription_count` (`int`, required) — Active, trialing, past due and paused subscriptions on its versions.
- `created_at` (`str`, required)
- `closed_at` (`str | null`, required)

### PlanFeature

- `plan_id` (`str`, required)
- `feature_id` (`str`, required)
- `enabled` (`bool`, required)
- `included_amount` (`int`, required)
- `unlimited` (`bool`, required)
- `overage` (`PlanFeatureOverage`, required)
- `credits_per_unit` (`int | null`, required)
- `pricing_mode` (`Literal["fixed", "ai_model"]`, required)
- `margin` (`int | null`, required)
- `object` (`Literal["plan_feature"]`, required)
- `livemode` (`bool`, required)

### PlanFeatureOverage

- `enabled` (`bool`, required)
- `unit_price` (`int`, required)

### PlanFeaturesItem

- `code` (`str`, required)
- `name` (`str`, required)
- `type` (`FeatureType`, required)
- `unit_name` (`str | null`, required)
- `enabled` (`bool`, required)
- `included_amount` (`int | null`, required)
- `unlimited` (`bool`, required)
- `overage` (`PlanFeaturesItemOverage | null`, required)
- `regional_prices` (`list[PlanFeaturesItemRegionalPricesItem]`, required)

### PlanFeaturesItemOverage

- `enabled` (`bool`, required)
- `model` (`Literal["per_unit"] | null`, required)
- `unit_price` (`int | null`, required)

### PlanFeaturesItemRegionalPricesItem

- `currency` (`str`, required)
- `overage_unit_price` (`int | null`, required)
- `auto_synced` (`bool`, required)

### PlanGrant

- `id` (`str`, required)
- `customer_id` (`str`, required)
- `subscription_id` (`str`, required)
- `base_plan_id` (`str`, required)
- `plan_id` (`str`, required)
- `plan_release_id` (`str`, required)
- `status` (`Literal["active", "expired", "revoked"]`, required)
- `duration` (`Literal["cycles", "until_date", "until_revoked"]`, required)
- `duration_cycles` (`int | null`, required)
- `starts_at` (`str`, required)
- `expires_at` (`str | null`, required)
- `reason` (`str`, required)
- `source` (`Literal["dashboard", "api"]`, required)
- `revoked_at` (`str | null`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `events` (`list[PlanGrantEventsItem]`, required)
- `object` (`Literal["plan_grant"]`, required)
- `livemode` (`bool`, required)

### PlanGrantEventsItem

- `id` (`str`, required)
- `type` (`Literal["created", "updated", "expired", "revoked"]`, required)
- `reason` (`str`, required)
- `source` (`Literal["dashboard", "api", "system"]`, required)
- `previous_expires_at` (`str | null`, required)
- `expires_at` (`str | null`, required)
- `duration` (`Literal["cycles", "until_date", "until_revoked"] | null`, required)
- `duration_cycles` (`int | null`, required)
- `requested_expires_at` (`str | null`, required)
- `created_at` (`str`, required)

### PlanGroup

- `id` (`str`, required)
- `name` (`str`, required)
- `description` (`str | null`, required)
- `is_public` (`bool`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["plan_group"]`, required)
- `livemode` (`bool`, required)

### PlanGroupDetail

- `id` (`str`, required)
- `name` (`str`, required)
- `description` (`str | null`, required)
- `is_public` (`bool`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `plans` (`list[PlanGroupDetailPlansItem]`, required)
- `object` (`Literal["plan_group"]`, required)
- `livemode` (`bool`, required)

### PlanGroupDetailPlansItem

- `id` (`str`, required)
- `name` (`str`, required)
- `sort_order` (`int`, required)

### PlanGroupsListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[PlanGroup]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### PlanMove

- `id` (`str | null`, required) — Public move ID. Null for a preview, which records nothing.
- `to_version_id` (`str`, required)
- `from_version_ids` (`list[str]`, required) — The versions its subscribers are moving from.
- `effective` (`Literal["now", "period_end"]`, required)
- `preview` (`bool`, required)
- `status` (`Literal["checking", "blocked", "checked", "moving", "completed", "canceled"]`, required) — checked is a preview where everyone fits; moving while subscribers wait for their move; completed once every move ran; canceled after it was canceled.
- `counts` (`PlanMoveCounts`, required)
- `subscriptions` (`list[PlanMoveSubscriptionsItem]`, required)
- `created_at` (`str | null`, required)
- `completed_at` (`str | null`, required)
- `canceled_at` (`str | null`, required)
- `object` (`Literal["plan_move"]`, required)
- `livemode` (`bool`, required)

### PlanMoveCounts

- `moving` (`int`, required)
- `moved` (`int`, required)
- `needs_achange` (`int`, required)
- `left_out` (`int`, required)
- `canceled` (`int`, required)
- `kept_on_version` (`int`, required)

### PlanMoveSubscriptionsItem

- `subscription_id` (`str`, required)
- `status` (`Literal["moving", "moved", "needs_a_change", "left_out", "canceled", "kept_on_version"]`, required) — moving waits for its renewal or is being moved; moved is on the destination; needs_a_change could not move and keeps its version until it is resolved or kept; left_out was not moved because it was not active, trialing or past due, such as a paused subscription (invalid_subscription_status), or because a listed subscription was already on the destination (no_change_requested); canceled was canceled before it moved; kept_on_version was left on its version by the merchant.
- `code` (`str | null`, required)
- `message` (`str | null`, required)

### PlanPlanBalanceLimit

- `amount` (`int`, required) — The most plan balance a subscription spends in one window, in USD cents. Other currencies convert it with the plan's exchange rate unless the dashboard sets a custom amount for that currency.
- `interval` (`Literal["day", "week"]`, required) — The window length: `day` is 24 hours and `week` is 7 days, starting at the time of day of the subscription's billing anchor.

### PlanPlanCreditLimit

- `credits` (`int`, required) — The most plan credits a subscription spends in one window.
- `interval` (`Literal["day", "week"]`, required) — The window length: `day` is 24 hours and `week` is 7 days, starting at the time of day of the subscription's billing anchor.

### PlanPrice

- `id` (`str`, required) — Public plan price ID.
- `plan_id` (`str`, required)
- `billing_interval` (`BillingInterval`, required)
- `price` (`int`, required) — Price in the currency's minor unit (for example, cents for USD).
- `is_default` (`bool`, required)
- `trial_days` (`int`, required)
- `trial_requires_payment_method` (`bool | null`, required) — Whether the price's free trial needs a payment method to start. When false, a new subscription starts trialing right away without checkout; without a payment method added by the trial end, the customer moves to the plan group's default plan, or the subscription is canceled when there is none. Null when the price has no trial.
- `included_balance` (`int | null`, required)
- `included_credits` (`int | null`, required)
- `offer_id` (`str | null`, required) — Automatic introductory offer for this price.
- `inherits_from_price_id` (`str | null`, required) — Deprecated. Always null.
- `metadata` (`dict[str, Any]`, required) — Application metadata. Variant display names may use metadata.name.
- `market_prices` (`list[PlanPriceMarketPricesItem]`, required) — Deprecated. Always empty.
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["plan_price"]`, required)
- `livemode` (`bool`, required)

### PlanPriceMarketPricesItem

- `market_group_id` (`str`, required) — Public pricing market group ID.
- `currency` (`str`, required) — Presentment currency for this market.
- `price` (`int`, required) — Market price in the currency's minor unit.

### PlanPricesItem

- `id` (`str`, required) — Public plan price ID.
- `billing_interval` (`BillingInterval`, required)
- `price` (`int`, required) — Price in the currency's minor unit (for example, cents for USD).
- `is_default` (`bool`, required)
- `trial_days` (`int`, required)
- `trial_requires_payment_method` (`bool | null`, required) — Whether the price's free trial needs a payment method to start. When false, a new subscription starts trialing right away without checkout; without a payment method added by the trial end, the customer moves to the plan group's default plan, or the subscription is canceled when there is none. Null when the price has no trial.
- `included_balance` (`int | null`, required)
- `included_credits` (`int | null`, required)
- `offer_id` (`str | null`, required) — Automatic introductory offer for this price. Pass a Promotional Offer ID when creating a subscription to override it.
- `inherits_from_price_id` (`str | null`, required) — Deprecated. Always null.
- `metadata` (`dict[str, Any]`, required) — Application metadata. Variant display names may use metadata.name.
- `market_prices` (`list[PlanPricesItemMarketPricesItem]`, required) — Deprecated. Always empty.
- `regional_prices` (`list[PlanPricesItemRegionalPricesItem]`, required)

### PlanPricesItemMarketPricesItem

- `market_group_id` (`str`, required) — Public pricing market group ID.
- `currency` (`str`, required) — Presentment currency for this market.
- `price` (`int`, required) — Market price in the currency's minor unit.

### PlanPricesItemRegionalPricesItem

- `currency` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int | null`, required)
- `auto_synced` (`bool`, required)

### PlanPurchaseExpiry

- `count` (`int`, required) — How many intervals after each purchase it expires, from 1 to 120 months.
- `interval` (`Literal["month"]`, required) — The interval: `month`. A purchase made on a day the expiry month does not have expires on that month's last day.

### PlanRegionalPricing

- `price_id` (`str`, required)
- `overrides` (`list[PlanRegionalPricingOverridesItem]`, required)
- `object` (`Literal["plan_regional_pricing"]`, required)
- `livemode` (`bool`, required)

### PlanRegionalPricingOverridesItem

- `currency` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int`, optional)

### PlanRegionalPricingResult

- `plan_id` (`str`, required)
- `currency` (`str`, required)
- `exchange_rate` (`float`, required)
- `prices_configured` (`int`, required)
- `features_configured` (`int`, required)
- `object` (`Literal["plan_regional_pricing"]`, required)
- `livemode` (`bool`, required)

### PlansListDraftsResult

- `object` (`Literal["list"]`, required)
- `data` (`list[PlanDraft]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### PlansListExperimentsResult

- `object` (`Literal["list"]`, required)
- `data` (`list[PlanExperiment]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### PlansListMovesResult

- `object` (`Literal["list"]`, required)
- `data` (`list[PlanMove]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### PlansListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[Plan]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### PlansListSubscribersNeedingAChangeResult

- `object` (`Literal["list"]`, required)
- `data` (`list[SubscriberNeedingAChange]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### PlansListVersionsResult

- `object` (`Literal["list"]`, required)
- `data` (`list[PlanVersion]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### PlanUnusedPlanBalance

Variants:

- `PlanUnusedPlanBalanceVariant1`
- `PlanUnusedPlanBalanceVariant2`

Discriminator: `type`

- `"expire"` → `PlanUnusedPlanBalanceVariant1`
- `"roll_over"` → `PlanUnusedPlanBalanceVariant2`

### PlanUnusedPlanBalanceVariant1

- `type` (`Literal["expire"]`, required)

### PlanUnusedPlanBalanceVariant2

- `type` (`Literal["roll_over"]`, required)
- `max_plan_balance` (`int | null`, required) — The most plan balance a subscription holds after a reset, in USD cents, including the balance that reset grants; balance above it expires. At least the included balance of every price. Other currencies convert it with the plan's exchange rate unless the dashboard sets a custom amount for that currency. null means no limit other than the largest storable amount, 2,147,483,647 cents.

### PlanUnusedPlanCredits

Variants:

- `PlanUnusedPlanCreditsVariant1`
- `PlanUnusedPlanCreditsVariant2`

Discriminator: `type`

- `"expire"` → `PlanUnusedPlanCreditsVariant1`
- `"roll_over"` → `PlanUnusedPlanCreditsVariant2`

### PlanUnusedPlanCreditsVariant1

- `type` (`Literal["expire"]`, required)

### PlanUnusedPlanCreditsVariant2

- `type` (`Literal["roll_over"]`, required)
- `max_plan_credits` (`int | null`, required) — The most plan credits a subscription holds after a reset, including the credits that reset grants; credits above it expire. At least the included credits of every price. null means no limit other than the largest storable balance, 2,147,483,647 plan credits.

### PlanVersion

- `id` (`str`, required) — Public plan version ID.
- `label` (`str`, required) — The plan's versions are numbered 1, 2, 3; an experiment's own versions read with its code, such as price-test 2.
- `number` (`int | null`, required) — The plan's version number. Null for a version that only belongs to an experiment; an experiment version made current takes the next number.
- `experiment` (`PlanVersionExperiment | null`, required) — The experiment this version belongs to, if any.
- `is_current` (`bool`, required) — Whether new buyers get this version.
- `parent_version_id` (`str | null`, required) — The version this one was created from.
- `subscription_count` (`int`, required) — Active, trialing, past due and paused subscriptions on it.
- `max_plan_credits` (`int | null`, required)
- `max_plan_balance` (`int | null`, required)
- `prices` (`list[PlanVersionPricesItem]`, required)
- `created_at` (`str`, required)
- `object` (`Literal["plan_version"]`, required)
- `livemode` (`bool`, required)

### PlanVersionComparison

- `version_id` (`str`, required) — The version the changes start from.
- `against_version_id` (`str`, required) — The version they end at.
- `changes` (`list[PlanVersionComparisonChangesItem]`, required) — Every term that differs, the plan's first and then each country.
- `object` (`Literal["plan_version_comparison"]`, required)
- `livemode` (`bool`, required)

### PlanVersionComparisonChangesItem

- `key` (`str`, required) — Identifies the change; send it to undo just this change.
- `section` (`str`, required) — Where the change is: Price, Trial, a rules section, Add-ons, or a country.
- `country` (`str | null`, required) — ISO country code when the change belongs to one country.
- `label` (`str`, required) — What changed, such as Monthly price.
- `before` (`str | null`, required) — The value before, formatted.
- `after` (`str | null`, required) — The value now, formatted.

### PlanVersionExperiment

- `code` (`str`, required) — The experiment's code, as sold with planCode.
- `version` (`int`, required) — Its number within the experiment.

### PlanVersionPricesItem

- `id` (`str`, required) — Public plan price ID.
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"]`, required)
- `price` (`int`, required)
- `included_credits` (`int | null`, required)
- `included_balance` (`int | null`, required)
- `regional_prices` (`list[PlanVersionPricesItemRegionalPricesItem]`, required)

### PlanVersionPricesItemRegionalPricesItem

- `currency` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int | null`, required)

### PortalAccess

- `portal_url` (`str`, required)
- `object` (`Literal["portal_session"]`, required)
- `livemode` (`bool`, required)

### PrepaidPeriodsCheckout

- `checkout_url` (`str`, required)
- `object` (`Literal["checkout_session"]`, required)
- `livemode` (`bool`, required)

### PreviewChange

- `currency` (`str`, required)
- `current_plan_credit` (`int`, required)
- `new_plan_charge` (`int`, required)
- `current_plan_overage` (`int`, optional) — Extra usage of the current plan that the change charges. Returned when effective is now.
- `new_plan_extra_seats` (`int`, optional) — Seats above the new plan's included amount that the change charges. Returned when effective is now.
- `estimated_total` (`int`, required) — Amount before taxes and customer credit. With effective now it is newPlanCharge plus currentPlanOverage and newPlanExtraSeats, minus currentPlanCredit, and never below 0. Without effective it leaves out the extra usage and the extra seats.
- `effective_date` (`str`, required)
- `days_remaining` (`int`, required)
- `total_days` (`int`, required)
- `is_upgrade` (`bool`, required)
- `deactivated_addons` (`list[PreviewChangeDeactivatedAddonsItem]`, required) — Active add-ons that the version the change moves the subscription to does not sell. The change deactivates them when it applies.
- `offer_application` (`PreviewChangeOfferApplication`, optional)
- `object` (`Literal["plan_change_preview"]`, required)
- `livemode` (`bool`, required)

### PreviewChangeDeactivatedAddonsItem

- `addon_id` (`str`, required)
- `name` (`str`, required)

### PreviewChangeOfferApplication

- `id` (`str`, required)
- `offer_id` (`str`, required)
- `name` (`str`, required)
- `currency` (`str`, required)
- `subtotal` (`int`, required) — Subtotal in the currency's minor unit.
- `discount_amount` (`int`, required) — Discount in the currency's minor unit.
- `total` (`int`, required) — Total in the currency's minor unit.
- `phases` (`list[PreviewChangeOfferApplicationPhasesItem]`, required)
- `applies_to` (`PreviewChangeOfferApplicationAppliesTo`, required)

### PreviewChangeOfferApplicationAppliesTo

Variants:

- `PreviewChangeOfferApplicationAppliesToVariant1`
- `PreviewChangeOfferApplicationAppliesToVariant2`
- `PreviewChangeOfferApplicationAppliesToVariant3`

Discriminator: `type`

- `"plan_price"` → `PreviewChangeOfferApplicationAppliesToVariant1`
- `"addon"` → `PreviewChangeOfferApplicationAppliesToVariant2`
- `"credit_pack"` → `PreviewChangeOfferApplicationAppliesToVariant3`

### PreviewChangeOfferApplicationAppliesToVariant1

- `type` (`Literal["plan_price"]`, required)
- `id` (`str`, required)

### PreviewChangeOfferApplicationAppliesToVariant2

- `type` (`Literal["addon"]`, required)
- `id` (`str`, required)

### PreviewChangeOfferApplicationAppliesToVariant3

- `type` (`Literal["credit_pack"]`, required)
- `id` (`str`, required)

### PreviewChangeOfferApplicationPhasesItem

Variants:

- `PreviewChangeOfferApplicationPhasesItemVariant1`
- `PreviewChangeOfferApplicationPhasesItemVariant2`
- `PreviewChangeOfferApplicationPhasesItemVariant3`
- `PreviewChangeOfferApplicationPhasesItemVariant4`

Discriminator: `type`

- `"free_trial"` → `PreviewChangeOfferApplicationPhasesItemVariant1`
- `"percentage"` → `PreviewChangeOfferApplicationPhasesItemVariant2`
- `"amount_off"` → `PreviewChangeOfferApplicationPhasesItemVariant3`
- `"fixed_price"` → `PreviewChangeOfferApplicationPhasesItemVariant4`

### PreviewChangeOfferApplicationPhasesItemVariant1

- `type` (`Literal["free_trial"]`, required)
- `duration_days` (`int`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)

### PreviewChangeOfferApplicationPhasesItemVariant2

- `type` (`Literal["percentage"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `percentage` (`int`, required) — Discount in basis points. 5000 means 50%.

### PreviewChangeOfferApplicationPhasesItemVariant3

- `type` (`Literal["amount_off"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `amount` (`int`, required) — Discount in the application currency's minor unit.

### PreviewChangeOfferApplicationPhasesItemVariant4

- `type` (`Literal["fixed_price"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `price` (`int`, required) — Fixed price in the application currency's minor unit.

### PromoCode

- `id` (`str`, required)
- `code` (`str`, required)
- `offer_id` (`str`, required)
- `billing_interval` (`BillingInterval | null`, required)
- `max_redemptions` (`int | null`, required)
- `expires_at` (`str | null`, required)
- `is_active` (`bool`, required)
- `redemption_count` (`int`, required)
- `first_purchase_only` (`bool`, required) — Whether the code only applies to a customer's first purchase: one with no paid invoice above zero and no paid subscription.
- `managed_by` (`ManagedBy`, required) — Integration that manages this record, or null when the merchant does. While an integration manages it, its terms change only in that integration and edits answer 409 managed_by_integration.
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["promo_code"]`, required)
- `livemode` (`bool`, required)

### PromoCodesListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[PromoCode]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### PublishPlanDraftParamsChangesItem

- `subscription_id` (`str`, required)
- `keep_on_version` (`Literal[True]`, optional) — Leave this subscriber on its version.
- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"]`, optional)
- `seat_limit` (`Literal[True]`, optional) — Lower its seats to the version's limit at renewal.
- `remove_addon_ids` (`list[str]`, optional) — Add-ons it stops paying at renewal.
- `currency` (`str`, optional) — usd to charge it in USD from its renewal when the version does not sell the currency it pays, or the USD price of its country.

### QuotaGetAllResult

- `object` (`Literal["list"]`, required)
- `data` (`list[UsageQuota]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### ReactivatedSubscription

- `subscription_id` (`str`, required)
- `invoice_id` (`str`, required)
- `status` (`Literal["processing", "succeeded"]`, required)
- `offer_application` (`ReactivatedSubscriptionOfferApplication`, optional)
- `object` (`Literal["subscription_reactivation"]`, required)
- `livemode` (`bool`, required)

### ReactivatedSubscriptionOfferApplication

- `id` (`str`, required)
- `offer_id` (`str`, required)
- `name` (`str`, required)
- `currency` (`str`, required)
- `subtotal` (`int`, required) — Subtotal in the currency's minor unit.
- `discount_amount` (`int`, required) — Discount in the currency's minor unit.
- `total` (`int`, required) — Total in the currency's minor unit.
- `phases` (`list[ReactivatedSubscriptionOfferApplicationPhasesItem]`, required)
- `applies_to` (`ReactivatedSubscriptionOfferApplicationAppliesTo`, required)

### ReactivatedSubscriptionOfferApplicationAppliesTo

Variants:

- `ReactivatedSubscriptionOfferApplicationAppliesToVariant1`
- `ReactivatedSubscriptionOfferApplicationAppliesToVariant2`
- `ReactivatedSubscriptionOfferApplicationAppliesToVariant3`

Discriminator: `type`

- `"plan_price"` → `ReactivatedSubscriptionOfferApplicationAppliesToVariant1`
- `"addon"` → `ReactivatedSubscriptionOfferApplicationAppliesToVariant2`
- `"credit_pack"` → `ReactivatedSubscriptionOfferApplicationAppliesToVariant3`

### ReactivatedSubscriptionOfferApplicationAppliesToVariant1

- `type` (`Literal["plan_price"]`, required)
- `id` (`str`, required)

### ReactivatedSubscriptionOfferApplicationAppliesToVariant2

- `type` (`Literal["addon"]`, required)
- `id` (`str`, required)

### ReactivatedSubscriptionOfferApplicationAppliesToVariant3

- `type` (`Literal["credit_pack"]`, required)
- `id` (`str`, required)

### ReactivatedSubscriptionOfferApplicationPhasesItem

Variants:

- `ReactivatedSubscriptionOfferApplicationPhasesItemVariant1`
- `ReactivatedSubscriptionOfferApplicationPhasesItemVariant2`
- `ReactivatedSubscriptionOfferApplicationPhasesItemVariant3`
- `ReactivatedSubscriptionOfferApplicationPhasesItemVariant4`

Discriminator: `type`

- `"free_trial"` → `ReactivatedSubscriptionOfferApplicationPhasesItemVariant1`
- `"percentage"` → `ReactivatedSubscriptionOfferApplicationPhasesItemVariant2`
- `"amount_off"` → `ReactivatedSubscriptionOfferApplicationPhasesItemVariant3`
- `"fixed_price"` → `ReactivatedSubscriptionOfferApplicationPhasesItemVariant4`

### ReactivatedSubscriptionOfferApplicationPhasesItemVariant1

- `type` (`Literal["free_trial"]`, required)
- `duration_days` (`int`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)

### ReactivatedSubscriptionOfferApplicationPhasesItemVariant2

- `type` (`Literal["percentage"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `percentage` (`int`, required) — Discount in basis points. 5000 means 50%.

### ReactivatedSubscriptionOfferApplicationPhasesItemVariant3

- `type` (`Literal["amount_off"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `amount` (`int`, required) — Discount in the application currency's minor unit.

### ReactivatedSubscriptionOfferApplicationPhasesItemVariant4

- `type` (`Literal["fixed_price"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)
- `price` (`int`, required) — Fixed price in the application currency's minor unit.

### RecoveryLink

- `url` (`str`, required)
- `token` (`str`, required)
- `object` (`Literal["recovery_link"]`, required)
- `livemode` (`bool`, required)

### Refund

- `id` (`str`, required)
- `transaction_id` (`str`, required)
- `amount` (`int`, required)
- `currency` (`str`, required)
- `charge_id` (`str | null`, required)
- `status` (`Literal["pending", "requires_action", "succeeded", "failed", "canceled"]`, required)
- `reason` (`Literal["duplicate", "fraudulent", "requested_by_customer"] | null`, required)
- `object` (`Literal["refund"]`, required)
- `livemode` (`bool`, required)

### RemovedPlanFeature

- `id` (`str`, required)
- `removed` (`Literal[True]`, required)
- `object` (`Literal["plan_feature"]`, required)
- `livemode` (`bool`, required)

### RemovedPlanFromGroup

- `id` (`str`, required)
- `removed` (`bool`, required)
- `object` (`Literal["plan_group_membership"]`, required)
- `livemode` (`bool`, required)

### ReorderedPlans

- `reordered` (`bool`, required)
- `object` (`Literal["plan_group_order"]`, required)
- `livemode` (`bool`, required)

### SeatBalance

- `current` (`int`, required)
- `as_of` (`str`, required)
- `object` (`Literal["seat_balance"]`, required)
- `livemode` (`bool`, required)

### SeatBalanceCollection

- `balances` (`dict[str, SeatBalanceCollectionBalancesValue]`, required)
- `object` (`Literal["seat_balance_collection"]`, required)
- `livemode` (`bool`, required)

### SeatBalanceCollectionBalancesValue

- `current` (`int`, required)
- `as_of` (`str`, required)

### SeatEvent

- `id` (`str`, required)
- `customer_id` (`str`, required)
- `feature_code` (`str`, required)
- `previous_balance` (`int`, required)
- `new_balance` (`int`, required)
- `ts` (`str`, required)
- `created_at` (`str`, required)
- `object` (`Literal["seat_event"]`, required)
- `livemode` (`bool`, required)

### SeatsSetAllResult

- `object` (`Literal["list"]`, required)
- `data` (`list[SeatEvent]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### SentInvoice

- `sent` (`bool`, required)
- `sent_at` (`str`, required)
- `object` (`Literal["invoice_delivery"]`, required)
- `livemode` (`bool`, required)

### SetPlanRegionalPricingParamsFeaturesItem

- `feature_id` (`str`, required) — The feature's ID (`ftr_…`) or its code.
- `overage_unit_price` (`int`, required)

### SetPlanRegionalPricingParamsPricesItem

- `price_id` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int`, optional)

### SubscriberNeedingAChange

- `subscription_id` (`str`, required)
- `move_id` (`str`, required) — The move it could not complete.
- `from_version_id` (`str`, required) — The version it stays on.
- `to_version_id` (`str`, required) — The version it could not move to.
- `code` (`str`, required) — Why it could not move.
- `message` (`str`, required)
- `object` (`Literal["subscriber_needing_a_change"]`, required)
- `livemode` (`bool`, required)

### Subscription

- `id` (`str`, required)
- `customer_id` (`str`, required)
- `plan` (`SubscriptionPlan`, required)
- `name` (`str`, required)
- `description` (`str | null`, required)
- `status` (`SubscriptionStatus`, required)
- `billing_interval` (`BillingInterval | null`, required)
- `trial_ends_at` (`str | null`, required)
- `current_period` (`SubscriptionCurrentPeriod | null`, required)
- `cancellation` (`SubscriptionCancellation | null`, required)
- `cancel_at_period_end` (`bool`, required)
- `scheduled_plan_change` (`SubscriptionScheduledPlanChange | null`, required)
- `start_date` (`str`, required)
- `end_date` (`str | null`, required)
- `billing_day_of_month` (`int | null`, required)
- `next_billing_date` (`str | null`, required)
- `checkout_url` (`str | null`, required)
- `has_payment_method` (`bool`, required) — Whether Commet can charge this subscription on its own at its next charge (the trial end or the renewal). A trial that started without a payment method reports false until the customer adds one for this subscription; a payment method saved for another subscription does not count. A subscription on a free plan reports false.
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `plan_version` (`SubscriptionPlanVersion | null`, required) — The plan version whose terms the subscription has now. It keeps paying and receiving everything from this version until it is moved.
- `offer_applications` (`list[SubscriptionOfferApplication]`, required)
- `pause` (`SubscriptionPause | null`, required)
- `scheduled_version_change` (`SubscriptionScheduledVersionChange | null`, required) — A move to another version of the plan pending for the next renewal.
- `plan_grant` (`SubscriptionPlanGrant`, optional)
- `consumption_model` (`ConsumptionModel | null`, required)
- `features` (`list[SubscriptionFeaturesItem]`, required)
- `credits` (`SubscriptionCredits | null`, required)
- `balance` (`SubscriptionBalance | null`, required)
- `price_id` (`str | null`, required)
- `object` (`Literal["subscription"]`, required)
- `livemode` (`bool`, required)

### SubscriptionAddon

- `addon_id` (`str`, required)
- `status` (`Literal["active", "processing", "requires_checkout"]`, required) — `active` when the add-on is active. `processing` when the payment method confirms later: the add-on is activated once the payment is confirmed, and stays inactive if it is declined. `requires_checkout` when `successUrl` was sent and the subscription has no saved payment method or the saved one was declined: the add-on is activated once the customer pays at `checkoutUrl`.
- `prorated_charge` (`int`, required)
- `checkout_url` (`str`, optional) — Hosted checkout where the customer pays the purchase and saves the payment method. Present only when `status` is `requires_checkout`.
- `object` (`Literal["subscription_addon"]`, required)
- `livemode` (`bool`, required)

### SubscriptionAutoTopUp

- `enabled` (`bool`, required) — Whether top-ups run automatically: credits bought on a credits plan, balance added on a balance plan. Always false when the plan does not sell credits or has balance top-ups turned off.
- `threshold` (`int | null`, required) — The available amount at or below which a top-up runs, or null when never configured: credits (plan plus purchased) on a credits plan, minor units of the subscription currency (plan plus purchased balance) on a balance plan.
- `quantity` (`int | null`, required) — Credits each top-up buys on a credits plan, or null when never configured or on a balance plan.
- `amount` (`int | null`, required) — Minor units of the subscription currency each top-up adds on a balance plan, charged plus tax, or null when never configured or on a credits plan.
- `max_per_period` (`int | null`, required) — Maximum top-ups per renewal period, or null when never configured.
- `status` (`Literal["active", "paused", "off"]`, required) — active tops up when the available amount reaches the threshold; paused stops after three consecutive failed top-ups, or after one whose charge could not be refunded, until the payment method changes, a credit purchase or balance top-up succeeds or it is saved enabled again; off tops up nothing.
- `top_ups_this_period` (`int`, required) — Top-ups made in the current renewal period.
- `period_resets_at` (`str | null`, required) — When the top-up count of the period resets, or null before the subscription starts its first period.
- `last_failure` (`SubscriptionAutoTopUpLastFailure | null`, required) — The last top-up that failed, or null when none has failed.
- `object` (`Literal["subscription_auto_top_up"]`, required)
- `livemode` (`bool`, required)

### SubscriptionAutoTopUpLastFailure

- `reason` (`Literal["payment_declined", "no_payment_method", "quantity_below_minimum", "amount_below_minimum", "purchase_failed"]`, required)
- `at` (`str`, required)

### SubscriptionBalance

- `unlimited` (`bool`, required) — true when the plan balance is unlimited: usage never spends it and only the plan balance limit caps it.
- `remaining` (`float`, optional) — Balance available in minor units of the subscription currency. Kept for compatibility; equal to `total`. Omitted when `unlimited` is true.
- `included` (`float`, required)
- `currency` (`str`, required)
- `plan` (`float`, optional) — Plan balance left this period, in minor units. Spent first and replaced or rolled over at each reset; negative while overage is owed. Omitted when `unlimited` is true.
- `purchased` (`float`, required) — Purchased balance in minor units: top-ups and manual adjustments. Spent after the plan balance, soonest-expiring first, and kept until the subscription ends or, when the plan sets a purchaseExpiry, until each top-up's own expiry date.
- `next_expiration` (`SubscriptionBalanceNextExpiration | null`, required) — The purchased balance that expires next, in minor units, and its date. null when no purchased balance has an expiry date.
- `total` (`float`, optional) — Balance available in minor units: `plan` plus `purchased`. Omitted when `unlimited` is true.

### SubscriptionBalanceNextExpiration

- `amount` (`float`, required) — What expires on that date: purchased credits, or balance in minor units of the subscription currency.
- `expires_at` (`str`, required) — When it expires: each purchase expires its plan's purchaseExpiry after it was credited.

### SubscriptionCancellation

- `scheduled_at` (`str`, required)
- `reason` (`str | null`, required)
- `effective_at` (`str`, required)

### SubscriptionCredits

- `unlimited` (`bool`, required) — true when the plan credits are unlimited: usage never spends them and only the plan credit limit caps it.
- `remaining` (`float`, optional) — Plan credits left. Kept for compatibility; equal to `plan`. Omitted when `unlimited` is true.
- `included` (`float`, required)
- `purchased` (`float`, required) — Purchased credits: purchases and manual adjustments. Spent after plan credits, soonest-expiring first, and kept until the subscription ends or, when the plan sets a purchaseExpiry, until each purchase's own expiry date.
- `next_expiration` (`SubscriptionCreditsNextExpiration | null`, required) — The purchased credits that expire next and their date. null when no purchased credits have an expiry date.
- `plan` (`float`, optional) — Plan credits left this period. Spent first and replaced or rolled over at each reset; negative while overage is owed. Omitted when `unlimited` is true.
- `total` (`float`, optional) — Credits available: `plan` plus `purchased`. Omitted when `unlimited` is true.

### SubscriptionCreditsNextExpiration

- `amount` (`float`, required) — What expires on that date: purchased credits, or balance in minor units of the subscription currency.
- `expires_at` (`str`, required) — When it expires: each purchase expires its plan's purchaseExpiry after it was credited.

### SubscriptionCurrentPeriod

- `start` (`str`, required)
- `end` (`str`, required)
- `days_remaining` (`float`, required)

### SubscriptionFeaturesItem

Variants:

- `SubscriptionFeaturesItemVariant1`
- `SubscriptionFeaturesItemVariant2`
- `SubscriptionFeaturesItemVariant3`
- `SubscriptionFeaturesItemVariant4`

Discriminator: `type`

- `"boolean"` → `SubscriptionFeaturesItemVariant1`
- `"usage"` → `SubscriptionFeaturesItemVariant2`
- `"seats"` → `SubscriptionFeaturesItemVariant3`
- `"quota"` → `SubscriptionFeaturesItemVariant4`

### SubscriptionFeaturesItemVariant1

- `code` (`str`, required)
- `name` (`str`, required)
- `type` (`Literal["boolean"]`, required)
- `enabled` (`bool`, required)
- `base_access` (`SubscriptionFeaturesItemVariant1BaseAccess | null`, optional)

### SubscriptionFeaturesItemVariant1BaseAccess

- `enabled` (`bool`, required)

### SubscriptionFeaturesItemVariant2

- `code` (`str`, required)
- `name` (`str`, required)
- `type` (`Literal["usage"]`, required)
- `usage` (`SubscriptionFeaturesItemVariant2Usage`, optional)
- `base_access` (`SubscriptionFeaturesItemVariant2BaseAccess | null`, optional)

### SubscriptionFeaturesItemVariant2BaseAccess

- `included` (`float`, required)
- `unlimited` (`bool`, required)

### SubscriptionFeaturesItemVariant2Usage

- `current` (`float`, required)
- `included` (`float`, required)
- `overage_quantity` (`float`, required)
- `overage_unit_price` (`float`, optional)
- `unlimited` (`bool`, optional)

### SubscriptionFeaturesItemVariant3

- `code` (`str`, required)
- `name` (`str`, required)
- `type` (`Literal["seats"]`, required)
- `usage` (`SubscriptionFeaturesItemVariant3Usage`, required)
- `base_access` (`SubscriptionFeaturesItemVariant3BaseAccess | null`, optional)

### SubscriptionFeaturesItemVariant3BaseAccess

- `included` (`float`, required)
- `unlimited` (`bool`, required)

### SubscriptionFeaturesItemVariant3Usage

- `current` (`float`, required)
- `included` (`float`, required)
- `overage_quantity` (`float`, required)
- `overage_unit_price` (`float`, optional)
- `unlimited` (`bool`, optional)

### SubscriptionFeaturesItemVariant4

- `code` (`str`, required)
- `name` (`str`, required)
- `type` (`Literal["quota"]`, required)
- `usage` (`SubscriptionFeaturesItemVariant4Usage`, optional)
- `base_access` (`SubscriptionFeaturesItemVariant4BaseAccess | null`, optional)

### SubscriptionFeaturesItemVariant4BaseAccess

- `included` (`float`, required)
- `unlimited` (`bool`, required)

### SubscriptionFeaturesItemVariant4Usage

- `current` (`float`, required)
- `included` (`float`, required)
- `overage_quantity` (`float`, required)
- `overage_unit_price` (`float`, optional)
- `unlimited` (`bool`, optional)

### SubscriptionOfferApplication

- `id` (`str`, required)
- `name` (`str`, required)
- `applies_to` (`SubscriptionOfferApplicationAppliesTo`, required)
- `offer_id` (`str | null`, required)
- `source` (`Literal["direct", "introductory", "promo_code", "card_promotion", "custom"]`, required)
- `status` (`Literal["quoted", "applied", "failed", "expired"]`, required)
- `currency` (`str | null`, required)
- `subtotal` (`int | null`, required)
- `discount_amount` (`int | null`, required)
- `total` (`int | null`, required)
- `phases` (`list[SubscriptionOfferApplicationPhase]`, required)
- `quoted_at` (`str`, required)
- `expires_at` (`str | null`, required)
- `applied_at` (`str | null`, required)

### SubscriptionOfferApplicationAppliesTo

Variants:

- `SubscriptionOfferApplicationAppliesToVariant1`
- `SubscriptionOfferApplicationAppliesToVariant2`
- `SubscriptionOfferApplicationAppliesToVariant3`

Discriminator: `type`

- `"plan_price"` → `SubscriptionOfferApplicationAppliesToVariant1`
- `"addon"` → `SubscriptionOfferApplicationAppliesToVariant2`
- `"credit_pack"` → `SubscriptionOfferApplicationAppliesToVariant3`

### SubscriptionOfferApplicationAppliesToVariant1

- `type` (`Literal["plan_price"]`, required)
- `id` (`str`, required)

### SubscriptionOfferApplicationAppliesToVariant2

- `type` (`Literal["addon"]`, required)
- `id` (`str`, required)

### SubscriptionOfferApplicationAppliesToVariant3

- `type` (`Literal["credit_pack"]`, required)
- `id` (`str`, required)

### SubscriptionOfferApplicationPhase

Variants:

- `SubscriptionOfferApplicationPhaseVariant1`
- `SubscriptionOfferApplicationPhaseVariant2`
- `SubscriptionOfferApplicationPhaseVariant3`
- `SubscriptionOfferApplicationPhaseVariant4`

Discriminator: `type`

- `"free_trial"` → `SubscriptionOfferApplicationPhaseVariant1`
- `"percentage"` → `SubscriptionOfferApplicationPhaseVariant2`
- `"amount_off"` → `SubscriptionOfferApplicationPhaseVariant3`
- `"fixed_price"` → `SubscriptionOfferApplicationPhaseVariant4`

### SubscriptionOfferApplicationPhaseVariant1

- `type` (`Literal["free_trial"]`, required)
- `duration_days` (`int`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)

### SubscriptionOfferApplicationPhaseVariant2

- `type` (`Literal["percentage"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `percentage` (`int`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)

### SubscriptionOfferApplicationPhaseVariant3

- `type` (`Literal["amount_off"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `amount` (`int`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)

### SubscriptionOfferApplicationPhaseVariant4

- `type` (`Literal["fixed_price"]`, required)
- `duration_cycles` (`int | null`, required)
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, required)
- `price` (`int`, required)
- `starts_at` (`str | null`, required)
- `ends_at` (`str | null`, required)

### SubscriptionPause

Variants:

- `SubscriptionPauseVariant1`
- `SubscriptionPauseVariant2`

Discriminator: `status`

- `"scheduled"` → `SubscriptionPauseVariant1`
- `"active"` → `SubscriptionPauseVariant2`

### SubscriptionPauseVariant1

- `status` (`Literal["scheduled"]`, required)
- `mode` (`Literal["period_end"]`, required)
- `requested_at` (`str`, required)
- `effective_at` (`str`, required)
- `resume_at` (`str | null`, required)

### SubscriptionPauseVariant2

- `status` (`Literal["active"]`, required)
- `mode` (`Literal["immediate", "period_end"]`, required)
- `requested_at` (`str`, required)
- `effective_at` (`str`, required)
- `resume_at` (`str | null`, required)

### SubscriptionPlan

- `id` (`str`, required)
- `name` (`str`, required)
- `base_price` (`float`, required)

### SubscriptionPlanGrant

- `id` (`str`, required) — The active Plan Grant ID.
- `plan` (`SubscriptionPlanGrantPlan`, required) — The higher plan whose access is temporarily applied.
- `expires_at` (`str | null`, required) — When the temporary access ends, or null when it lasts until revoked.

### SubscriptionPlanGrantPlan

- `id` (`str`, required)
- `name` (`str`, required)

### SubscriptionPlanVersion

- `id` (`str`, required) — Public plan version ID.
- `label` (`str`, required) — Main versions are 1, 2, 3; an experiment's versions carry its own code, like price-test 2.

### SubscriptionResume

- `subscription_id` (`str`, required)
- `invoice_id` (`str | null`, required)
- `status` (`Literal["processing", "succeeded"]`, required)
- `object` (`Literal["subscription_resume"]`, required)
- `livemode` (`bool`, required)

### SubscriptionScheduledPlanChange

- `change_type` (`Literal["plan_downgrade", "interval_change"]`, required) — plan_downgrade for a change to another plan that waits for the renewal, whatever the order of the plans; interval_change for a change of billing interval.
- `new_plan_id` (`str | null`, required)
- `new_plan_name` (`str | null`, required)
- `new_billing_interval` (`str | null`, required)
- `scheduled_for` (`str`, required)

### SubscriptionScheduledVersionChange

- `plan_version_id` (`str`, required)
- `label` (`str`, required)
- `effective_at` (`str`, required)
- `currency` (`str`, required) — The currency the subscription pays from the move on: its own, or usd when the move charges it in USD.

### SubscriptionsListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[SubscriptionSummary]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### SubscriptionSummary

- `id` (`str`, required)
- `customer_id` (`str`, required)
- `plan` (`SubscriptionSummaryPlan`, required)
- `name` (`str`, required)
- `description` (`str | null`, required)
- `status` (`SubscriptionStatus`, required)
- `billing_interval` (`BillingInterval | null`, required)
- `trial_ends_at` (`str | null`, required)
- `current_period` (`SubscriptionSummaryCurrentPeriod | null`, required)
- `cancellation` (`SubscriptionSummaryCancellation | null`, required)
- `cancel_at_period_end` (`bool`, required)
- `scheduled_plan_change` (`SubscriptionSummaryScheduledPlanChange | null`, required)
- `start_date` (`str`, required)
- `end_date` (`str | null`, required)
- `billing_day_of_month` (`int | null`, required)
- `next_billing_date` (`str | null`, required)
- `checkout_url` (`str | null`, required)
- `has_payment_method` (`bool`, required) — Whether Commet can charge this subscription on its own at its next charge (the trial end or the renewal). A trial that started without a payment method reports false until the customer adds one for this subscription; a payment method saved for another subscription does not count. A subscription on a free plan reports false.
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `plan_version` (`SubscriptionSummaryPlanVersion | null`, required) — The plan version whose terms the subscription has now. It keeps paying and receiving everything from this version until it is moved.
- `offer_applications` (`list[SubscriptionOfferApplication]`, required)
- `pause` (`SubscriptionSummaryPause | null`, required)
- `price_id` (`str | null`, required)
- `object` (`Literal["subscription"]`, required)
- `livemode` (`bool`, required)

### SubscriptionSummaryCancellation

- `scheduled_at` (`str`, required)
- `reason` (`str | null`, required)
- `effective_at` (`str`, required)

### SubscriptionSummaryCurrentPeriod

- `start` (`str`, required)
- `end` (`str`, required)
- `days_remaining` (`float`, required)

### SubscriptionSummaryPause

Variants:

- `SubscriptionSummaryPauseVariant1`
- `SubscriptionSummaryPauseVariant2`

Discriminator: `status`

- `"scheduled"` → `SubscriptionSummaryPauseVariant1`
- `"active"` → `SubscriptionSummaryPauseVariant2`

### SubscriptionSummaryPauseVariant1

- `status` (`Literal["scheduled"]`, required)
- `mode` (`Literal["period_end"]`, required)
- `requested_at` (`str`, required)
- `effective_at` (`str`, required)
- `resume_at` (`str | null`, required)

### SubscriptionSummaryPauseVariant2

- `status` (`Literal["active"]`, required)
- `mode` (`Literal["immediate", "period_end"]`, required)
- `requested_at` (`str`, required)
- `effective_at` (`str`, required)
- `resume_at` (`str | null`, required)

### SubscriptionSummaryPlan

- `id` (`str`, required)
- `name` (`str`, required)

### SubscriptionSummaryPlanVersion

- `id` (`str`, required) — Public plan version ID.
- `label` (`str`, required) — Main versions are 1, 2, 3; an experiment's versions carry its own code, like price-test 2.

### SubscriptionSummaryScheduledPlanChange

- `change_type` (`Literal["plan_downgrade", "interval_change"]`, required) — plan_downgrade for a change to another plan that waits for the renewal, whatever the order of the plans; interval_change for a change of billing interval.
- `new_plan_id` (`str | null`, required)
- `new_plan_name` (`str | null`, required)
- `new_billing_interval` (`str | null`, required)
- `scheduled_for` (`str`, required)

### TestClock

- `simulated_time` (`str | null`, required)
- `is_active` (`bool`, required)
- `now` (`str`, required)
- `latest_run` (`TestClockLatestRun | null`, required)
- `object` (`Literal["test_clock"]`, required)
- `livemode` (`bool`, required)

### TestClockLatestRun

- `id` (`str`, required)
- `status` (`Literal["pending", "running", "completed", "failed"]`, required)
- `started_at_time` (`str`, required)
- `target_time` (`str`, required)
- `estimated_deadline_count` (`int`, required)
- `completed_deadline_count` (`int`, required)
- `failed_deadline_count` (`int`, required)
- `error` (`str | null`, required)
- `items` (`list[TestClockLatestRunItemsItem]`, required)

### TestClockLatestRunItemsItem

- `kind` (`Literal["billing_cycle", "dunning_retry"]`, required)
- `status` (`Literal["pending", "processing", "completed", "failed"]`, required)
- `due_at` (`str`, required)
- `subscription_id` (`str`, required)
- `customer_name` (`str | null`, required)
- `invoice_number` (`str | null`, required)
- `invoice_id` (`str | null`, required)
- `outcome` (`str | null`, required)
- `detail` (`str | null`, required)
- `error` (`str | null`, required)

### TestClockRun

- `id` (`str`, required)
- `status` (`Literal["pending", "running", "completed", "failed"]`, required)
- `started_at_time` (`str`, required)
- `target_time` (`str`, required)
- `estimated_deadline_count` (`int`, required)
- `completed_deadline_count` (`int`, required)
- `failed_deadline_count` (`int`, required)
- `error` (`str | null`, required)
- `items` (`list[TestClockRunItemsItem]`, required)
- `object` (`Literal["test_clock_run"]`, required)
- `livemode` (`bool`, required)

### TestClockRunItemsItem

- `kind` (`Literal["billing_cycle", "dunning_retry"]`, required)
- `status` (`Literal["pending", "processing", "completed", "failed"]`, required)
- `due_at` (`str`, required)
- `subscription_id` (`str`, required)
- `customer_name` (`str | null`, required)
- `invoice_number` (`str | null`, required)
- `invoice_id` (`str | null`, required)
- `outcome` (`str | null`, required)
- `detail` (`str | null`, required)
- `error` (`str | null`, required)

### TrackUsageParamsPropertiesItem

- `property` (`str`, required)
- `value` (`str`, required)

### Transaction

- `payment_context` (`TransactionPaymentContext | null`, required) — Charge context captured for new payments. Null for historical payments with no captured context.
- `id` (`str`, required)
- `invoice_id` (`str | null`, required)
- `gross_amount` (`int | null`, required) — Gross amount in USD cents. Null when the provider has not reported an honest USD figure; see presentmentAmount.
- `subtotal` (`int | null`, required) — Subtotal in USD cents (gross minus tax). Null when grossAmount is null.
- `tax_amount` (`int | null`, required)
- `presentment_amount` (`int | null`, required) — Amount in the charge currency's smallest unit, as presented to the customer. Set for non-USD charges; null when the charge was made in USD.
- `amount_refunded` (`int`, required) — Cumulative confirmed refunds in the payment currency’s smallest unit.
- `currency` (`str`, required)
- `provider` (`PaymentProvider`, required) — The payment provider the charge was routed to: stripe, commet, or dlocal.
- `payment_method` (`PaymentMethod | null`, required) — The method used for this charge: card, apple_pay, google_pay, link, smartpix, oxxo, mercado_pago or nequi. Null when unknown.
- `sub_payment_method` (`SubPaymentMethod | null`, required) — The source of funds for this charge, when reported by the provider. Null when unavailable or unknown.
- `status` (`TransactionStatus`, required)
- `customer_email` (`str | null`, required)
- `customer_name` (`str | null`, required)
- `paid_at` (`str | null`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `available_at` (`str | null`, required)
- `object` (`Literal["transaction"]`, required)
- `livemode` (`bool`, required)

### TransactionListItem

- `payment_context` (`TransactionListItemPaymentContext | null`, required) — Charge context captured for new payments. Null for historical payments with no captured context.
- `id` (`str`, required)
- `invoice_id` (`str | null`, required)
- `gross_amount` (`int | null`, required) — Gross amount in USD cents. Null when the provider has not reported an honest USD figure; see presentmentAmount.
- `subtotal` (`int | null`, required) — Subtotal in USD cents (gross minus tax). Null when grossAmount is null.
- `tax_amount` (`int | null`, required)
- `presentment_amount` (`int | null`, required) — Amount in the charge currency's smallest unit, as presented to the customer. Set for non-USD charges; null when the charge was made in USD.
- `amount_refunded` (`int`, required) — Cumulative confirmed refunds in the payment currency’s smallest unit.
- `currency` (`str`, required)
- `provider` (`PaymentProvider`, required) — The payment provider the charge was routed to: stripe, commet, or dlocal.
- `payment_method` (`PaymentMethod | null`, required) — The method used for this charge: card, apple_pay, google_pay, link, smartpix, oxxo, mercado_pago or nequi. Null when unknown.
- `sub_payment_method` (`SubPaymentMethod | null`, required) — The source of funds for this charge, when reported by the provider. Null when unavailable or unknown.
- `status` (`TransactionStatus`, required)
- `customer_email` (`str | null`, required)
- `customer_name` (`str | null`, required)
- `paid_at` (`str | null`, required)
- `created_at` (`str`, required)
- `updated_at` (`str`, required)
- `object` (`Literal["transaction"]`, required)
- `livemode` (`bool`, required)

### TransactionListItemPaymentContext

- `reason` (`Literal["first_subscription_payment", "trial_conversion", "recurring_billing", "plan_change", "reactivation", "subscription_resume", "one_time_payment", "overage", "adjustment", "addon_activation", "prepayment"]`, required) — The original reason for the charge. Recovery never replaces this reason.
- `payment_link_id` (`str | null`, required) — The public payment link ID, independently of the reason, or null when no payment link originated the charge.
- `recovery` (`TransactionListItemPaymentContextRecovery | null`, required)

### TransactionListItemPaymentContextRecovery

Variants:

- `TransactionListItemPaymentContextRecoveryVariant1`
- `TransactionListItemPaymentContextRecoveryVariant2`

Discriminator: `type`

- `"payment_recovery"` → `TransactionListItemPaymentContextRecoveryVariant1`
- `"dunning_retry"` → `TransactionListItemPaymentContextRecoveryVariant2`

### TransactionListItemPaymentContextRecoveryVariant1

- `type` (`Literal["payment_recovery"]`, required)

### TransactionListItemPaymentContextRecoveryVariant2

- `type` (`Literal["dunning_retry"]`, required)
- `attempt` (`int`, required) — Current retry, starting at 1. The original decline is not a retry.
- `max_attempts` (`int`, required) — Total retries applicable to this charge's dunning schedule.

### TransactionPaymentContext

- `reason` (`Literal["first_subscription_payment", "trial_conversion", "recurring_billing", "plan_change", "reactivation", "subscription_resume", "one_time_payment", "overage", "adjustment", "addon_activation", "prepayment"]`, required) — The original reason for the charge. Recovery never replaces this reason.
- `payment_link_id` (`str | null`, required) — The public payment link ID, independently of the reason, or null when no payment link originated the charge.
- `recovery` (`TransactionPaymentContextRecovery | null`, required)

### TransactionPaymentContextRecovery

Variants:

- `TransactionPaymentContextRecoveryVariant1`
- `TransactionPaymentContextRecoveryVariant2`

Discriminator: `type`

- `"payment_recovery"` → `TransactionPaymentContextRecoveryVariant1`
- `"dunning_retry"` → `TransactionPaymentContextRecoveryVariant2`

### TransactionPaymentContextRecoveryVariant1

- `type` (`Literal["payment_recovery"]`, required)

### TransactionPaymentContextRecoveryVariant2

- `type` (`Literal["dunning_retry"]`, required)
- `attempt` (`int`, required) — Current retry, starting at 1. The original decline is not a retry.
- `max_attempts` (`int`, required) — Total retries applicable to this charge's dunning schedule.

### TransactionRetry

- `original_transaction_id` (`str`, required)
- `invoice_id` (`str`, required)
- `status` (`Literal["processing", "succeeded"]`, required)
- `object` (`Literal["transaction_retry"]`, required)
- `livemode` (`bool`, required)

### TransactionsListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[TransactionListItem]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### UpdateCustomerParamsAddress

- `line1` (`str`, required)
- `line2` (`str`, optional)
- `city` (`str`, required)
- `state` (`str`, optional)
- `postal_code` (`str`, required)
- `country` (`str`, required)
- `region` (`str`, optional)

### UpdateOfferParamsPhasesItem

- `type` (`Literal["percentage", "amount_off", "fixed_price"]`, required)
- `duration_cycles` (`int | null`, required) — Cycles the phase lasts. `null` for a phase that never ends, which must be the last phase.
- `duration_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"] | null`, optional) — Unit the phase duration is counted in. Only a fixed-price phase may set it, because its amount is declared rather than derived from the plan. Defaults to the plan's own billing interval.
- `percentage` (`int`, optional) — Discount in basis points. 5000 means 50%. Required when `type` is `percentage`. Ignored when `type` is `amount_off` or `fixed_price`.
- `amounts` (`list[UpdateOfferParamsPhasesItemAmountsItem]`, optional) — Each currency at most once, including a USD value. Each amount off is greater than 0. Required when `type` is `amount_off`. Ignored when `type` is `percentage` or `fixed_price`.
- `prices` (`list[UpdateOfferParamsPhasesItemPricesItem]`, optional) — Each currency at most once, including a USD value. Each price meets its currency's minimum charge, unless every price is 0 (a gifted phase). Required when `type` is `fixed_price`. Ignored when `type` is `percentage` or `amount_off`.

### UpdateOfferParamsPhasesItemAmountsItem

- `currency` (`str`, required) — One of usd, ars, brl, clp, cop, pen, uyu, pyg, bob, mxn, cad, eur, gbp, jpy, cny, krw, hkd, sgd, twd, inr, thb, in any case.
- `amount` (`int`, required) — Amount in the currency's minor unit (for example, cents for USD).

### UpdateOfferParamsPhasesItemPricesItem

- `currency` (`str`, required) — One of usd, ars, brl, clp, cop, pen, uyu, pyg, bob, mxn, cad, eur, gbp, jpy, cny, krw, hkd, sgd, twd, inr, thb, in any case.
- `amount` (`int`, required) — Amount in the currency's minor unit (for example, cents for USD).

### UpdatePlanDraftParamsCountriesItem

- `country` (`str`, required) — ISO country code.
- `currency` (`str`, required) — The currency the country pays in, USD included.
- `exchange_rate` (`float | null`, optional) — Local units per USD for prices that follow the USD base. USD defaults to 1.
- `prices` (`list[UpdatePlanDraftParamsCountriesItemPricesItem]`, required)
- `top_up_minimum` (`int | null`, optional) — Smallest balance top-up in this country, in the currency's minor unit. Null follows the USD minimum at the exchange rate; left out keeps it.
- `max_plan_balance` (`int | null`, optional) — Most unused plan balance that rolls over in this country. Null follows the USD cap at the exchange rate; left out keeps it.
- `plan_balance_limit` (`int | null`, optional) — Most plan balance spent per limit interval in this country. Null follows the USD limit at the exchange rate; left out keeps it.
- `addon_prices` (`list[UpdatePlanDraftParamsCountriesItemAddonPricesItem]`, optional) — What the country pays for each add-on the draft sells. Left out keeps the country's add-on prices; sent, it replaces them, and add-ons not listed follow the USD price.
- `credit_pack_prices` (`list[UpdatePlanDraftParamsCountriesItemCreditPackPricesItem]`, optional) — Deprecated: credit packs no longer exist. Only an empty list is accepted; a pack price is rejected as an unknown credit pack.

### UpdatePlanDraftParamsCountriesItemAddonPricesItem

- `addon_id` (`str`, required)
- `price` (`int`, optional) — The add-on's price set by hand, in the currency's minor unit. Required unless `followBase` is sent. Ignored when `followBase` is true and `price` is invalid.
- `follow_base` (`Literal[True]`, optional) — Follow the add-on's USD price at the exchange rate. Required unless `price` is sent. Ignored when `price` is sent, unless it is true and `price` is invalid.

### UpdatePlanDraftParamsCountriesItemCreditPackPricesItem

- `credit_pack_id` (`str`, required)
- `price` (`int`, optional) — Required unless `followBase` is sent. Ignored when `followBase` is true and `price` is invalid.
- `follow_base` (`Literal[True]`, optional) — Required unless `price` is sent. Ignored when `price` is sent, unless it is true and `price` is invalid.

### UpdatePlanDraftParamsCountriesItemPricesItem

- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"]`, required)
- `price` (`int`, optional) — The price set by hand, in the currency's minor unit. Required unless `followBase` is sent. Ignored when `followBase` is true and `price` or `includedBalance` is invalid.
- `included_balance` (`int`, optional) — The balance included each period in this country, in the currency's minor unit. Required when the plan's price includes a balance. Ignored when `followBase` is true and `price` or `includedBalance` is invalid. Ignored unless `price` is sent.
- `follow_base` (`Literal[True]`, optional) — Follow the USD base at the exchange rate. Required unless `price` is sent. Ignored when `price` is sent, unless it is true and `price` or `includedBalance` is invalid.

### UpdatePlanDraftParamsPricesItem

- `billing_interval` (`Literal["weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"]`, required)
- `price` (`int`, required) — USD price in cents.
- `included_credits` (`int | null`, optional)
- `included_balance` (`int | null`, optional)
- `trial_days` (`int | null`, optional) — Days of trial on this price. Null removes the trial.
- `trial_requires_payment_method` (`bool`, optional)
- `is_default` (`bool`, optional) — Show this interval first at checkout and in pricing tables.

### UpdatePlanDraftParamsRules

- `free_included_credits` (`int | null`, optional) — Credits a free plan includes each month.
- `free_included_balance` (`int | null`, optional) — Balance a free plan includes each month, in cents.
- `unused_plan_credits` (`Literal["expire", "roll_over"]`, optional)
- `max_plan_credits` (`int | null`, optional)
- `unlimited_plan_credits` (`bool`, optional) — Credits plans only. true makes the plan credits unlimited: usage never spends them, only planCreditLimit caps it, and every price and the free plan include 0 credits.
- `plan_credit_limit` (`int | null`, optional)
- `plan_credit_limit_interval` (`Literal["day", "week"] | null`, optional)
- `unused_plan_balance` (`Literal["expire", "roll_over"]`, optional)
- `max_plan_balance` (`int | null`, optional)
- `unlimited_plan_balance` (`bool`, optional) — Balance plans only. true makes the plan balance unlimited: usage never spends it, only planBalanceLimit caps it, and every price, country and the free plan include no balance.
- `plan_balance_limit` (`int | null`, optional)
- `plan_balance_limit_interval` (`Literal["day", "week"] | null`, optional)
- `block_on_exhaustion` (`bool`, optional)
- `purchases_enabled` (`bool`, optional)
- `purchase_expiry` (`UpdatePlanDraftParamsRulesPurchaseExpiry | null`, optional) — Credits and balance plans. How long after each purchase, top-up or positive manual adjustment the purchased credits or loaded balance expire; null makes them never expire. Subscribers keep their version's term until moved, and existing purchases keep their dates.
- `credit_purchase_unit_price` (`int | null`, optional)
- `credit_purchase_minimum` (`int | null`, optional)
- `top_up_minimum` (`int | null`, optional)
- `credit_purchase_tiers` (`list[UpdatePlanDraftParamsRulesCreditPurchaseTiersItem]`, optional) — Credits plans only. Volume prices for buying credits: a purchase that reaches fromQuantity pays its unitPrice on every credit. Below the first tier, and for overage, the price per credit applies. Each tier starts above creditPurchaseMinimum and the tier before it, and fromQuantity × unitPrice reaches the minimum charge. Sent, it replaces the tiers; [] removes them. Turning purchasesEnabled off removes them.
- `top_up_tiers` (`list[UpdatePlanDraftParamsRulesTopUpTiersItem]`, optional) — Balance plans only. Volume prices for balance top-ups: a top-up that reaches fromAmount is charged its amount × unitPrice, and the balance still receives the whole amount. Below the first tier a top-up charges what it adds. Each tier starts above topUpMinimum and the tier before it, and a currency the plan sells needs its exchange rate. Sent, it replaces the tiers; [] removes them. Turning purchasesEnabled off removes them.

### UpdatePlanDraftParamsRulesCreditPurchaseTiersItem

- `from_quantity` (`int`, required) — Credits a purchase reaches to pay this price.
- `unit_price` (`int`, required) — Price per credit in rate scale (10000 = $1.00), lower than creditPurchaseUnitPrice and than the tier before it.

### UpdatePlanDraftParamsRulesPurchaseExpiry

- `count` (`int`, required) — How many intervals after each purchase it expires, from 1 to 120 months.
- `interval` (`Literal["month"]`, required) — The interval: `month`. A purchase made on a day the expiry month does not have expires on that month's last day.

### UpdatePlanDraftParamsRulesTopUpTiersItem

- `from_amount` (`int`, required) — Balance a top-up reaches to pay this price, in USD cents. Other currencies convert it at the plan's exchange rate, like topUpMinimum.
- `unit_price` (`int`, required) — What each 1.00 of balance costs, in rate scale (9000 charges 0.90), lower than the tier before it.

### UpdatePlanFeatureParamsOverage

- `enabled` (`bool`, optional)
- `unit_price` (`int`, optional)

### UpdatePlanParamsPlanBalanceLimit

- `amount` (`int`, required) — The most plan balance a subscription spends in one window, in USD cents. Other currencies convert it with the plan's exchange rate unless the dashboard sets a custom amount for that currency.
- `interval` (`Literal["day", "week"]`, required) — The window length: `day` is 24 hours and `week` is 7 days, starting at the time of day of the subscription's billing anchor.

### UpdatePlanParamsPlanCreditLimit

- `credits` (`int`, required) — The most plan credits a subscription spends in one window.
- `interval` (`Literal["day", "week"]`, required) — The window length: `day` is 24 hours and `week` is 7 days, starting at the time of day of the subscription's billing anchor.

### UpdatePlanParamsPurchaseExpiry

- `count` (`int`, required) — How many intervals after each purchase it expires, from 1 to 120 months.
- `interval` (`Literal["month"]`, required) — The interval: `month`. A purchase made on a day the expiry month does not have expires on that month's last day.

### UpdatePlanParamsUnusedPlanBalance

- `type` (`Literal["expire", "roll_over"]`, required) — `expire`: each reset replaces unused plan balance with the price's included balance. `roll_over`: unused plan balance rolls over: each reset adds the price's included balance to it.
- `max_plan_balance` (`int | null`, optional) — The most plan balance a subscription holds after a reset, in USD cents, including the balance that reset grants; balance above it expires. At least the included balance of every price. Other currencies convert it with the plan's exchange rate unless the dashboard sets a custom amount for that currency. null means no limit other than the largest storable amount, 2,147,483,647 cents. Required when `type` is `roll_over`. Ignored when `type` is `expire`.

### UpdatePlanParamsUnusedPlanCredits

- `type` (`Literal["expire", "roll_over"]`, required) — `expire`: each reset replaces unused plan credits with the price's included credits. `roll_over`: unused plan credits roll over: each reset adds the price's included credits to them.
- `max_plan_credits` (`int | null`, optional) — The most plan credits a subscription holds after a reset, including the credits that reset grants; credits above it expire. At least the included credits of every price. null means no limit other than the largest storable balance, 2,147,483,647 plan credits. Required when `type` is `roll_over`. Ignored when `type` is `expire`.

### UpdatePlanPriceParamsMarketPricesItem

- `market_group_id` (`str`, required)
- `currency` (`Literal["usd", "ars", "brl", "clp", "cop", "pen", "uyu", "pyg", "bob", "mxn", "cad", "eur", "gbp", "jpy", "cny", "krw", "hkd", "sgd", "twd", "inr", "thb"]`, required)
- `price` (`int`, required)

### UpsertRegionalPricesParamsOverridesItem

- `currency` (`str`, required)
- `price` (`int`, required)
- `included_balance` (`int`, optional) — The balance included each period in this currency, in the currency's minor unit. Required when the plan's price includes a balance.

### UsageAdjustment

- `id` (`str`, required)
- `value` (`int`, required)
- `previous_value` (`int`, required)
- `adjustment` (`int`, required)
- `customer_id` (`str`, required)
- `reason` (`str | null`, required)
- `ts` (`str`, required)
- `created_at` (`str`, required)
- `feature_code` (`str`, required)
- `object` (`Literal["usage_adjustment"]`, required)
- `livemode` (`bool`, required)

### UsageCheck

Variants:

- `UsageCheckVariant1`
- `UsageCheckVariant2`
- `UsageCheckVariant3`

Discriminator: `consumption_model`

- `"metered"` → `UsageCheckVariant1`
- `"credits"` → `UsageCheckVariant2`
- `"balance"` → `UsageCheckVariant3`

### UsageCheckFallback

What the SDK returns in place of UsageCheck when Commet does not answer: a 5xx, a timeout or a network error after the SDK's retries. Access is granted so an outage never blocks your product.

- `allowed` (`Literal[True]`, required) — Always true: the SDK grants access while Commet does not answer.
- `fallback` (`Literal[True]`, required) — Always true: the SDK built this answer because Commet did not answer.
- `feature_code` (`str`, required) — The featureCode the call sent.
- `quantity` (`int`, required) — The quantity the call sent, or 1 when it sent none.

### UsageCheckVariant1

- `allowed` (`bool`, required)
- `subscription_status` (`str`, required)
- `feature_code` (`str`, required)
- `quantity` (`int`, required)
- `reason` (`str`, optional)
- `message` (`str`, optional)
- `consumption_model` (`Literal["metered"]`, required)
- `current` (`float`, required)
- `remaining` (`float | null`, required) — null when unlimited is true.
- `unlimited` (`bool`, required)
- `included` (`float`, required)
- `overage_enabled` (`bool`, required)
- `overage_unit_price` (`float | null`, required)
- `object` (`Literal["usage_check"]`, required)
- `livemode` (`bool`, required)

### UsageCheckVariant2

- `allowed` (`bool`, required)
- `subscription_status` (`str`, required)
- `feature_code` (`str`, required)
- `quantity` (`int`, required)
- `reason` (`str`, optional)
- `message` (`str`, optional)
- `consumption_model` (`Literal["credits"]`, required)
- `credits_per_unit` (`int`, required)
- `estimated_credits` (`int`, required)
- `unlimited` (`bool`, required) — true when the plan credits are unlimited: usage never spends them and only planCreditLimit caps it.
- `plan_credits` (`int`, optional) — Plan credits left. Omitted when unlimited is true.
- `purchased_credits` (`int`, required)
- `total_credits` (`int`, optional) — planCredits plus purchasedCredits. Omitted when unlimited is true.
- `plan_credit_limit` (`UsageCheckVariant2PlanCreditLimit | null`, required)
- `block_on_exhaustion` (`bool`, required) — Whether usage stops when plan and purchased credits run out. False only when the plan allows overage, which is billed at its price per credit; trials and free plans always stop.
- `object` (`Literal["usage_check"]`, required)
- `livemode` (`bool`, required)

### UsageCheckVariant2PlanCreditLimit

- `credits` (`int`, required) — The most plan credits the subscription spends per window.
- `interval` (`Literal["day", "week"]`, required) — The window length: 24 hours for `day`, 7 days for `week`.
- `spent` (`int`, required) — Plan credits spent in the current window.
- `remaining` (`int`, required) — Plan credits the subscription can still spend in the current window. Purchased credits are not limited.
- `resets_at` (`str`, required) — When the next window starts and spending resets.

### UsageCheckVariant3

- `allowed` (`bool`, required)
- `subscription_status` (`str`, required)
- `feature_code` (`str`, required)
- `quantity` (`int`, required)
- `reason` (`str`, optional)
- `message` (`str`, optional)
- `consumption_model` (`Literal["balance"]`, required)
- `unit_price` (`float`, required)
- `estimated_amount` (`float`, required)
- `unlimited` (`bool`, required) — true when the plan balance is unlimited: usage never spends it and only planBalanceLimit caps it.
- `current_balance` (`float`, optional) — The available balance, plan plus purchased, in rate scale (10000 = 1.00 of the subscription currency). Equal to totalBalance. Omitted when unlimited is true.
- `plan_balance` (`float`, optional) — The plan part of the balance in rate scale. Consumed first, replaced or rolled over at each reset, and negative while overage is owed. Omitted when unlimited is true.
- `purchased_balance` (`float`, required) — The purchased part of the balance in rate scale: top-ups and adjustments. Consumed after the plan part and kept until the subscription ends.
- `total_balance` (`float`, optional) — planBalance plus purchasedBalance, in rate scale. Omitted when unlimited is true.
- `plan_balance_limit` (`UsageCheckVariant3PlanBalanceLimit | null`, required)
- `block_on_exhaustion` (`bool`, required)
- `currency` (`str`, required)
- `object` (`Literal["usage_check"]`, required)
- `livemode` (`bool`, required)

### UsageCheckVariant3PlanBalanceLimit

- `amount` (`int`, required) — The most plan balance the subscription spends per window, in rate scale (10000 = 1.00 of the subscription currency).
- `interval` (`Literal["day", "week"]`, required) — The window length: 24 hours for `day`, 7 days for `week`.
- `spent` (`int`, required) — Plan balance spent in the current window, in rate scale.
- `remaining` (`int`, required) — Plan balance the subscription can still spend in the current window, in rate scale. Purchased balance is not limited.
- `resets_at` (`str`, required) — When the next window starts and spending resets.

### UsageEvent

- `id` (`str`, required)
- `feature_code` (`str`, required)
- `value` (`float`, required)
- `customer_id` (`str`, required)
- `event_id` (`str | null`, required)
- `ts` (`str`, required)
- `created_at` (`str`, required)
- `properties` (`list[UsageEventPropertiesItem]`, required)
- `consumption` (`UsageEventConsumption`, optional)
- `object` (`Literal["usage_event"]`, required)
- `livemode` (`bool`, required)

### UsageEventConsumption

- `model` (`Literal["credits", "balance"]`, required)
- `deducted` (`float`, required)
- `unlimited` (`bool`, required) — true when the plan credits or plan balance are unlimited: usage never spends them and only the plan limit caps it.
- `remaining` (`float`, optional) — Plan plus purchased amount left after this event. Omitted when unlimited is true.
- `blocked` (`bool`, required)
- `plan_credit_limit` (`UsageEventConsumptionPlanCreditLimit | null`, optional) — Credits consumption only, omitted for balance. The plan credit limit after this event; null when the plan has no limit.
- `plan_balance_limit` (`UsageEventConsumptionPlanBalanceLimit | null`, optional) — Balance consumption on a plan with a plan balance limit: the limit after this event. Omitted for credits and for plans without a limit.

### UsageEventConsumptionPlanBalanceLimit

- `amount` (`int`, required) — The most plan balance the subscription spends per window, in rate scale (10000 = 1.00 of the subscription currency).
- `interval` (`Literal["day", "week"]`, required) — The window length: 24 hours for `day`, 7 days for `week`.
- `spent` (`int`, required) — Plan balance spent in the current window, in rate scale.
- `remaining` (`int`, required) — Plan balance the subscription can still spend in the current window, in rate scale. Purchased balance is not limited.
- `resets_at` (`str`, required) — When the next window starts and spending resets.

### UsageEventConsumptionPlanCreditLimit

- `credits` (`int`, required) — The most plan credits the subscription spends per window.
- `interval` (`Literal["day", "week"]`, required) — The window length: 24 hours for `day`, 7 days for `week`.
- `spent` (`int`, required) — Plan credits spent in the current window.
- `remaining` (`int`, required) — Plan credits the subscription can still spend in the current window. Purchased credits are not limited.
- `resets_at` (`str`, required) — When the next window starts and spending resets.

### UsageEventPropertiesItem

- `property` (`str`, required)
- `value` (`str`, required)

### UsageQuota

- `feature_code` (`str`, required)
- `current` (`float`, required)
- `included` (`float`, required)
- `remaining` (`float | null`, required)
- `billed_quantity` (`float`, required)
- `unlimited` (`bool`, required)
- `overage_enabled` (`bool`, required)
- `as_of` (`str | null`, required)
- `object` (`Literal["usage_quota"]`, required)
- `livemode` (`bool`, required)

### UsageQuotaEvent

- `id` (`str`, required)
- `customer_id` (`str`, required)
- `feature_code` (`str`, required)
- `previous_balance` (`int`, required)
- `new_balance` (`int`, required)
- `ts` (`str`, required)
- `created_at` (`str`, required)
- `object` (`Literal["usage_quota_event"]`, required)
- `livemode` (`bool`, required)

### Webhook

- `id` (`str`, required)
- `url` (`str`, required)
- `events` (`list[str]`, required)
- `description` (`str | null`, required)
- `is_active` (`bool`, required)
- `api_version` (`str | null`, required)
- `created_at` (`str`, required)
- `object` (`Literal["webhook"]`, required)
- `livemode` (`bool`, required)

### WebhookAddonRef

- `id` (`str`, required)
- `name` (`str`, required)

### WebhookBalance

- `unlimited` (`bool`, required) — true when the plan balance is unlimited: usage never spends it and only the plan balance limit caps it.
- `current_balance` (`float`, optional) — The available balance, plan plus purchased, in rate scale. Equal to totalBalance. Omitted when unlimited is true.
- `plan_balance` (`float`, optional) — The plan part in rate scale: spent first, replaced or rolled over at each reset, negative while overage is owed. Omitted when unlimited is true.
- `purchased_balance` (`float`, required) — The purchased part in rate scale: top-ups and manual adjustments, spent after the plan part and kept until the subscription ends.
- `total_balance` (`float`, optional) — planBalance plus purchasedBalance, in rate scale. Omitted when unlimited is true.

### WebhookBankRef

- `bank_name` (`str | null`, required)
- `last4` (`str`, required)

### WebhookCardInfo

- `brand` (`str`, required)
- `last4` (`str`, required)
- `exp_month` (`float`, required)
- `exp_year` (`float`, required)

### WebhookCreditsBalance

- `unlimited` (`bool`, required) — true when the plan credits are unlimited: usage never spends them and only the plan credit limit caps it.
- `plan_credits` (`float`, optional) — Plan credits left. Omitted when unlimited is true.
- `purchased_credits` (`float`, required)
- `total_credits` (`float`, optional) — planCredits plus purchasedCredits. Omitted when unlimited is true.

### WebhookPlanGrantTimelineEvent

- `id` (`str`, required) — The public ID of this plan grant event.
- `type` (`Literal["created", "updated", "expired", "revoked"]`, required) — The durable lifecycle transition recorded by this event.
- `reason` (`str`, required) — The reason recorded for this transition.
- `source` (`Literal["dashboard", "api", "system"]`, required) — Where this transition originated.
- `previous_expires_at` (`str | null`, required) — The prior expiration deadline for an update, otherwise null.
- `expires_at` (`str | null`, required) — The expiration deadline after this transition, if any.
- `duration` (`Literal["cycles", "until_date", "until_revoked"] | null`, required) — The duration selected by a create or update event.
- `duration_cycles` (`int | null`, required) — The selected cycle count when duration is cycles.
- `requested_expires_at` (`str | null`, required) — The requested deadline when duration is until_date.
- `created_at` (`str`, required) — When this transition occurred.

### WebhookPlanRef

- `id` (`str`, required)
- `name` (`str`, required)

### WebhookSeatSummary

- `code` (`str`, required)
- `current` (`float | null`, required)
- `included` (`float | null`, required)
- `remaining` (`float | null`, required)
- `unlimited` (`bool | null`, required)

### WebhooksListResult

- `object` (`Literal["list"]`, required)
- `data` (`list[Webhook]`, required)
- `has_more` (`bool`, required)
- `next_cursor` (`str`, optional)

### WebhookTest

- `success` (`bool`, required)
- `delivery_id` (`str`, required)
- `delivered_at` (`str`, required)
- `object` (`Literal["webhook_delivery"]`, required)
- `livemode` (`bool`, required)
