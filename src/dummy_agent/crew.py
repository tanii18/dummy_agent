from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class DummyAgent():
    """ Swappay DummyAgent crew"""

    agents: List[BaseAgent]
    tasks: List[Task]




    @agent
    def supporter_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['supporter_agent'], 
            verbose=True
        )

    @agent
    def policy_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['policy_agent'], 
            verbose=True
        )
    

    @agent
    def operations_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['operations_agent'], 
            verbose=True
        )
    



    @task
    def faq_task(self) -> Task:
        return Task(
            config=self.tasks_config['faq_task'], 
        )

    @task
    def validate_coupon_task(self) -> Task:
        return Task(
            config=self.tasks_config['validate_coupon_task'],
            output_file='report.md'
        )
    

    @task
    def redeem_coupon_task(self) -> Task:
        return Task(
            config=self.tasks_config['redeem_coupon_task'],
        )

    @task
    def exchange_coupon_task(self) -> Task:
        return Task(
            config=self.tasks_config['exchange_coupon_task'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the swappay DummyAgent crew"""
       

        return Crew(
            agents=self.agents, 
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            
        )
