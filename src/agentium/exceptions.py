"""Exceptions for the Agentium SDK."""

from __future__ import annotations

from typing import Optional


class AgentiumError(Exception):
    """Base exception for all Agentium SDK errors.

    Example::

        from agentium.exceptions import AgentiumError

        try:
            result = client.executions.create(...)
        except AgentiumError as e:
            print(f"API error: {e.message} (status: {e.status_code})")
    """

    message: str
    status_code: Optional[int]
    body: Optional[object]

    def __init__(
        self,
        message: str,
        *,
        status_code: Optional[int] = None,
        body: Optional[object] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.body = body

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(message={self.message!r}, status_code={self.status_code})"


class AuthenticationError(AgentiumError):
    """Raised when the API key is invalid or missing (HTTP 401).

    Example::

        from agentium.exceptions import AuthenticationError

        try:
            client = AgentiumClient(api_key="invalid")
            client.agents.list()
        except AuthenticationError:
            print("Invalid API key")
    """

    def __init__(self, message: str = "Invalid or missing API key", **kwargs: object) -> None:
        super().__init__(message, status_code=401, **kwargs)  # type: ignore[arg-type]


class PermissionError(AgentiumError):
    """Raised when the API key lacks permission for the requested action (HTTP 403)."""

    def __init__(
        self, message: str = "Insufficient permissions", **kwargs: object
    ) -> None:
        super().__init__(message, status_code=403, **kwargs)  # type: ignore[arg-type]


class NotFoundError(AgentiumError):
    """Raised when the requested resource does not exist (HTTP 404)."""

    def __init__(self, message: str = "Resource not found", **kwargs: object) -> None:
        super().__init__(message, status_code=404, **kwargs)  # type: ignore[arg-type]


class RateLimitError(AgentiumError):
    """Raised when the API rate limit is exceeded (HTTP 429).

    Example::

        from agentium.exceptions import RateLimitError

        try:
            result = client.executions.create(...)
        except RateLimitError as e:
            print(f"Rate limited. Retry after {e.retry_after}s")
    """

    retry_after: Optional[float]

    def __init__(
        self,
        message: str = "Rate limit exceeded",
        *,
        retry_after: Optional[float] = None,
        **kwargs: object,
    ) -> None:
        super().__init__(message, status_code=429, **kwargs)  # type: ignore[arg-type]
        self.retry_after = retry_after


class APIConnectionError(AgentiumError):
    """Raised when the SDK cannot connect to the Agentium API."""

    def __init__(self, message: str = "Failed to connect to the Agentium API") -> None:
        super().__init__(message, status_code=None)


class APITimeoutError(APIConnectionError):
    """Raised when a request to the Agentium API times out."""

    def __init__(self, message: str = "Request timed out") -> None:
        super().__init__(message)


class InternalServerError(AgentiumError):
    """Raised when the API returns a 5xx status code."""

    def __init__(self, message: str = "Internal server error", **kwargs: object) -> None:
        super().__init__(message, status_code=500, **kwargs)  # type: ignore[arg-type]
