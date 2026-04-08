"""Tests for the streaming module."""

from __future__ import annotations

from agentium.streaming import StreamChunk, StreamEvent


class TestStreamEvent:
    def test_create_stream_event(self) -> None:
        chunk = StreamChunk(delta="Hello", execution_id="exe_abc123", status="running")
        event = StreamEvent(event="delta", data=chunk)
        assert event.event == "delta"
        assert event.data.delta == "Hello"
        assert event.data.execution_id == "exe_abc123"

    def test_done_event(self) -> None:
        chunk = StreamChunk(delta="", execution_id="exe_abc123", status="completed")
        event = StreamEvent(event="done", data=chunk)
        assert event.event == "done"
        assert event.data.status == "completed"


class TestStreamChunk:
    def test_defaults(self) -> None:
        chunk = StreamChunk()
        assert chunk.delta == ""
        assert chunk.execution_id == ""
        assert chunk.status == ""
        assert chunk.metadata is None

    def test_with_values(self) -> None:
        chunk = StreamChunk(
            delta="world",
            execution_id="exe_123",
            status="running",
            metadata={"key": "value"},
        )
        assert chunk.delta == "world"
        assert chunk.execution_id == "exe_123"
