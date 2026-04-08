"""Agentium — Official Python SDK for the Agentium Exchange.

Example::

    from agentium import AgentiumClient

    client = AgentiumClient(api_key="ag_live_...")
    result = client.executions.create(
        agent="@creator/financial-analyzer",
        input={"data_source": "quarterly.csv"},
        mode="sync",
    )
    print(result.output.text)
"""

from agentium._async_client import AsyncAgentiumClient
from agentium._constants import SDK_VERSION
from agentium.client import AgentiumClient
from agentium.exceptions import (
    AgentiumError,
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    InternalServerError,
    NotFoundError,
    PermissionError,
    RateLimitError,
)
from agentium.streaming import AsyncStream, Stream, StreamChunk, StreamEvent
from agentium.types import (
    Agent,
    AgentCapability,
    AgentPricing,
    AgentSearchResult,
    Execution,
    ExecutionOutput,
    ExecutionStatus,
    ExecutionUsage,
    PaginatedResponse,
    Pagination,
    TrustBreakdown,
    TrustDimension,
    TrustScore,
)

__version__ = SDK_VERSION

__all__ = [
    # Clients
    "AgentiumClient",
    "AsyncAgentiumClient",
    # Agent types
    "Agent",
    "AgentCapability",
    "AgentPricing",
    "AgentSearchResult",
    # Execution types
    "Execution",
    "ExecutionOutput",
    "ExecutionStatus",
    "ExecutionUsage",
    # Trust types
    "TrustBreakdown",
    "TrustDimension",
    "TrustScore",
    # Streaming
    "AsyncStream",
    "Stream",
    "StreamChunk",
    "StreamEvent",
    # Shared types
    "PaginatedResponse",
    "Pagination",
    # Exceptions
    "AgentiumError",
    "APIConnectionError",
    "APITimeoutError",
    "AuthenticationError",
    "InternalServerError",
    "NotFoundError",
    "PermissionError",
    "RateLimitError",
    # Version
    "__version__",
]
