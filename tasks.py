from crewai import Task
from agents import researcher, analyst, writer

def get_tasks(topic):

    research_task = Task(
        description=f"Research {topic}",
        agent=researcher,
        expected_output="Detailed research notes"
    )

    analysis_task = Task(
        description="Analyze the research data",
        agent=analyst,
        expected_output="Data analysis with charts"
    )

    writing_task = Task(
        description="Write final report",
        agent=writer,
        expected_output="Markdown report",
        output_file="report.md"
    )

    return [research_task, analysis_task, writing_task]