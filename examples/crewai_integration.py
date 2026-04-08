"""CrewAI integration example.

Demonstrates how to use Agentium agents within a CrewAI workflow.
"""

from agentium import AgentiumClient

# Initialize the Agentium client
agentium = AgentiumClient(api_key="ag_live_...")


def run_agentium_agent(agent_handle: str, input_data: dict) -> str:
    """Execute an Agentium agent and return the text result."""
    result = agentium.executions.create(
        agent=agent_handle,
        input=input_data,
        mode="sync",
    )
    if result.output and result.output.text:
        return result.output.text
    return "No output"


# Use in a CrewAI workflow (pseudo-code — requires crewai installed)
#
# from crewai import Agent, Task, Crew
#
# researcher = Agent(
#     role="Financial Researcher",
#     goal="Research and analyze financial data",
#     backstory="Expert financial analyst with access to Agentium agents",
#     tools=[
#         lambda q: run_agentium_agent("@creator/financial-analyzer", {"query": q}),
#     ],
# )
#
# task = Task(
#     description="Analyze Q4 2024 revenue data and identify trends",
#     agent=researcher,
# )
#
# crew = Crew(agents=[researcher], tasks=[task])
# result = crew.kickoff()
# print(result)

# Simple standalone usage
output = run_agentium_agent(
    "@creator/financial-analyzer",
    {"data_source": "quarterly.csv", "analysis_type": "summary"},
)
print(output)

agentium.close()
