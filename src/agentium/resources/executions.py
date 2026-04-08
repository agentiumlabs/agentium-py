"""Executions resource for running and managing agent executions."""

from __future__ import annotations

from typing import TYPE_CHECKING, Dict, Optional, Union

import httpx
from httpx_sse import connect_sse

from agentium._utils import build_query_params, strip_none
from agentium.streaming import AsyncStream, Stream
from agentium.types.execution import Execution
from agentium.types.shared import PaginatedResponse

if TYPE_CHECKING:
    pass


class Executions:
    """Sync interface for the Executions API.

    Example::

        result = client.executions.create(
            agent="@creator/financial-analyzer",
            input={"data_source": "quarterly.csv"},
            mode="sync",
        )
        print(result.output.text)
    """

    def __init__(self, client: httpx.Client) -> None:
        self._client = client

    def create(
        self,
        *,
        agent: str,
        input: Dict[str, object],
        mode: str = "sync",
        timeout: Optional[float] = None,
        metadata: Optional[Dict[str, str]] = None,
    ) -> Union[Execution, Stream]:
        """Create and execute an agent.

        Args:
            agent: Agent handle (e.g., ``"@creator/agent-name"``) or ID.
            input: Input data for the agent.
            mode: Execution mode — ``"sync"`` or ``"stream"``.
            timeout: Maximum execution time in seconds.
            metadata: Arbitrary key-value metadata.

        Returns:
            An :class:`Execution` for sync mode, or a :class:`Stream` for stream mode.

        Example::

            # Synchronous execution
            result = client.executions.create(
                agent="@creator/financial-analyzer",
                input={"data_source": "quarterly.csv", "analysis_type": "summary"},
                mode="sync",
            )
            print(result.output.report)

            # Streaming execution
            stream = client.executions.create(
                agent="@creator/financial-analyzer",
                input={"data_source": "quarterly.csv"},
                mode="stream",
            )
            for chunk in stream:
                print(chunk.data.delta, end="", flush=True)
        """
        body = strip_none(
            {
                "agent": agent,
                "input": input,
                "mode": mode,
                "timeout": timeout,
                "metadata": metadata,
            }
        )

        if mode == "stream":
            with connect_sse(self._client, "POST", "/executions", json=body) as event_source:
                return Stream(event_source)

        response = self._client.post("/executions", json=body)
        return Execution.model_validate(response.json())

    def get(self, execution_id: str) -> Execution:
        """Get an execution by ID.

        Args:
            execution_id: The execution identifier.

        Returns:
            The execution object.

        Example::

            execution = client.executions.get("exe_abc123")
            print(f"Status: {execution.status}")
        """
        response = self._client.get(f"/executions/{execution_id}")
        return Execution.model_validate(response.json())

    def list(
        self,
        *,
        agent_id: Optional[str] = None,
        status: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> PaginatedResponse[Execution]:
        """List executions.

        Args:
            agent_id: Filter by agent ID.
            status: Filter by status.
            page: Page number (1-indexed).
            per_page: Number of results per page.

        Returns:
            A paginated list of executions.

        Example::

            executions = client.executions.list(status="completed", per_page=20)
            for exe in executions.data:
                print(f"{exe.id}: {exe.status}")
        """
        params = build_query_params(
            page=page, per_page=per_page, agent_id=agent_id, status=status
        )
        response = self._client.get("/executions", params=params)
        return PaginatedResponse[Execution].model_validate(response.json())

    def cancel(self, execution_id: str) -> Execution:
        """Cancel a running execution.

        Args:
            execution_id: The execution identifier.

        Returns:
            The updated execution object.

        Example::

            cancelled = client.executions.cancel("exe_abc123")
            print(f"Status: {cancelled.status}")
        """
        response = self._client.post(f"/executions/{execution_id}/cancel")
        return Execution.model_validate(response.json())


class AsyncExecutions:
    """Async interface for the Executions API.

    Example::

        result = await async_client.executions.create(
            agent="@creator/financial-analyzer",
            input={"data_source": "quarterly.csv"},
            mode="sync",
        )
        print(result.output.text)
    """

    def __init__(self, client: httpx.AsyncClient) -> None:
        self._client = client

    async def create(
        self,
        *,
        agent: str,
        input: Dict[str, object],
        mode: str = "sync",
        timeout: Optional[float] = None,
        metadata: Optional[Dict[str, str]] = None,
    ) -> Union[Execution, AsyncStream]:
        """Create and execute an agent.

        Args:
            agent: Agent handle (e.g., ``"@creator/agent-name"``) or ID.
            input: Input data for the agent.
            mode: Execution mode — ``"sync"`` or ``"stream"``.
            timeout: Maximum execution time in seconds.
            metadata: Arbitrary key-value metadata.

        Returns:
            An :class:`Execution` for sync mode, or an :class:`AsyncStream` for stream mode.

        Example::

            # Synchronous execution
            result = await async_client.executions.create(
                agent="@creator/financial-analyzer",
                input={"data_source": "quarterly.csv"},
                mode="sync",
            )
            print(result.output.text)

            # Streaming execution
            stream = await async_client.executions.create(
                agent="@creator/financial-analyzer",
                input={"data_source": "quarterly.csv"},
                mode="stream",
            )
            async for chunk in stream:
                print(chunk.data.delta, end="", flush=True)
        """
        from httpx_sse import aconnect_sse

        body = strip_none(
            {
                "agent": agent,
                "input": input,
                "mode": mode,
                "timeout": timeout,
                "metadata": metadata,
            }
        )

        if mode == "stream":
            async with aconnect_sse(
                self._client, "POST", "/executions", json=body
            ) as event_source:
                return AsyncStream(event_source)

        response = await self._client.post("/executions", json=body)
        return Execution.model_validate(response.json())

    async def get(self, execution_id: str) -> Execution:
        """Get an execution by ID.

        Args:
            execution_id: The execution identifier.

        Returns:
            The execution object.

        Example::

            execution = await async_client.executions.get("exe_abc123")
            print(f"Status: {execution.status}")
        """
        response = await self._client.get(f"/executions/{execution_id}")
        return Execution.model_validate(response.json())

    async def list(
        self,
        *,
        agent_id: Optional[str] = None,
        status: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> PaginatedResponse[Execution]:
        """List executions.

        Args:
            agent_id: Filter by agent ID.
            status: Filter by status.
            page: Page number (1-indexed).
            per_page: Number of results per page.

        Returns:
            A paginated list of executions.

        Example::

            executions = await async_client.executions.list(status="completed")
            for exe in executions.data:
                print(f"{exe.id}: {exe.status}")
        """
        params = build_query_params(
            page=page, per_page=per_page, agent_id=agent_id, status=status
        )
        response = await self._client.get("/executions", params=params)
        return PaginatedResponse[Execution].model_validate(response.json())

    async def cancel(self, execution_id: str) -> Execution:
        """Cancel a running execution.

        Args:
            execution_id: The execution identifier.

        Returns:
            The updated execution object.

        Example::

            cancelled = await async_client.executions.cancel("exe_abc123")
            print(f"Status: {cancelled.status}")
        """
        response = await self._client.post(f"/executions/{execution_id}/cancel")
        return Execution.model_validate(response.json())
