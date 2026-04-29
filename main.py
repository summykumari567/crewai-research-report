from crewai import Crew, Process
from tasks import get_tasks
from agents import researcher, analyst, writer

topic = "AI in Healthcare"

tasks = get_tasks(topic)

crew = Crew(
    agents=[researcher, analyst, writer],
    tasks=tasks,
    process=Process.sequential
)

result = crew.kickoff()

print("\nFinal Output:\n")
print(result)