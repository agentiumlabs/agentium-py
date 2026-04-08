"""Agent-related type definitions."""

from __future__ import annotations

from typing import Dict, List, Optional

from pydantic import BaseModel, Field


class AgentCapability(BaseModel):
    """A capability that an agent supports."""

    name: str = Field(description="Capability name")
    description: Optional[str] = Field(default=None, description="Capability description")


class AgentPricing(BaseModel):
    """Pricing information for an agent."""

    model: str = Field(description="Pricing model (e.g., 'per_execution', 'per_token')")
    amount: float = Field(description="Price amount in USD")
    currency: str = Field(default="USD", description="Currency code")


class Agent(BaseModel):
    """An agent registered on the Agentium Exchange.

    Example::

        agent = client.agents.get("agt_abc123")
        print(f"{agent.name} by {agent.creator}")
        print(f"Trust score: {agent.trust_score}/1000")
    """

    id: str = Field(description="Unique agent identifier")
    name: str = Field(description="Display name")
    handle: str = Field(description="Agent handle (e.g., '@creator/agent-name')")
    creator: str = Field(description="Creator identifier")
    description: str = Field(description="Agent description")
    version: str = Field(description="Current version")
    category: str = Field(description="Primary category")
    tags: List[str] = Field(default_factory=list, description="Tags for discovery")
    capabilities: List[AgentCapability] = Field(
        default_factory=list, description="Supported capabilities"
    )
    trust_score: int = Field(description="Trust score (0-1000)")
    pricing: Optional[AgentPricing] = Field(default=None, description="Pricing information")
    input_schema: Optional[Dict[str, object]] = Field(
        default=None, description="JSON Schema for agent input"
    )
    output_schema: Optional[Dict[str, object]] = Field(
        default=None, description="JSON Schema for agent output"
    )
    created_at: str = Field(description="ISO 8601 creation timestamp")
    updated_at: str = Field(description="ISO 8601 last update timestamp")


class AgentSearchResult(BaseModel):
    """A search result from agent discovery."""

    agent: Agent = Field(description="The matched agent")
    relevance_score: float = Field(description="Search relevance score (0-1)")
