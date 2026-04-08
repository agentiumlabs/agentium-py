"""Agent search and discovery example.

Demonstrates how to search for agents and inspect trust scores.
"""

from agentium import AgentiumClient

client = AgentiumClient(api_key="ag_live_...")

# Search for agents
results = client.agents.search(
    query="financial analysis",
    category="business",
    min_trust_score=700,
)

print(f"Found {results.pagination.total} agents:\n")
for result in results.data:
    agent = result.agent
    print(f"  {agent.handle}")
    print(f"    {agent.description}")
    print(f"    Trust: {agent.trust_score}/1000 | Category: {agent.category}")
    print(f"    Tags: {', '.join(agent.tags)}")
    print()

# Get detailed trust breakdown for the top result
if results.data:
    top_agent = results.data[0].agent
    breakdown = client.trust.get_breakdown(top_agent.id)
    print(f"Trust breakdown for {top_agent.handle}:")
    print(f"  Quality:      {breakdown.quality}/1000")
    print(f"  Safety:       {breakdown.safety}/1000")
    print(f"  Reliability:  {breakdown.reliability}/1000")
    print(f"  Transparency: {breakdown.transparency}/1000")

client.close()
