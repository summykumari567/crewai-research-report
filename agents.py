from crewai import Agent
from tools import search_tool, code_tool

researcher = Agent(
    role="Senior Researcher",
    goal="Find comprehensive information",
    tools=[search_tool],
    verbose=True
)

analyst = Agent(
    role="Data Analyst",
    goal="Analyze and visualize data",
    tools=[code_tool]
)

writer = Agent(
    role="Content Writer",
    goal="Write compelling reports"
)