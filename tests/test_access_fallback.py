from __future__ import annotations

import httpx
import pytest
import respx
from httpx import Response

from commet import (
    Commet,
    CommetAPIError,
    FeatureAccessFallback,
    FeatureAccessVariant1,
    UsageCheckFallback,
    UsageCheckVariant1,
)
from commet._async_http import AsyncCommetHTTPClient
from commet._http import CommetHTTPClient
from commet.async_client import AsyncCommet

SERVICE_UNAVAILABLE = Response(
    503, json={"error": {"type": "internal_error", "code": "service_unavailable"}}
)
NOT_FOUND = Response(404, json={"error": {"type": "invalid_request_error", "code": "not_found"}})
BAD_GATEWAY_WITHOUT_JSON = Response(502, text="<html>Bad gateway</html>")
BOOLEAN_FEATURE_DENIED = {
    "object": "feature_access",
    "code": "dark_mode",
    "name": "Dark mode",
    "allowed": False,
    "type": "boolean",
    "enabled": False,
}

METERED_CHECK_ALLOWED = {
    "object": "usage_check",
    "livemode": False,
    "allowed": True,
    "subscriptionStatus": "active",
    "featureCode": "api_calls",
    "quantity": 1,
    "consumptionModel": "metered",
    "current": 10,
    "remaining": 990,
    "unlimited": False,
    "included": 1000,
    "overageEnabled": False,
    "overageUnitPrice": None,
}


@pytest.fixture
def mock_api() -> respx.MockRouter:
    with respx.mock(base_url="https://commet.co/api/v1") as mock:
        yield mock


@pytest.fixture
def without_retry_waits(monkeypatch: pytest.MonkeyPatch) -> None:
    async def skip_async_wait(self: AsyncCommetHTTPClient, delay: float, attempt: int) -> None:
        return None

    monkeypatch.setattr(CommetHTTPClient, "_wait", lambda self, delay, attempt: None)
    monkeypatch.setattr(AsyncCommetHTTPClient, "_wait", skip_async_wait)


class TestAccessChecksAnswerWhenCommetDoesNot:
    def test_check_grants_access_on_5xx_with_default_quantity(
        self, mock_api: respx.MockRouter
    ) -> None:
        mock_api.post("/usage/check").mock(return_value=SERVICE_UNAVAILABLE)

        with Commet(api_key="ck_test_123", retries=0) as client:
            check = client.usage.check(customer_id="cus_1", feature_code="api_calls")

        assert check == UsageCheckFallback(
            allowed=True, fallback=True, feature_code="api_calls", quantity=1
        )

    def test_check_keeps_quantity_sent_when_network_fails(self, mock_api: respx.MockRouter) -> None:
        mock_api.post("/usage/check").mock(side_effect=httpx.ConnectError("connection refused"))

        with Commet(api_key="ck_test_123", retries=0) as client:
            check = client.usage.check(customer_id="cus_1", feature_code="api_calls", quantity=5)

        assert check == UsageCheckFallback(
            allowed=True, fallback=True, feature_code="api_calls", quantity=5
        )

    def test_get_grants_access_on_timeout_and_on_5xx_without_json(
        self, mock_api: respx.MockRouter
    ) -> None:
        mock_api.get("/feature-access/seats").mock(
            side_effect=[httpx.ReadTimeout("timed out"), BAD_GATEWAY_WITHOUT_JSON]
        )

        with Commet(api_key="ck_test_123", retries=0) as client:
            after_timeout = client.feature_access.get("seats", customer_id="cus_1")
            after_bad_gateway = client.feature_access.get("seats", customer_id="cus_1")

        expected = FeatureAccessFallback(allowed=True, fallback=True, code="seats")
        assert after_timeout == expected
        assert after_bad_gateway == expected

    def test_retries_before_answering_with_fallback(
        self, mock_api: respx.MockRouter, without_retry_waits: None
    ) -> None:
        route = mock_api.post("/usage/check").mock(return_value=SERVICE_UNAVAILABLE)

        with Commet(api_key="ck_test_123", retries=2) as client:
            check = client.usage.check(customer_id="cus_1", feature_code="api_calls")

        assert isinstance(check, UsageCheckFallback)
        assert route.call_count == 3

    def test_raises_on_4xx_which_is_an_answer(self, mock_api: respx.MockRouter) -> None:
        mock_api.get("/feature-access/seats").mock(return_value=NOT_FOUND)

        with Commet(api_key="ck_test_123", retries=0) as client:
            with pytest.raises(CommetAPIError) as exc_info:
                client.feature_access.get("seats", customer_id="cus_missing")

        assert exc_info.value.status_code == 404

    def test_returns_api_answer_when_commet_answers(self, mock_api: respx.MockRouter) -> None:
        mock_api.get("/feature-access/dark_mode").mock(
            return_value=Response(200, json=BOOLEAN_FEATURE_DENIED)
        )

        with Commet(api_key="ck_test_123", retries=0) as client:
            access = client.feature_access.get("dark_mode", customer_id="cus_1")

        assert isinstance(access, FeatureAccessVariant1)
        assert access.allowed is False

    def test_check_returns_the_typed_answer_when_commet_answers(
        self, mock_api: respx.MockRouter
    ) -> None:
        mock_api.post("/usage/check").mock(return_value=Response(200, json=METERED_CHECK_ALLOWED))

        with Commet(api_key="ck_test_123", retries=0) as client:
            check = client.usage.check(customer_id="cus_1", feature_code="api_calls")

        assert isinstance(check, UsageCheckVariant1)
        assert check.remaining == 990


@pytest.mark.asyncio
async def test_async_check_grants_access_on_5xx_with_default_quantity(
    mock_api: respx.MockRouter,
) -> None:
    mock_api.post("/usage/check").mock(return_value=SERVICE_UNAVAILABLE)

    async with AsyncCommet(api_key="ck_test_123", retries=0) as client:
        check = await client.usage.check(customer_id="cus_1", feature_code="api_calls")

    assert check == UsageCheckFallback(
        allowed=True, fallback=True, feature_code="api_calls", quantity=1
    )


@pytest.mark.asyncio
async def test_async_check_keeps_quantity_sent_when_network_fails(
    mock_api: respx.MockRouter,
) -> None:
    mock_api.post("/usage/check").mock(side_effect=httpx.ConnectError("connection refused"))

    async with AsyncCommet(api_key="ck_test_123", retries=0) as client:
        check = await client.usage.check(customer_id="cus_1", feature_code="api_calls", quantity=5)

    assert check == UsageCheckFallback(
        allowed=True, fallback=True, feature_code="api_calls", quantity=5
    )


@pytest.mark.asyncio
async def test_async_get_grants_access_on_timeout_and_on_5xx_without_json(
    mock_api: respx.MockRouter,
) -> None:
    mock_api.get("/feature-access/seats").mock(
        side_effect=[httpx.ReadTimeout("timed out"), BAD_GATEWAY_WITHOUT_JSON]
    )

    async with AsyncCommet(api_key="ck_test_123", retries=0) as client:
        after_timeout = await client.feature_access.get("seats", customer_id="cus_1")
        after_bad_gateway = await client.feature_access.get("seats", customer_id="cus_1")

    expected = FeatureAccessFallback(allowed=True, fallback=True, code="seats")
    assert after_timeout == expected
    assert after_bad_gateway == expected


@pytest.mark.asyncio
async def test_async_retries_before_answering_with_fallback(
    mock_api: respx.MockRouter, without_retry_waits: None
) -> None:
    route = mock_api.post("/usage/check").mock(return_value=SERVICE_UNAVAILABLE)

    async with AsyncCommet(api_key="ck_test_123", retries=2) as client:
        check = await client.usage.check(customer_id="cus_1", feature_code="api_calls")

    assert isinstance(check, UsageCheckFallback)
    assert route.call_count == 3


@pytest.mark.asyncio
async def test_async_raises_on_4xx_which_is_an_answer(mock_api: respx.MockRouter) -> None:
    mock_api.get("/feature-access/seats").mock(return_value=NOT_FOUND)

    async with AsyncCommet(api_key="ck_test_123", retries=0) as client:
        with pytest.raises(CommetAPIError) as exc_info:
            await client.feature_access.get("seats", customer_id="cus_missing")

    assert exc_info.value.status_code == 404


@pytest.mark.asyncio
async def test_async_returns_api_answer_when_commet_answers(mock_api: respx.MockRouter) -> None:
    mock_api.get("/feature-access/dark_mode").mock(
        return_value=Response(200, json=BOOLEAN_FEATURE_DENIED)
    )

    async with AsyncCommet(api_key="ck_test_123", retries=0) as client:
        access = await client.feature_access.get("dark_mode", customer_id="cus_1")

    assert isinstance(access, FeatureAccessVariant1)
    assert access.allowed is False
