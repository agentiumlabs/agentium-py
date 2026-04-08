"""SSE stream handling for the Agentium SDK."""

from __future__ import annotations

from typing import TYPE_CHECKING, Generic, Iterator, TypeVar

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from httpx_sse import EventSource


T = TypeVar("T")


class StreamEvent(BaseModel, Generic[T]):
    """A single event from an SSE stream.

    Example::

        stream = client.executions.create(
            agent="@creator/agent-name",
            input={"query": "hello"},
            mode="stream",
        )
        for chunk in stream:
            if chunk.event == "delta":
                print(chunk.data.delta, end="", flush=True)
    """

    event: str = Field(description="Event type (e.g., 'delta', 'done', 'error')")
    data: StreamChunk = Field(description="Event payload")  # type: ignore[type-arg]


class StreamChunk(BaseModel):
    """Data payload within a stream event."""

    delta: str = Field(default="", description="Incremental text output")
    execution_id: str = Field(default="", description="Execution identifier")
    status: str = Field(default="", description="Current execution status")
    metadata: object = Field(default=None, description="Additional event metadata")


class Stream(Iterator[StreamEvent]):  # type: ignore[type-arg]
    """An iterable wrapper around an SSE event source.

    Yields :class:`StreamEvent` objects for each server-sent event.

    Example::

        stream = client.executions.create(
            agent="@creator/financial-analyzer",
            input={"data_source": "quarterly.csv"},
            mode="stream",
        )
        for chunk in stream:
            print(chunk.data.delta, end="", flush=True)
    """

    def __init__(self, event_source: EventSource) -> None:
        self._event_source = event_source
        self._iterator = event_source.iter_sse()

    def __iter__(self) -> Stream:
        return self

    def __next__(self) -> StreamEvent:  # type: ignore[type-arg]
        import json

        sse = next(self._iterator)
        data = json.loads(sse.data) if sse.data else {}
        return StreamEvent(
            event=sse.event,
            data=StreamChunk(**data) if isinstance(data, dict) else StreamChunk(),
        )

    def close(self) -> None:
        """Close the underlying event source."""
        # httpx-sse EventSource doesn't have an explicit close,
        # but we can signal we're done consuming
        pass


class AsyncStream:
    """An async iterable wrapper around an SSE event source.

    Example::

        stream = await async_client.executions.create(
            agent="@creator/financial-analyzer",
            input={"data_source": "quarterly.csv"},
            mode="stream",
        )
        async for chunk in stream:
            print(chunk.data.delta, end="", flush=True)
    """

    def __init__(self, event_source: EventSource) -> None:
        self._event_source = event_source
        self._iterator = event_source.aiter_sse()

    def __aiter__(self) -> AsyncStream:
        return self

    async def __anext__(self) -> StreamEvent:  # type: ignore[type-arg]
        import json

        try:
            sse = await self._iterator.__anext__()
        except StopAsyncIteration:
            raise
        data = json.loads(sse.data) if sse.data else {}
        return StreamEvent(
            event=sse.event,
            data=StreamChunk(**data) if isinstance(data, dict) else StreamChunk(),
        )

    async def close(self) -> None:
        """Close the underlying event source."""
        pass
