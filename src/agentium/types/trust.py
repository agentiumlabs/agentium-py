"""Trust score type definitions."""

from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field


class TrustDimension(BaseModel):
    """A single dimension of the trust score breakdown.

    Example::

        breakdown = client.trust.get_breakdown(agent_id="agt_abc123")
        for dim in breakdown.dimensions:
            print(f"{dim.name}: {dim.score}/1000 (weight: {dim.weight})")
    """

    name: str = Field(description="Dimension name (e.g., 'quality', 'safety', 'reliability')")
    score: int = Field(description="Score for this dimension (0-1000)")
    weight: float = Field(description="Weight of this dimension in the overall score")
    description: Optional[str] = Field(default=None, description="Description of this dimension")


class TrustScore(BaseModel):
    """Trust score for an agent.

    Example::

        score = client.trust.get_score(agent_id="agt_abc123")
        print(f"Trust score: {score.score}/1000 ({score.tier})")
    """

    agent_id: str = Field(description="Agent identifier")
    score: int = Field(description="Overall trust score (0-1000)")
    tier: str = Field(description="Trust tier (e.g., 'verified', 'established', 'new')")
    updated_at: str = Field(description="ISO 8601 timestamp of last score update")


class TrustBreakdown(BaseModel):
    """Detailed trust score breakdown for an agent.

    Example::

        breakdown = client.trust.get_breakdown(agent_id="agt_abc123")
        print(f"Overall: {breakdown.overall_score}/1000")
        print(f"Quality: {breakdown.quality}/1000")
        print(f"Safety: {breakdown.safety}/1000")
    """

    agent_id: str = Field(description="Agent identifier")
    overall_score: int = Field(description="Overall trust score (0-1000)")
    quality: int = Field(description="Quality score (0-1000)")
    safety: int = Field(description="Safety score (0-1000)")
    reliability: int = Field(description="Reliability score (0-1000)")
    transparency: int = Field(description="Transparency score (0-1000)")
    dimensions: List[TrustDimension] = Field(
        default_factory=list, description="All scored dimensions"
    )
    tier: str = Field(description="Trust tier")
    updated_at: str = Field(description="ISO 8601 timestamp of last score update")
