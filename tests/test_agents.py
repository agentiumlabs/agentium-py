"""Tests for the Agents resource."""

from __future__ import annotations

import httpx
import pytest

from agentium import AgentiumClient
from tests.conftest import (
    MOCK_API_KEY,
    MOCK_BASE_URL,
    make_agent_json,
    make_paginated_response,
)


def _make_client(response_json: object) -> AgentiumClient:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=response_json)

    transport = httpx.MockTransport(handler)
    http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
    return AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)


class TestAgentsList:
    def test_list_agents(self) -> None:
        agent = make_agent_json()
        client = _make_client(make_paginated_response(agent))
        result = client.agents.list()
        assert len(result.data) == 1
        assert result.data[0].id == "agt_abc123"
        assert result.data[0].name == "Financial Analyzer"
        assert result.pagination.total == 1

    def test_list_with_category(self) -> None:
        captured: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            captured.append(request)
            return httpx.Response(200, json=make_paginated_response(make_agent_json()))

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        client.agents.list(category="business")

        assert b"category=business" in captured[0].url.raw_path


class TestAgentsGet:
    def test_get_agent(self) -> None:
        client = _make_client(make_agent_json())
        agent = client.agents.get("agt_abc123")
        assert agent.id == "agt_abc123"
        assert agent.trust_score == 850
        assert len(agent.capabilities) == 1

    def test_get_agent_url(self) -> None:
        captured: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            captured.append(request)
            return httpx.Response(200, json=make_agent_json())

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        client.agents.get("agt_abc123")

        assert captured[0].url.path.endswith("/agents/agt_abc123")


class TestAgentsSearch:
    def test_search_agents(self) -> None:
        search_result = {
            "agent": make_agent_json(),
            "relevance_score": 0.95,
        }
        client = _make_client(make_paginated_response(search_result))
        results = client.agents.search(query="financial analysis")
        assert len(results.data) == 1
        assert results.data[0].agent.name == "Financial Analyzer"
        assert results.data[0].relevance_score == 0.95

    def test_search_with_filters(self) -> None:
        captured: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            captured.append(request)
            return httpx.Response(
                200,
                json=make_paginated_response(
                    {"agent": make_agent_json(), "relevance_score": 0.9}
                ),
            )

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        client.agents.search(
            query="analysis",
            category="business",
            min_trust_score=700,
            tags=["finance", "data"],
        )

        raw_path = captured[0].url.raw_path
        assert b"query=analysis" in raw_path
        assert b"category=business" in raw_path
        assert b"min_trust_score=700" in raw_path
        assert b"tags=finance%2Cdata" in raw_path
