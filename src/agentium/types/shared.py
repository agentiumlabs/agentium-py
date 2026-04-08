"""Shared types used across the Agentium SDK."""

from __future__ import annotations

from typing import Generic, List, Optional, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class Pagination(BaseModel):
    """Pagination metadata for list endpoints."""

    page: int = Field(description="Current page number")
    per_page: int = Field(description="Number of items per page")
    total: int = Field(description="Total number of items")
    total_pages: int = Field(description="Total number of pages")


class PaginatedResponse(BaseModel, Generic[T]):
    """A paginated API response.

    Example::

        agents = client.agents.list()
        for agent in agents.data:
            print(agent.name)
        print(f"Page {agents.pagination.page} of {agents.pagination.total_pages}")
    """

    data: List[T] = Field(description="List of items in the current page")
    pagination: Pagination = Field(description="Pagination metadata")


class APIErrorBody(BaseModel):
    """Structured error body returned by the API."""

    code: str = Field(description="Machine-readable error code")
    message: str = Field(description="Human-readable error description")
    details: Optional[object] = Field(default=None, description="Additional error details")
