from crewai import Agent, Task, Crew, Process
from crewai.project import CrewBase, agent, task, crew

from helloworld.tools.custom_tool import DBInsertTool


@CrewBase
class HelloWorld:
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def assistant_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["assistant_agent"],
            verbose=True
        )

    @agent
    def db_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["db_agent"],
            tools=[DBInsertTool()],
            verbose=True
        )

    @task
    def analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config["analysis_task"]
        )

    @task
    def db_insert_task(self) -> Task:
        return Task(
            config=self.tasks_config["dbinsert_task"]
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )