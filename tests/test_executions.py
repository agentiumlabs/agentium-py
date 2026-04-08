"""Tests for the Executions resource."""

from __future__ import annotations

import json

import httpx
import pytest

from agentium import AgentiumClient
from agentium.types.execution import ExecutionStatus
from tests.conftest import (
    MOCK_API_KEY,
    MOCK_BASE_URL,
    make_execution_json,
    make_paginated_response,
)


def _make_client(response_json: object) -> AgentiumClient:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=response_json)

    transport = httpx.MockTransport(handler)
    http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
    return AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)


class TestExecutionsCreate:
    def test_create_sync(self) -> None:
        client = _make_client(make_execution_json())
        result = client.executions.create(
            agent="@creator/financial-analyzer",
            input={"data_source": "quarterly.csv"},
            mode="sync",
        )
        assert result.id == "exe_abc123"  # type: ignore[union-attr]
        assert result.status == ExecutionStatus.COMPLETED  # type: ignore[union-attr]
        assert result.output is not None  # type: ignore[union-attr]

    def test_create_sends_correct_body(self) -> None:
        captured: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            captured.append(request)
            return httpx.Response(200, json=make_execution_json())

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        client.executions.create(
            agent="@creator/test-agent",
            input={"query": "test"},
            mode="sync",
        )

        body = json.loads(captured[0].content)
        assert body["agent"] == "@creator/test-agent"
        assert body["input"] == {"query": "test"}
        assert body["mode"] == "sync"


class TestExecutionsGet:
    def test_get_execution(self) -> None:
        client = _make_client(make_execution_json())
        execution = client.executions.get("exe_abc123")
        assert execution.id == "exe_abc123"
        assert execution.agent_id == "agt_abc123"
        assert execution.usage is not None
        assert execution.usage.duration_ms == 1500

    def test_get_failed_execution(self) -> None:
        client = _make_client(
            make_execution_json(
                status="failed",
                output=None,
                error={"code": "timeout", "message": "Execution timed out"},
                completed_at=None,
            )
        )
        execution = client.executions.get("exe_abc123")
        assert execution.status == ExecutionStatus.FAILED
        assert execution.error is not None
        assert execution.error.code == "timeout"


class TestExecutionsList:
    def test_list_executions(self) -> None:
        client = _make_client(make_paginated_response(make_execution_json()))
        result = client.executions.list()
        assert len(result.data) == 1
        assert result.data[0].id == "exe_abc123"

    def test_list_with_filters(self) -> None:
        captured: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            captured.append(request)
            return httpx.Response(
                200, json=make_paginated_response(make_execution_json())
            )

        transport = httpx.MockTransport(handler)
        http_client = httpx.Client(transport=transport, base_url=MOCK_BASE_URL)
        client = AgentiumClient(api_key=MOCK_API_KEY, http_client=http_client)
        client.executions.list(agent_id="agt_abc123", status="completed")

        raw_path = captured[0].url.raw_path
        assert b"agent_id=agt_abc123" in raw_path
        assert b"status=completed" in raw_path


class TestExecutionsCancel:
    def test_cancel_execution(self) -> None:
        client = _make_client(make_execution_json(status="cancelled"))
        execution = client.executions.cancel("exe_abc123")
        assert execution.status == ExecutionStatus.CANCELLED
