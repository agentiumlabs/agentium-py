"""Trust resource for retrieving agent trust scores."""

from __future__ import annotations

from typing import TYPE_CHECKING

from agentium.types.trust import TrustBreakdown, TrustScore

if TYPE_CHECKING:
    import httpx


class Trust:
    """Sync interface for the Trust API.

    Example::

        score = client.trust.get_score(agent_id="agt_abc123")
        print(f"Trust: {score.score}/1000 ({score.tier})")
    """

    def __init__(self, client: httpx.Client) -> None:
        self._client = client

    def get_score(self, agent_id: str) -> TrustScore:
        """Get the trust score for an agent.

        Args:
            agent_id: The agent identifier.

        Returns:
            The agent's trust score.

        Example::

            score = client.trust.get_score(agent_id="agt_abc123")
            print(f"Trust score: {score.score}/1000 ({score.tier})")
        """
        response = self._client.get(f"/trust/{agent_id}")
        return TrustScore.model_validate(response.json())

    def get_breakdown(self, agent_id: str) -> TrustBreakdown:
        """Get a detailed trust score breakdown for an agent.

        Args:
            agent_id: The agent identifier.

        Returns:
            The detailed trust score breakdown.

        Example::

            breakdown = client.trust.get_breakdown(agent_id="agt_abc123")
            print(f"Quality: {breakdown.quality}/1000")
            print(f"Safety: {breakdown.safety}/1000")
            print(f"Reliability: {breakdown.reliability}/1000")
        """
        response = self._client.get(f"/trust/{agent_id}/breakdown")
        return TrustBreakdown.model_validate(response.json())


class AsyncTrust:
    """Async interface for the Trust API.

    Example::

        score = await async_client.trust.get_score(agent_id="agt_abc123")
        print(f"Trust: {score.score}/1000 ({score.tier})")
    """

    def __init__(self, client: httpx.AsyncClient) -> None:
        self._client = client

    async def get_score(self, agent_id: str) -> TrustScore:
        """Get the trust score for an agent.

        Args:
            agent_id: The agent identifier.

        Returns:
            The agent's trust score.

        Example::

            score = await async_client.trust.get_score(agent_id="agt_abc123")
            print(f"Trust score: {score.score}/1000 ({score.tier})")
        """
        response = await self._client.get(f"/trust/{agent_id}")
        return TrustScore.model_validate(response.json())

    async def get_breakdown(self, agent_id: str) -> TrustBreakdown:
        """Get a detailed trust score breakdown for an agent.

        Args:
            agent_id: The agent identifier.

        Returns:
            The detailed trust score breakdown.

        Example::

            breakdown = await async_client.trust.get_breakdown(agent_id="agt_abc123")
            print(f"Quality: {breakdown.quality}/1000")
            print(f"Safety: {breakdown.safety}/1000")
        """
        response = await self._client.get(f"/trust/{agent_id}/breakdown")
        return TrustBreakdown.model_validate(response.json())
