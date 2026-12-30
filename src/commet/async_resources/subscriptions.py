# ruff: noqa: E501

from __future__ import annotations

import builtins
from typing import Literal

from .._async_http import AsyncCommetHTTPClient
from .._shared import build_body
from ..types import (
    BalanceAdjustment,
    BalanceTopup,
    CreatedSubscription,
    CreditGrant,
    DeletedSubscriptionAddon,
    PaymentMethodUpdateCheckout,
    PlanChange,
    PrepaidPeriodsCheckout,
    PreviewChange,
    ReactivatedSubscription,
    RecoveryLink,
    Subscription,
    SubscriptionAddon,
    SubscriptionAutoTopUp,
    SubscriptionResume,
    SubscriptionsListResult,
    SubscriptionStatus,
    _parse_data,
    _parse_union_data,
)


class AsyncSubscriptionsResource:
    def __init__(self, http: AsyncCommetHTTPClient) -> None:
        self._http = http

    async def deactivate_addon(self, id: str, addon_id: str) -> DeletedSubscriptionAddon:
        """Deactivate an add-on from a subscription."""
        return _parse_data(
            await self._http.delete(f"/subscriptions/{id}/addons/{addon_id}"),
            DeletedSubscriptionAddon,
        )

    async def activate_addon(
        self,
        id: str,
        *,
        addon_id: str,
        success_url: str | None = None,
        idempotency_key: str | None = None,
    ) -> SubscriptionAddon:
        """Activate an add-on on a subscription. Creates the activation invoice and charges a prorated amount for the current billing period; the add-on is active once the payment is confirmed. During a trial, a prorated amount below the currency's minimum charge is not charged: with a saved payment method the add-on is active at once, and the first charge after the trial bills it in full. Send successUrl to receive, when there is no saved payment method or it is declined, a checkout that charges the activation and saves the method. Rejected with 409 subscription_not_active when the subscription is not active or trialing, before anything is charged, and with 409 while the add-on is active or an activation of it is still processing. An add-on that the subscription's plan version does not sell is rejected with addon_unavailable."""
        body = build_body(addon_id=addon_id, success_url=success_url)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/addons", body, idempotency_key=idempotency_key
            ),
            SubscriptionAddon,
        )

    async def get_auto_top_up(self, id: str) -> SubscriptionAutoTopUp:
        """Read whether the subscription tops up automatically with its saved payment method when its available credits or balance reach a threshold, with the top-ups used this period and the last failure."""
        return _parse_data(
            await self._http.get(f"/subscriptions/{id}/auto-top-up"), SubscriptionAutoTopUp
        )

    async def update_auto_top_up(
        self,
        id: str,
        *,
        enabled: bool | None = None,
        threshold: int | None = None,
        quantity: int | None = None,
        amount: int | None = None,
        max_per_period: int | None = None,
        idempotency_key: str | None = None,
    ) -> SubscriptionAutoTopUp:
        """Turn automatic top-ups on or off and set the threshold, the size of each top-up and the maximum top-ups per period. Send only the fields that change. On a credits plan each top-up buys `quantity` credits; on a balance plan it adds `amount` in minor units of the subscription currency. Each top-up is charged at the plan's volume price its size reaches, plus tax, and `threshold` is in the same minor units. Enabling requires a plan that sells credits or has balance top-ups on. The size must be at least the plan's minimum when auto top-up is enabled or when the size changes, so turning it off keeps working after the minimum rises. Saving it enabled resumes a paused auto top-up."""
        body = build_body(
            enabled=enabled,
            threshold=threshold,
            quantity=quantity,
            amount=amount,
            max_per_period=max_per_period,
        )
        return _parse_data(
            await self._http.patch(
                f"/subscriptions/{id}/auto-top-up", body, idempotency_key=idempotency_key
            ),
            SubscriptionAutoTopUp,
        )

    async def adjust_balance(
        self,
        id: str,
        *,
        amount: int,
        reason: str | None = None,
        type: Literal["credits", "balance"] | None = None,
        idempotency_key: str | None = None,
    ) -> BalanceAdjustment:
        """Adjust a subscription's balance or credits by a signed amount. Positive adds, negative subtracts."""
        body = build_body(amount=amount, reason=reason, type=type)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/balance/adjust", body, idempotency_key=idempotency_key
            ),
            BalanceAdjustment,
        )

    async def topup_balance(
        self,
        id: str,
        *,
        amount: int,
        success_url: str | None = None,
        idempotency_key: str | None = None,
    ) -> BalanceTopup:
        """Top up a balance subscription. Creates the top-up invoice and charges the customer's payment method for the amount, at the plan's volume price when the amount reaches one (the whole amount pays the highest volume price it reaches), plus tax. Once the payment is confirmed, adds the amount to the subscription's purchased balance (after paying back any overage owed on the plan balance), marks the invoice paid and emits `balance.topped_up`. Purchased balance is spent after the plan balance and is kept until the subscription ends. Send successUrl to receive, when there is no saved payment method or it is declined, a checkout that charges the top-up and saves the method. Rejected with 400 when the subscription is not on a balance plan, its plan has top-ups turned off, or the amount is below the effective minimum: the plan's minimum top-up in the subscription currency, raised to the currency's minimum charge."""
        body = build_body(amount=amount, success_url=success_url)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/balance/topup", body, idempotency_key=idempotency_key
            ),
            BalanceTopup,
        )

    async def cancel(
        self,
        id: str,
        *,
        reason: str | None = None,
        immediate: bool | None = None,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """Cancel immediately or at period end and return the updated subscription. When the plan's group has a default free plan, a paid subscription moves to that plan instead of ending: now when `immediate` is true, otherwise at the end of the period or trial as a scheduled plan change that `POST /subscriptions/{id}/uncancel` undoes. An immediate cancellation also applies to a subscription already scheduled to end, and keeps the stored reason unless you send another. The move sends `subscription.plan_change_scheduled` and `subscription.plan_changed` with the `reason` as `cancelReason`, never `subscription.canceled`. Cancelling the default plan itself ends the subscription."""
        body = build_body(reason=reason, immediate=immediate)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/cancel", body, idempotency_key=idempotency_key
            ),
            Subscription,
        )

    async def change_plan(
        self,
        id: str,
        *,
        new_billing_interval: Literal["weekly", "monthly", "quarterly", "semiannual", "yearly"]
        | None = None,
        success_url: str | None = None,
        offer_id: str | None = None,
        promo_code: str | None = None,
        custom_trial_days: int | None = None,
        effective: Literal["now", "period_end"] | None = None,
        new_plan_id: str | None = None,
        plan_code: str | None = None,
        plan_version_id: str | None = None,
        idempotency_key: str | None = None,
    ) -> PlanChange:
        """Change plan or billing interval. effective chooses when a change between two paid plans applies, now or at the renewal, and allows any plan of your organization; without it the plans must be in the same plan group, whose order decides. An immediate change optionally applies an Offer by offerId or the Offer of a promoCode. Scheduled changes accept neither offerId nor promoCode. From a free plan, a promoCode opens the checkout with the code applied and counts its use when the checkout is paid; without offerId or promoCode, a destination price whose free trial requires no payment method starts that trial right away without checkout. During a trial without a payment method, an immediate change returns 409 no_payment_method; scheduled changes still apply. While a cancellation is scheduled every change returns 409 already_scheduled; uncancel the subscription first."""
        body = build_body(
            new_billing_interval=new_billing_interval,
            success_url=success_url,
            offer_id=offer_id,
            promo_code=promo_code,
            custom_trial_days=custom_trial_days,
            effective=effective,
            new_plan_id=new_plan_id,
            plan_code=plan_code,
            plan_version_id=plan_version_id,
        )
        return _parse_union_data(
            await self._http.post(
                f"/subscriptions/{id}/change-plan", body, idempotency_key=idempotency_key
            ),
            "PlanChange",
        )

    async def change_version(
        self,
        id: str,
        *,
        plan_version_id: str,
        effective: Literal["now", "period_end"],
        currency: str | None = None,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """Move a subscription to a newer published version of its plan, now or at the end of the period, without proration; an older version is rejected with version_not_newer, and a subscription on a running experiment moves only to a later version of that experiment. The subscription keeps its currency and its price: a destination that does not sell its currency is rejected with missing_regional_price unless currency asks to charge it in USD from its renewal, and one that does not sell the price it pays with price_not_found. A free version moves only to a free version and a paid one only to a paid one (validation_error). A subscription whose usage does not fit the destination, or with an active add-on the destination does not sell, is not moved either, and the error says why. Each change is recorded as a move of this one subscription in the plan's moves. Repeating the same request changes nothing; a new one replaces the pending move."""
        body = build_body(plan_version_id=plan_version_id, effective=effective, currency=currency)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/change-version", body, idempotency_key=idempotency_key
            ),
            Subscription,
        )

    async def purchase_credits(
        self,
        id: str,
        *,
        credit_pack_id: str | None = None,
        quantity: int | None = None,
        success_url: str | None = None,
        idempotency_key: str | None = None,
    ) -> CreditGrant:
        """Purchase a whole credit quantity at the subscription plan's price per credit and minimum. A quantity that reaches one of the plan's volume prices pays the highest one it reaches on every credit. Creates the purchase invoice, charges the saved payment method and adds the purchased credits once the payment is confirmed. Send successUrl to receive, when there is no saved payment method or it is declined, a checkout that charges the purchase and saves the method."""
        body = build_body(credit_pack_id=credit_pack_id, quantity=quantity, success_url=success_url)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/credits", body, idempotency_key=idempotency_key
            ),
            CreditGrant,
        )

    async def extend_trial(
        self, id: str, *, trial_ends_at: str, idempotency_key: str | None = None
    ) -> Subscription:
        """Move the end of a running trial to a later date. Nothing is charged until the new date: the first charge, or the move to the default plan when no payment method is saved, happens at the new trialEndsAt. Credits, balance and included usage keep refilling every month of the trial (every week on weekly plans) until the day it ends. Fires trial.extended."""
        body = build_body(trial_ends_at=trial_ends_at)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/extend-trial", body, idempotency_key=idempotency_key
            ),
            Subscription,
        )

    async def apply_offer(
        self,
        id: str,
        *,
        offer_id: str,
        expires_at: str | None = None,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """Apply a direct Offer to a subscription. On a pending checkout it quotes or replaces the checkout discount, which starts after the plan price trial when there is one, and the existing checkout URL remains unchanged. On an active subscription it applies the Offer immediately with its discount phases starting at the next billing cycle; the call is rejected while another applied Offer still has active or upcoming discount phases."""
        body = build_body(offer_id=offer_id, expires_at=expires_at)
        return _parse_data(
            await self._http.put(
                f"/subscriptions/{id}/offer", body, idempotency_key=idempotency_key
            ),
            Subscription,
        )

    async def remove_offer(self, id: str) -> Subscription:
        """Remove the quoted direct Offer from a subscription's pending payment checkout. The existing checkout URL remains unchanged and returns to its undiscounted price."""
        return _parse_data(await self._http.delete(f"/subscriptions/{id}/offer"), Subscription)

    async def pause(
        self,
        id: str,
        *,
        mode: Literal["immediate", "period_end"],
        duration_days: int | None,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """Pause immediately or schedule a pause for the end of the current billing or trial period. Set durationDays to null for an indefinite pause."""
        body = {**build_body(mode=mode), "duration_days": duration_days}
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/pause", body, idempotency_key=idempotency_key
            ),
            Subscription,
        )

    async def update_pause(
        self, id: str, *, duration_days: int | None, idempotency_key: str | None = None
    ) -> Subscription:
        """Change the duration of a scheduled or active pause. Set durationDays to null to make it indefinite."""
        body = {**build_body(), "duration_days": duration_days}
        return _parse_data(
            await self._http.patch(
                f"/subscriptions/{id}/pause", body, idempotency_key=idempotency_key
            ),
            Subscription,
        )

    async def revoke_pause(self, id: str) -> Subscription:
        """Revoke a pause before it becomes effective. Active pauses must be resumed instead."""
        return _parse_data(await self._http.delete(f"/subscriptions/{id}/pause"), Subscription)

    async def update_payment_method(
        self, id: str, *, success_url: str | None = None, idempotency_key: str | None = None
    ) -> PaymentMethodUpdateCheckout:
        """Creates a hosted checkout to update the payment method of an active, trialing or past_due subscription. Pending-payment subscriptions must use their payment checkout."""
        body = build_body(success_url=success_url)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/payment-method/update", body, idempotency_key=idempotency_key
            ),
            PaymentMethodUpdateCheckout,
        )

    async def create_prepaid_periods_checkout(
        self,
        id: str,
        *,
        periods: int,
        offer_id: str | None = None,
        success_url: str | None = None,
        idempotency_key: str | None = None,
    ) -> PrepaidPeriodsCheckout:
        """Creates a hosted checkout to pay billing periods of a recurring subscription in advance with any payment method. On an active subscription the paid periods start after the last paid period and replace any open prepaid-periods checkout. On a pending-payment subscription the first payment covers the requested periods and replaces its pending checkout. The billing interval does not change."""
        body = build_body(periods=periods, offer_id=offer_id, success_url=success_url)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/prepaid-periods", body, idempotency_key=idempotency_key
            ),
            PrepaidPeriodsCheckout,
        )

    async def preview_change(
        self,
        id: str,
        *,
        billing_interval: Literal[
            "weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"
        ]
        | None = None,
        offer_id: str | None = None,
        promo_code: str | None = None,
        custom_trial_days: int | None = None,
        effective: Literal["now", "period_end"] | None = None,
        plan_id: str | None = None,
        plan_code: str | None = None,
        plan_version_id: str | None = None,
        idempotency_key: str | None = None,
    ) -> PreviewChange:
        """Preview proration details for an immediate plan change without applying it. Free-to-paid changes are never scheduled and the change-plan endpoint returns hosted checkout for them, except a change without offerId or promoCode to a price whose free trial needs no payment method, for a customer who never had that plan: it starts the trial at once, so the preview reports nothing due today. A free-to-paid change with customTrialDays above 0 starts a trial too and also reports nothing due today. Between two paid plans, effective chooses: now previews the change whatever the plans and intervals are, and period_end is scheduled. Without it, interval direction takes precedence: a longer interval is immediate and a shorter interval is scheduled. When the interval is unchanged, a higher-sort-order plan is immediate and a lower-sort-order plan is scheduled. A paid-to-free change is always scheduled. Returns credit, charge, and net amount. Without effective, the target plan must belong to the same plan group as the current plan, otherwise a 400 with code `plans_not_in_same_group` is returned. A change between two free plans has nothing to prorate and returns a zero-amount estimate. Scheduled changes return a 400 with code `plan_change_scheduled`; apply those via the change-plan endpoint. While a cancellation is scheduled the preview returns 409 with code `already_scheduled`, as the change would; uncancel the subscription first. Pass offerId to quote the destination plan with an Offer, or promoCode to quote it with the Offer of a promo code validated with the checkout's rules."""
        body = build_body(
            billing_interval=billing_interval,
            offer_id=offer_id,
            promo_code=promo_code,
            custom_trial_days=custom_trial_days,
            effective=effective,
            plan_id=plan_id,
            plan_code=plan_code,
            plan_version_id=plan_version_id,
        )
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/preview-change", body, idempotency_key=idempotency_key
            ),
            PreviewChange,
        )

    async def reactivate(
        self, id: str, *, offer_id: str | None = None, idempotency_key: str | None = None
    ) -> ReactivatedSubscription:
        """Reactivates a subscription. A past_due subscription retries its outstanding renewal charge (recovering to active on success). A canceled subscription generates a fresh invoice, charges the saved card, and resets the billing period; when that invoice totals zero, for example under an Offer, it is marked paid without a charge and the subscription becomes active at once, still requiring a saved payment method. When the customer already has another open subscription, reactivating a canceled one is rejected with already_has_active_subscription and nothing is charged; a first payment left pending on another subscription is canceled instead, as creating a subscription does. On a successful charge the subscription becomes active; a declined charge returns an error with a recoveryUrl in the error details that can be sent to the customer to update their card. A past_due subscription without a payment method returns no_payment_method with the same recoveryUrl. A canceled subscription may apply an Offer by offerId; past-due recovery cannot."""
        body = build_body(offer_id=offer_id)
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/reactivate", body, idempotency_key=idempotency_key
            ),
            ReactivatedSubscription,
        )

    async def create_recovery_link(
        self, id: str, *, idempotency_key: str | None = None
    ) -> RecoveryLink:
        """Generates a hosted, signed recovery link that lets the customer pay the outstanding renewal charge for a past_due subscription. Unlike reactivate, which charges server-to-server, this returns a link the merchant can deliver through their own email, SMS, or dashboard. The link carries a self-contained signed token and stays payable while the subscription is past_due and the renewal is unpaid. If dunning cancels the subscription, the same link still collects that renewal and paying it reactivates the subscription; if the customer already has another open subscription, the link charges nothing."""
        return _parse_data(
            await self._http.post(
                f"/subscriptions/{id}/recovery-links", idempotency_key=idempotency_key
            ),
            RecoveryLink,
        )

    async def resume(self, id: str, *, idempotency_key: str | None = None) -> SubscriptionResume:
        """Resume a paused subscription. Immediate pauses continue the preserved period without a charge. Period-end pauses charge a new period before access is restored."""
        return _parse_data(
            await self._http.post(f"/subscriptions/{id}/resume", idempotency_key=idempotency_key),
            SubscriptionResume,
        )

    async def get(self, id: str) -> Subscription:
        """Get a subscription by its public ID, regardless of status (including pending_payment and past_due)."""
        return _parse_data(await self._http.get(f"/subscriptions/{id}"), Subscription)

    async def revoke_scheduled_plan_change(self, id: str) -> Subscription:
        """Revoke the plan or interval change scheduled for the end of the period, so the subscription stays on its current plan. Returns the updated subscription."""
        return _parse_data(
            await self._http.delete(f"/subscriptions/{id}/scheduled-plan-change"), Subscription
        )

    async def revoke_scheduled_version_change(self, id: str) -> Subscription:
        """Cancel the move to another plan version pending for the next renewal, so the subscription stays on its version, and send subscription.version_change_canceled with reason canceled_by_merchant. A move made now has nothing pending to revoke. With nothing pending it changes nothing. Returns the subscription."""
        return _parse_data(
            await self._http.delete(f"/subscriptions/{id}/scheduled-version-change"), Subscription
        )

    async def uncancel(self, id: str, *, idempotency_key: str | None = None) -> Subscription:
        """Revert a scheduled cancellation and return the updated subscription. Only works before cancellation takes effect. When the cancellation scheduled a move to the group's default plan instead, it reverts that move: the subscription keeps its plan and renews normally."""
        return _parse_data(
            await self._http.post(f"/subscriptions/{id}/uncancel", idempotency_key=idempotency_key),
            Subscription,
        )

    async def get_active(self, *, customer_id: str) -> Subscription | None:
        """Get the active subscription for a customer. Returns null if none."""
        query = build_body(customer_id=customer_id)
        return _parse_data(await self._http.get("/subscriptions/active", query), Subscription)

    async def list(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
        customer_id: str | None = None,
        status: SubscriptionStatus | None = None,
        plan_version_id: str | None = None,
    ) -> SubscriptionsListResult:
        """List subscriptions, newest first. Filter by customer ID, status or plan version. Send `limit` or `cursor` to receive them in pages and follow `nextCursor` while `hasMore` is true; without them the response holds every matching subscription, up to 80,000."""
        query = build_body(
            cursor=cursor,
            limit=limit,
            customer_id=customer_id,
            status=status,
            plan_version_id=plan_version_id,
        )
        return _parse_data(await self._http.get("/subscriptions", query), SubscriptionsListResult)

    async def create(
        self,
        *,
        customer_id: str,
        billing_interval: Literal[
            "weekly", "monthly", "quarterly", "semiannual", "yearly", "one_time"
        ]
        | None = None,
        price_id: str | None = None,
        initial_seats: dict[str, int] | None = None,
        provider: Literal["stripe"] | Literal["commet"] | Literal["dlocal"] | str | None = None,
        payment_method_types: builtins.list[
            Literal[
                "card",
                "mercado_pago",
                "oxxo",
                "google_pay",
                "smartpix",
                "apple_pay",
                "link",
                "nequi",
            ]
        ]
        | None = None,
        name: str | None = None,
        start_date: str | None = None,
        success_url: str | None = None,
        prepaid_periods: int | None = None,
        cancel_at_period_end: bool | None = None,
        plan_version_id: str | None = None,
        offer_id: str | None = None,
        promo_code: str | None = None,
        custom_trial_days: int | None = None,
        skip_trial: bool | None = None,
        card_promotion_id: str | None = None,
        plan_id: str | None = None,
        plan_code: str | None = None,
        idempotency_key: str | None = None,
    ) -> CreatedSubscription:
        """Create a subscription for a customer. Commet selects the default price when priceId is omitted. The subscription starts at the base USD price; country pricing is resolved from the buyer's request country when the checkout opens. Without an offer override, Commet applies the price's automatic introductory Offer. Pass offerId to apply an active compatible Offer directly, or cardPromotionId to preselect a card-eligible Promotional Offer for the initial checkout when card promotions are enabled for the organization. For the initial checkout, provider accepts either a processor name or an exact payment connection ID. When the price's free trial requires no payment method, the subscription starts trialing right away with no checkout (checkoutUrl null, hasPaymentMethod false); it cannot be combined with offerId, promoCode, cardPromotionId, provider or paymentMethodTypes, and an organization that cannot charge yet receives 403. When the customer already has a past_due subscription, the 409 error details carry its subscriptionId, its status and, while its renewal is unpaid, a recoveryUrl where the customer can pay it."""
        body = build_body(
            customer_id=customer_id,
            billing_interval=billing_interval,
            price_id=price_id,
            initial_seats=initial_seats,
            provider=provider,
            payment_method_types=payment_method_types,
            name=name,
            start_date=start_date,
            success_url=success_url,
            prepaid_periods=prepaid_periods,
            cancel_at_period_end=cancel_at_period_end,
            plan_version_id=plan_version_id,
            offer_id=offer_id,
            promo_code=promo_code,
            custom_trial_days=custom_trial_days,
            skip_trial=skip_trial,
            card_promotion_id=card_promotion_id,
            plan_id=plan_id,
            plan_code=plan_code,
        )
        return _parse_data(
            await self._http.post("/subscriptions", body, idempotency_key=idempotency_key),
            CreatedSubscription,
        )
