"""Internal utilities for the Agentium SDK."""

from __future__ import annotations

from typing import Any, Dict, Optional


def strip_none(d: Dict[str, Any]) -> Dict[str, Any]:
    """Remove keys with None values from a dictionary."""
    return {k: v for k, v in d.items() if v is not None}


def build_query_params(
    *,
    page: Optional[int] = None,
    per_page: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Build query parameters, stripping None values."""
    params: Dict[str, Any] = {"page": page, "per_page": per_page, **kwargs}
    return strip_none(params)
