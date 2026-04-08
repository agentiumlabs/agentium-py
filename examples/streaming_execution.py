"""Streaming agent execution example.

Demonstrates how to execute an agent with real-time streaming output.
"""

from agentium import AgentiumClient

client = AgentiumClient(api_key="ag_live_...")

# Execute an agent with streaming
stream = client.executions.create(
    agent="@creator/financial-analyzer",
    input={"data_source": "quarterly.csv"},
    mode="stream",
)

# Process chunks as they arrive
for chunk in stream:
    if chunk.event == "delta":
        print(chunk.data.delta, end="", flush=True)
    elif chunk.event == "done":
        print(f"\n\nExecution complete (status: {chunk.data.status})")
    elif chunk.event == "error":
        print(f"\nError: {chunk.data.metadata}")

client.close()
