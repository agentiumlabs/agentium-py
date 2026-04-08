"""Tests for the Agentium client."""

from __future__ import annotations

import os

import httpx
import pytest

from agentium import AgentiumClient, AsyncAgentiumClient
from agentium.exceptions import (
    AuthenticationError,
    InternalServerError,
    NotFoundError,
    RateLimitError,
)

MOCK_API_KEY = "ag_live_test_key_123"
MOCK_BASE_URL = "https://test.agentium.space/v1"


class TestAgentiumClientInit:
    def test_init_with_api_key(self) -> None:
        transport = httpx.MockTransport(lambda r: httpx.Response(200, json={}))
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        assert client.api_key == MOCK_API_KEY

    def test_init_from_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("AGENTIUM_API_KEY", "ag_live_from_env")
        transport = httpx.MockTransport(lambda r: httpx.Response(200, json={}))
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(http_client=http_client)
        assert client.api_key == "ag_live_from_env"

    def test_init_no_key_raises(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("AGENTIUM_API_KEY", raising=False)
        with pytest.raises(AuthenticationError, match="No API key"):
            AgentiumClient()

    def test_context_manager(self) -> None:
        transport = httpx.MockTransport(lambda r: httpx.Response(200, json={}))
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        with AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client) as client:
            assert client.api_key == MOCK_API_KEY

    def test_resource_accessors(self) -> None:
        transport = httpx.MockTransport(lambda r: httpx.Response(200, json={}))
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        assert client.agents is not None
        assert client.executions is not None
        assert client.trust is not None


class TestAsyncAgentiumClientInit:
    def test_init_with_api_key(self) -> None:
        transport = httpx.MockTransport(lambda r: httpx.Response(200, json={}))
        http_client = httpx.AsyncClient(transport=transport, base_url=MOCK_BASE_URL)
        client = AsyncAgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        assert client.api_key == MOCK_API_KEY

    def test_init_no_key_raises(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("AGENTIUM_API_KEY", raising=False)
        with pytest.raises(AuthenticationError, match="No API key"):
            AsyncAgentiumClient()

    @pytest.mark.asyncio
    async def test_async_context_manager(self) -> None:
        transport = httpx.MockTransport(lambda r: httpx.Response(200, json={}))
        http_client = httpx.AsyncClient(transport=transport, base_url=MOCK_BASE_URL)
        async with AsyncAgentiumClient(
            api_key=MOCK_API_KEY, http_client=http_client
        ) as client:
            assert client.api_key == MOCK_API_KEY


class TestErrorHandling:
    def _make_client(self, status: int, body: object = None) -> AgentiumClient:
        if body is None:
            body = {"message": "Error"}

        def handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(status, json=body)

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        return AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)

    def test_401_raises_auth_error(self) -> None:
        client = self._make_client(401, {"message": "Invalid API key"})
        with pytest.raises(AuthenticationError):
            client.agents.get("agt_abc123")

    def test_404_raises_not_found(self) -> None:
        client = self._make_client(404, {"message": "Not found"})
        with pytest.raises(NotFoundError):
            client.agents.get("agt_nonexistent")

    def test_429_raises_rate_limit(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(
                429,
                json={"message": "Rate limited"},
                headers={"Retry-After": "30"},
            )

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        with pytest.raises(RateLimitError) as exc_info:
            client.agents.get("agt_abc123")
        assert exc_info.value.retry_after == 30.0

    def test_500_raises_internal_error(self) -> None:
        client = self._make_client(500, {"message": "Internal error"})
        with pytest.raises(InternalServerError):
            client.agents.get("agt_abc123")
