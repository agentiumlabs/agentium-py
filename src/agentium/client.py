"""Sync client for the Agentium Exchange API."""

from __future__ import annotations

import os
from typing import Optional

import httpx

from agentium._constants import API_BASE_URL, DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT, USER_AGENT
from agentium.exceptions import (
    AgentiumError,
    AuthenticationError,
    InternalServerError,
    NotFoundError,
    PermissionError,
    RateLimitError,
)
from agentium.resources.agents import Agents
from agentium.resources.executions import Executions
from agentium.resources.trust import Trust


class AgentiumClient:
    """Sync client for the Agentium Exchange API.

    Example::

        from agentium import AgentiumClient

        client = AgentiumClient(api_key="ag_live_...")

        # Execute an agent
        result = client.executions.create(
            agent="@creator/financial-analyzer",
            input={"data_source": "quarterly.csv", "analysis_type": "summary"},
            mode="sync",
        )
        print(result.output.report)

        # Search for agents
        agents = client.agents.search(
            query="financial analysis",
            category="business",
            min_trust_score=700,
        )
        for agent in agents.data:
            print(f"{agent.name} — {agent.trust_score}/1000")

        client.close()
    """

    agents: Agents
    executions: Executions
    trust: Trust

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
        http_client: Optional[httpx.Client] = None,
    ) -> None:
        """Initialize the Agentium client.

        Args:
            api_key: API key for authentication. Defaults to the
                ``AGENTIUM_API_KEY`` environment variable.
            base_url: Override the default API base URL.
            timeout: Request timeout in seconds (default 60).
            max_retries: Maximum number of retries for failed requests (default 2).
            http_client: An existing ``httpx.Client`` to use.
        """
        self.api_key = api_key or os.environ.get("AGENTIUM_API_KEY", "")
        if not self.api_key:
            raise AuthenticationError(
                "No API key provided. Pass api_key or set the AGENTIUM_API_KEY "
                "environment variable."
            )

        self._base_url = base_url or API_BASE_URL
        self._timeout = timeout or DEFAULT_TIMEOUT
        self._max_retries = max_retries if max_retries is not None else DEFAULT_MAX_RETRIES

        if http_client is not None:
            self._client = http_client
            self._should_close = False
        else:
            self._client = httpx.Client(
                base_url=self._base_url,
                timeout=self._timeout,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "User-Agent": USER_AGENT,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                event_hooks={"response": [self._check_response]},
            )
            self._should_close = True

        self.agents = Agents(self._client)
        self.executions = Executions(self._client)
        self.trust = Trust(self._client)

    @staticmethod
    def _check_response(response: httpx.Response) -> None:
        """Raise appropriate exceptions for error status codes."""
        if response.is_success:
            return

        try:
            body = response.json()
            message = body.get("message", response.reason_phrase)
        except Exception:
            body = None
            message = response.reason_phrase or "Unknown error"

        status = response.status_code
        if status == 401:
            raise AuthenticationError(message, body=body)
        elif status == 403:
            raise PermissionError(message, body=body)
        elif status == 404:
            raise NotFoundError(message, body=body)
        elif status == 429:
            retry_after = response.headers.get("Retry-After")
            raise RateLimitError(
                message,
                retry_after=float(retry_after) if retry_after else None,
                body=body,
            )
        elif status >= 500:
            raise InternalServerError(message, body=body)
        else:
            raise AgentiumError(message, status_code=status, body=body)

    def close(self) -> None:
        """Close the underlying HTTP client."""
        if self._should_close:
            self._client.close()

    def __enter__(self) -> AgentiumClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
