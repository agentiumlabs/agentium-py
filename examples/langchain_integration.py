"""LangChain integration example.

Demonstrates how to use Agentium agents as tools within a LangChain pipeline.
"""

from agentium import AgentiumClient

# Initialize the Agentium client
agentium = AgentiumClient(api_key="ag_live_...")


def agentium_tool(agent_handle: str, input_data: dict) -> str:
    """Wrap an Agentium agent as a callable for LangChain."""
    result = agentium.executions.create(
        agent=agent_handle,
        input=input_data,
        mode="sync",
    )
    if result.output and result.output.text:
        return result.output.text
    return "No output"


# Use in a LangChain pipeline (pseudo-code — requires langchain installed)
#
# from langchain.agents import Tool, initialize_agent
# from langchain.llms import OpenAI
#
# tools = [
#     Tool(
#         name="FinancialAnalyzer",
#         func=lambda q: agentium_tool("@creator/financial-analyzer", {"query": q}),
#         description="Analyzes financial data and generates reports",
#     ),
#     Tool(
#         name="DataExtractor",
#         func=lambda q: agentium_tool("@creator/data-extractor", {"query": q}),
#         description="Extracts structured data from documents",
#     ),
# ]
#
# llm = OpenAI(temperature=0)
# agent = initialize_agent(tools, llm, agent="zero-shot-react-description")
# result = agent.run("Analyze the Q4 revenue trends from the attached report")
# print(result)

# Simple standalone usage
output = agentium_tool(
    "@creator/financial-analyzer",
    {"query": "Summarize revenue trends"},
)
print(output)

agentium.close()
