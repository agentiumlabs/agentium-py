"""Basic agent execution example.

Demonstrates how to execute an agent synchronously and inspect the result.
"""

from agentium import AgentiumClient

client = AgentiumClient(api_key="ag_live_...")

# Execute an agent synchronously
result = client.executions.create(
    agent="@creator/financial-analyzer",
    input={"data_source": "quarterly.csv", "analysis_type": "summary"},
    mode="sync",
)

# Inspect the result
print(f"Execution ID: {result.id}")
print(f"Status: {result.status}")

if result.output:
    print(f"Output: {result.output.text}")

if result.usage:
    print(f"Duration: {result.usage.duration_ms}ms")
    print(f"Cost: ${result.usage.cost_usd}")

client.close()
