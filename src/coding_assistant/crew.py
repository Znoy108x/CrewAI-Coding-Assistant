from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class CodingAssistant():
    """CodingAssistant crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def coder(self) -> Agent:
        return Agent(
            config=self.agents_config['coder'],
            verbose=False,
            allow_code_execution=True,
            code_execution_mode="safe", 
            max_execution_time=30, 
            max_retry_limit=3 
        )

    @agent
    def code_documentor(self) -> Agent:
        return Agent(
            config=self.agents_config['code_documentor'], 
            verbose=False
        )

    @task
    def code_generation_task(self) -> Task:
        return Task(
            config=self.tasks_config['code_generation_task'], 
            output_file='./output/code.py'
        )

    @task
    def documentation_task(self) -> Task:
        return Task(
            config=self.tasks_config['documentation_task'], 
            output_file='./output/documentation.md'
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
