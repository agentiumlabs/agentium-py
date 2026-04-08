"""Tests for the Trust resource."""

from __future__ import annotations

import httpx

from agentium import AgentiumClient
from tests.conftest import (
    MOCK_API_KEY,
    MOCK_BASE_URL,
    make_trust_breakdown_json,
    make_trust_score_json,
)


def _make_client(response_json: object) -> AgentiumClient:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=response_json)

    transport = httpx.MockTransport(handler)
    http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
    return AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)


class TestTrustGetScore:
    def test_get_trust_score(self) -> None:
        client = _make_client(make_trust_score_json())
        score = client.trust.get_score("agt_abc123")
        assert score.agent_id == "agt_abc123"
        assert score.score == 850
        assert score.tier == "verified"

    def test_get_trust_score_url(self) -> None:
        captured: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            captured.append(request)
            return httpx.Response(200, json=make_trust_score_json())

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        client.trust.get_score("agt_abc123")

        assert captured[0].url.path.endswith("/trust/agt_abc123")


class TestTrustGetBreakdown:
    def test_get_breakdown(self) -> None:
        client = _make_client(make_trust_breakdown_json())
        breakdown = client.trust.get_breakdown("agt_abc123")
        assert breakdown.overall_score == 850
        assert breakdown.quality == 900
        assert breakdown.safety == 850
        assert breakdown.reliability == 800
        assert breakdown.transparency == 850
        assert len(breakdown.dimensions) == 4

    def test_breakdown_dimensions(self) -> None:
        client = _make_client(make_trust_breakdown_json())
        breakdown = client.trust.get_breakdown("agt_abc123")
        dim_names = [d.name for d in breakdown.dimensions]
        assert "quality" in dim_names
        assert "safety" in dim_names
        assert "reliability" in dim_names

    def test_breakdown_url(self) -> None:
        captured: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            captured.append(request)
            return httpx.Response(200, json=make_trust_breakdown_json())

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        client.trust.get_breakdown("agt_abc123")

        assert captured[0].url.path.endswith("/trust/agt_abc123/breakdown")
