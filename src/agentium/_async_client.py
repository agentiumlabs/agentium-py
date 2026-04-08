"""Async client for the Agentium Exchange API."""

from __future__ import annotations

import os
from typing import Optional

import httpx

from agentium._constants import API_BASE_URL, DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT, USER_AGENT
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
from agentium.resources.agents import AsyncAgents
from agentium.resources.executions import AsyncExecutions
from agentium.resources.trust import AsyncTrust


class AsyncAgentiumClient:
    """Async client for the Agentium Exchange API.

    Example::

        import asyncio
        from agentium import AsyncAgentiumClient

        async def main():
            client = AsyncAgentiumClient(api_key="ag_live_...")

            result = await client.executions.create(
                agent="@creator/financial-analyzer",
                input={"data_source": "quarterly.csv"},
                mode="sync",
            )
            print(result.output.text)

            await client.close()

        asyncio.run(main())
    """

    agents: AsyncAgents
    executions: AsyncExecutions
    trust: AsyncTrust

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
        http_client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        """Initialize the async Agentium client.

        Args:
            api_key: API key for authentication. Defaults to the
                ``AGENTIUM_API_KEY`` environment variable.
            base_url: Override the default API base URL.
            timeout: Request timeout in seconds (default 60).
            max_retries: Maximum number of retries for failed requests (default 2).
            http_client: An existing ``httpx.AsyncClient`` to use.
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
            self._client = httpx.AsyncClient(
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

        self.agents = AsyncAgents(self._client)
        self.executions = AsyncExecutions(self._client)
        self.trust = AsyncTrust(self._client)

    @staticmethod
    async def _check_response(response: httpx.Response) -> None:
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

    async def close(self) -> None:
        """Close the underlying HTTP client."""
        if self._should_close:
            await self._client.aclose()

    async def __aenter__(self) -> AsyncAgentiumClient:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()
