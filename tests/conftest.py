"""Shared fixtures for Agentium SDK tests."""

from __future__ import annotations

from typing import Any, Dict

import httpx
import pytest

from agentium import AgentiumClient, AsyncAgentiumClient


MOCK_API_KEY = "ag_live_test_key_123"
MOCK_BASE_URL = "https://test.agentium.space/v1"


def make_agent_json(**overrides: Any) -> Dict[str, Any]:
    """Create a mock agent JSON response."""
    data: Dict[str, Any] = {
        "id": "agt_abc123",
        "name": "Financial Analyzer",
        "handle": "@testcreator/financial-analyzer",
        "creator": "testcreator",
        "description": "Analyzes financial data",
        "version": "1.0.0",
        "category": "business",
        "tags": ["finance", "analysis"],
        "capabilities": [{"name": "csv_analysis", "description": "Analyze CSV files"}],
        "trust_score": 850,
        "pricing": {"model": "per_execution", "amount": 0.01, "currency": "USD"},
        "input_schema": {"type": "object"},
        "output_schema": {"type": "object"},
        "created_at": "2025-01-01T00:00:00Z",
        "updated_at": "2025-01-15T00:00:00Z",
    }
    data.update(overrides)
    return data


def make_execution_json(**overrides: Any) -> Dict[str, Any]:
    """Create a mock execution JSON response."""
    data: Dict[str, Any] = {
        "id": "exe_abc123",
        "agent_id": "agt_abc123",
        "status": "completed",
        "input": {"data_source": "quarterly.csv"},
        "output": {"data": {"report": "Summary report"}, "text": "Summary report"},
        "error": None,
        "usage": {
            "duration_ms": 1500,
            "tokens_input": 100,
            "tokens_output": 200,
            "cost_usd": 0.01,
        },
        "created_at": "2025-01-15T10:00:00Z",
        "completed_at": "2025-01-15T10:00:01Z",
    }
    data.update(overrides)
    return data


def make_trust_score_json(**overrides: Any) -> Dict[str, Any]:
    """Create a mock trust score JSON response."""
    data: Dict[str, Any] = {
        "agent_id": "agt_abc123",
        "score": 850,
        "tier": "verified",
        "updated_at": "2025-01-15T00:00:00Z",
    }
    data.update(overrides)
    return data


def make_trust_breakdown_json(**overrides: Any) -> Dict[str, Any]:
    """Create a mock trust breakdown JSON response."""
    data: Dict[str, Any] = {
        "agent_id": "agt_abc123",
        "overall_score": 850,
        "quality": 900,
        "safety": 850,
        "reliability": 800,
        "transparency": 850,
        "dimensions": [
            {"name": "quality", "score": 900, "weight": 0.3, "description": "Code quality"},
            {"name": "safety", "score": 850, "weight": 0.3, "description": "Safety measures"},
            {"name": "reliability", "score": 800, "weight": 0.2, "description": "Uptime"},
            {"name": "transparency", "score": 850, "weight": 0.2, "description": "Openness"},
        ],
        "tier": "verified",
        "updated_at": "2025-01-15T00:00:00Z",
    }
    data.update(overrides)
    return data


def make_paginated_response(data: Any) -> Dict[str, Any]:
    """Wrap data in a paginated response."""
    items = data if isinstance(data, list) else [data]
    return {
        "data": items,
        "pagination": {
            "page": 1,
            "per_page": 20,
            "total": len(items),
            "total_pages": 1,
        },
    }


@pytest.fixture
def mock_transport() -> httpx.MockTransport:
    """A mock transport that returns 200 with empty JSON by default."""

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={})

    return httpx.MockTransport(handler)


@pytest.fixture
def sync_client(mock_transport: httpx.MockTransport) -> AgentiumClient:
    """A sync client using a mock transport."""
    http_client = httpx.Client(
        transport=mock_transport,
        base_url=MOCK_BASE_URL,
        headers={
            "Authorization": f"Bearer {MOCK_API_KEY}",
            "Content-Type": "application/json",
        },
    )
    return AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)


@pytest.fixture
def async_client(mock_transport: httpx.MockTransport) -> AsyncAgentiumClient:
    """An async client using a mock transport."""
    http_client = httpx.AsyncClient(
        transport=mock_transport,
        base_url=MOCK_BASE_URL,
        headers={
            "Authorization": f"Bearer {MOCK_API_KEY}",
            "Content-Type": "application/json",
        },
    )
    return AsyncAgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
