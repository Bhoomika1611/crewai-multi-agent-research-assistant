# Building the AI team

from crewai import Crew
from agents import research_agent,analyse_agent,summary_agent
from tasks import research_task,analyse_task,summary_task

crew = Crew(
    agents=[
        research_agent,
        analyse_agent,
        summary_agent
    ],
    tasks=[
        research_task,
        analyse_task,
        summary_task
    ],
    verbose=True
    
)