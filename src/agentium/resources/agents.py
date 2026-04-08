"""Agents resource for discovering and retrieving agents."""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional

from agentium._utils import build_query_params
from agentium.types.agent import Agent, AgentSearchResult
from agentium.types.shared import PaginatedResponse

if TYPE_CHECKING:
    import httpx


class Agents:
    """Sync interface for the Agents API.

    Example::

        agents = client.agents.search(query="financial analysis")
        for agent in agents.data:
            print(f"{agent.name} — {agent.trust_score}/1000")
    """

    def __init__(self, client: httpx.Client) -> None:
        self._client = client

    def list(
        self,
        *,
        category: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> PaginatedResponse[Agent]:
        """List agents on the exchange.

        Args:
            category: Filter by category.
            page: Page number (1-indexed).
            per_page: Number of results per page.

        Returns:
            A paginated list of agents.

        Example::

            agents = client.agents.list(category="business", per_page=10)
            for agent in agents.data:
                print(agent.name)
        """
        params = build_query_params(page=page, per_page=per_page, category=category)
        response = self._client.get("/agents", params=params)
        return PaginatedResponse[Agent].model_validate(response.json())

    def get(self, agent_id: str) -> Agent:
        """Get an agent by ID.

        Args:
            agent_id: The agent identifier (e.g., ``"agt_abc123"``).

        Returns:
            The agent object.

        Example::

            agent = client.agents.get("agt_abc123")
            print(f"{agent.name} by {agent.creator}")
        """
        response = self._client.get(f"/agents/{agent_id}")
        return Agent.model_validate(response.json())

    def search(
        self,
        *,
        query: str,
        category: Optional[str] = None,
        min_trust_score: Optional[int] = None,
        tags: Optional[List[str]] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> PaginatedResponse[AgentSearchResult]:
        """Search for agents on the exchange.

        Args:
            query: Search query string.
            category: Filter by category.
            min_trust_score: Minimum trust score (0-1000).
            tags: Filter by tags.
            page: Page number (1-indexed).
            per_page: Number of results per page.

        Returns:
            A paginated list of search results.

        Example::

            results = client.agents.search(
                query="financial analysis",
                category="business",
                min_trust_score=700,
            )
            for result in results.data:
                print(f"{result.agent.name} — {result.agent.trust_score}/1000")
        """
        params = build_query_params(
            page=page,
            per_page=per_page,
            query=query,
            category=category,
            min_trust_score=min_trust_score,
            tags=",".join(tags) if tags else None,
        )
        response = self._client.get("/agents/search", params=params)
        return PaginatedResponse[AgentSearchResult].model_validate(response.json())


class AsyncAgents:
    """Async interface for the Agents API.

    Example::

        agents = await async_client.agents.search(query="financial analysis")
        for agent in agents.data:
            print(f"{agent.name} — {agent.trust_score}/1000")
    """

    def __init__(self, client: httpx.AsyncClient) -> None:
        self._client = client

    async def list(
        self,
        *,
        category: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> PaginatedResponse[Agent]:
        """List agents on the exchange.

        Args:
            category: Filter by category.
            page: Page number (1-indexed).
            per_page: Number of results per page.

        Returns:
            A paginated list of agents.

        Example::

            agents = await async_client.agents.list(category="business")
            for agent in agents.data:
                print(agent.name)
        """
        params = build_query_params(page=page, per_page=per_page, category=category)
        response = await self._client.get("/agents", params=params)
        return PaginatedResponse[Agent].model_validate(response.json())

    async def get(self, agent_id: str) -> Agent:
        """Get an agent by ID.

        Args:
            agent_id: The agent identifier (e.g., ``"agt_abc123"``).

        Returns:
            The agent object.

        Example::

            agent = await async_client.agents.get("agt_abc123")
            print(f"{agent.name} by {agent.creator}")
        """
        response = await self._client.get(f"/agents/{agent_id}")
        return Agent.model_validate(response.json())

    async def search(
        self,
        *,
        query: str,
        category: Optional[str] = None,
        min_trust_score: Optional[int] = None,
        tags: Optional[List[str]] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> PaginatedResponse[AgentSearchResult]:
        """Search for agents on the exchange.

        Args:
            query: Search query string.
            category: Filter by category.
            min_trust_score: Minimum trust score (0-1000).
            tags: Filter by tags.
            page: Page number (1-indexed).
            per_page: Number of results per page.

        Returns:
            A paginated list of search results.

        Example::

            results = await async_client.agents.search(
                query="financial analysis",
                min_trust_score=700,
            )
            for result in results.data:
                print(f"{result.agent.name} — {result.agent.trust_score}/1000")
        """
        params = build_query_params(
            page=page,
            per_page=per_page,
            query=query,
            category=category,
            min_trust_score=min_trust_score,
            tags=",".join(tags) if tags else None,
        )
        response = await self._client.get("/agents/search", params=params)
        return PaginatedResponse[AgentSearchResult].model_validate(response.json())
