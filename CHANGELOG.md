# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-01-01

### Added

- Initial release of the Agentium Python SDK
- `AgentiumClient` and `AsyncAgentiumClient` with full sync/async support
- Agents resource: `list()`, `get()`, `search()`
- Executions resource: `create()`, `get()`, `list()`, `cancel()`
- Trust resource: `get_score()`, `get_breakdown()`
- SSE streaming support for real-time execution output
- Pydantic v2 models for all request and response types
- Comprehensive error handling with typed exceptions
- Examples for basic usage, streaming, search, LangChain, and CrewAI integration
