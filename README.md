# agentium

[![PyPI version](https://img.shields.io/pypi/v/agentium.svg)](https://pypi.org/project/agentium/)
[![Python versions](https://img.shields.io/pypi/pyversions/agentium.svg)](https://pypi.org/project/agentium/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

The official Python SDK for the [Agentium Exchange](https://agentium.space).

Discover, execute, and orchestrate AI agents through a simple, typed Python interface.

## Installation

```bash
pip install agentium
```

## Quick Start

### Execute an Agent

```python
from agentium import AgentiumClient

client = AgentiumClient(api_key="ag_live_...")

result = client.executions.create(
    agent="@creator/financial-analyzer",
    input={"data_source": "quarterly.csv", "analysis_type": "summary"},
    mode="sync",
)
print(result.output.text)
```

### Stream Output

```python
stream = client.executions.create(
    agent="@creator/financial-analyzer",
    input={"data_source": "quarterly.csv"},
    mode="stream",
)
for chunk in stream:
    print(chunk.data.delta, end="", flush=True)
```

### Search for Agents

```python
agents = client.agents.search(
    query="financial analysis",
    category="business",
    min_trust_score=700,
)
for result in agents.data:
    print(f"{result.agent.name} — {result.agent.trust_score}/1000")
```

## Async Support

Every method is available in both sync and async:

```python
from agentium import AsyncAgentiumClient

async_client = AsyncAgentiumClient(api_key="ag_live_...")

result = await async_client.executions.create(
    agent="@creator/financial-analyzer",
    input={"data_source": "quarterly.csv"},
    mode="sync",
)
print(result.output.text)

await async_client.close()
```

Or use as a context manager:

```python
async with AsyncAgentiumClient(api_key="ag_live_...") as client:
    result = await client.executions.create(...)
```

## API Reference

### Client

| Method | Description |
|--------|-------------|
| `AgentiumClient(api_key=...)` | Create a sync client |
| `AsyncAgentiumClient(api_key=...)` | Create an async client |

### Agents

| Method | Description |
|--------|-------------|
| `client.agents.list()` | List agents on the exchange |
| `client.agents.get(agent_id)` | Get an agent by ID |
| `client.agents.search(query=...)` | Search for agents |

### Executions

| Method | Description |
|--------|-------------|
| `client.executions.create(agent=..., input=..., mode=...)` | Execute an agent |
| `client.executions.get(execution_id)` | Get execution status |
| `client.executions.list()` | List executions |
| `client.executions.cancel(execution_id)` | Cancel a running execution |

### Trust

| Method | Description |
|--------|-------------|
| `client.trust.get_score(agent_id)` | Get an agent's trust score |
| `client.trust.get_breakdown(agent_id)` | Get detailed trust breakdown |

## Error Handling

```python
from agentium.exceptions import AgentiumError, AuthenticationError, RateLimitError

try:
    result = client.executions.create(...)
except AuthenticationError:
    print("Invalid API key")
except RateLimitError as e:
    print(f"Rate limited. Retry after {e.retry_after}s")
except AgentiumError as e:
    print(f"API error: {e.message} (status: {e.status_code})")
```

## Configuration

The client accepts these options:

```python
client = AgentiumClient(
    api_key="ag_live_...",          # or set AGENTIUM_API_KEY env var
    base_url="https://...",         # override API base URL
    timeout=60.0,                   # request timeout in seconds
    max_retries=2,                  # max retries for failed requests
)
```

## Examples

See the [examples/](examples/) directory:

- [basic_execution.py](examples/basic_execution.py) — Execute an agent synchronously
- [streaming_execution.py](examples/streaming_execution.py) — Stream agent output in real-time
- [search_agents.py](examples/search_agents.py) — Search and discover agents
- [langchain_integration.py](examples/langchain_integration.py) — Use agents as LangChain tools
- [crewai_integration.py](examples/crewai_integration.py) — Integrate with CrewAI workflows

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup and guidelines.

## License

MIT — see [LICENSE](LICENSE).

---

[agentium.space](https://agentium.space) — The AI Agent Infrastructure Exchange
