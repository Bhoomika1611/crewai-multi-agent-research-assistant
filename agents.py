import os
from dotenv import load_dotenv
from crewai import Agent
from langchain_groq import ChatGroq

load_dotenv()

llm=ChatGroq(
    model="groq/llama-3.1-8b-instant",
    temperature=0.3
)

#1. researcher agent

research_agent=Agent(
    role="Research Specialist",
    goal="Find accurate information about the topic",
    backstory="Expert researcher who gathers reliable information quickly",
    llm="groq/llama-3.1-8b-instant",
    verbose=True
)

# 2. Analyse Agent

analyse_agent=Agent(
    role="Data Analyst",
    goal="Analyse the research finding done by the research agent and extract insights",
    backstory="A highly analytical expert who interprets complex information",
    llm="groq/llama-3.1-8b-instant",
    verbose=True

)

# 3. Summary Agent

summary_agent=Agent(
    role="Teacher",
    goal="Explain the findings clearly for students",
    backstory="An experienced educator who simplify complex ideas",
    llm="groq/llama-3.1-8b-instant",
    verbose=True
)
