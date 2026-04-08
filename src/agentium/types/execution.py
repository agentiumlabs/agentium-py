"""Execution-related type definitions."""

from __future__ import annotations

from enum import Enum
from typing import Dict, Optional

from pydantic import BaseModel, Field


class ExecutionStatus(str, Enum):
    """Status of an agent execution."""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    TIMED_OUT = "timed_out"


class ExecutionOutput(BaseModel):
    """Output from a completed agent execution."""

    data: Optional[Dict[str, object]] = Field(default=None, description="Structured output data")
    text: Optional[str] = Field(default=None, description="Text output")

    def __getattr__(self, name: str) -> object:
        """Allow accessing output data fields as attributes."""
        if name.startswith("_"):
            raise AttributeError(name)
        if self.data and name in self.data:
            return self.data[name]
        raise AttributeError(f"Output has no field '{name}'")


class ExecutionUsage(BaseModel):
    """Resource usage for an execution."""

    duration_ms: int = Field(description="Execution duration in milliseconds")
    tokens_input: Optional[int] = Field(default=None, description="Input tokens consumed")
    tokens_output: Optional[int] = Field(default=None, description="Output tokens generated")
    cost_usd: Optional[float] = Field(default=None, description="Total cost in USD")


class ExecutionError(BaseModel):
    """Error details from a failed execution."""

    code: str = Field(description="Machine-readable error code")
    message: str = Field(description="Human-readable error description")


class Execution(BaseModel):
    """An agent execution on the Agentium Exchange.

    Example::

        result = client.executions.create(
            agent="@creator/financial-analyzer",
            input={"data_source": "quarterly.csv"},
            mode="sync",
        )
        print(f"Status: {result.status}")
        print(f"Output: {result.output.text}")
    """

    id: str = Field(description="Unique execution identifier")
    agent_id: str = Field(description="ID of the executed agent")
    status: ExecutionStatus = Field(description="Current execution status")
    input: Dict[str, object] = Field(description="Input provided to the agent")
    output: Optional[ExecutionOutput] = Field(default=None, description="Execution output")
    error: Optional[ExecutionError] = Field(default=None, description="Error details if failed")
    usage: Optional[ExecutionUsage] = Field(default=None, description="Resource usage")
    created_at: str = Field(description="ISO 8601 creation timestamp")
    completed_at: Optional[str] = Field(default=None, description="ISO 8601 completion timestamp")
