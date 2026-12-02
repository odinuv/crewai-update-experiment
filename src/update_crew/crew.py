from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

# from crewai_tools import (
#     #DirectoryReadTool,
#     #FileReadTool,
#     #WebsiteSearchTool
# )

from update_crew.tools.manage_dependencies_tool import ManageDependenciesTool
from update_crew.tools.static_analysis_tool import StaticAnalysisTool
from update_crew.tools.directory_listing_tool import DirectoryListingTool
from update_crew.tools.file_read_tool import FileReadTool

dir_tool = DirectoryListingTool()
file_tool = FileReadTool()

manage_dependencies_tool = ManageDependenciesTool()
static_analysis_tool = StaticAnalysisTool()
#web_rag_tool = WebsiteSearchTool()

@CrewBase
class UpdateCrew():
    """UpdateCrew crew"""

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def repository_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config['repository_analyzer'],
            verbose=True,
            tools=[
                dir_tool,
                file_tool,
            ]
        )

    @agent
    def static_analysis_tool_runner(self) -> Agent:
        return Agent(
            config=self.agents_config['static_analysis_tool_runner'],
            verbose=True,
            tools=[
                static_analysis_tool,
            ]
        )

    @agent
    def dependency_manager(self) -> Agent:
        return Agent(
            config=self.agents_config['dependency_manager'],
            verbose=True,
            tools=[
                manage_dependencies_tool,
            ]
        )

    @agent
    def tester(self) -> Agent:
        return Agent(
            config=self.agents_config['tester'],
            verbose=True,
            tools=[
                dir_tool,
                file_tool,
                manage_dependencies_tool,
            ]
        )

    @agent
    def code_fixer(self) -> Agent:
        return Agent(
            config=self.agents_config['code_fixer'],
            verbose=True,
            tools=[
                static_analysis_tool,
                file_tool,
            ]
        )


    @agent
    def trouble_shooter(self) -> Agent:
        return Agent(
            config=self.agents_config['trouble_shooter'],
            verbose=True,
        )


    @task
    def determine_service_task(self) -> Task:
        return Task(
            config=self.tasks_config['determine_service_task'],
        )

    @task
    def ensure_dependencies_task(self) -> Task:
        return Task(
            config=self.tasks_config['ensure_dependencies_task'],
        )

    @task
    def static_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['static_analysis_task'],
        )


    @task
    def update_phpunit_task(self) -> Task:
        return Task(
            config=self.tasks_config['update_phpunit_task'],
        )

    @task       
    def static_analysis_phpunit_task(self) -> Task:
        return Task(
            config=self.tasks_config['static_analysis_phpunit_task'],
        )

    @task
    def fix_code_issues_phpunit_task(self) -> Task:
        return Task(
            config=self.tasks_config['fix_code_issues_phpunit_task'],
        )
        

    @task
    def update_symfony_task(self) -> Task:
        return Task(
            config=self.tasks_config['update_symfony_task'],
        )

    @task
    def static_analysis_symfony_task(self) -> Task:
        return Task(
            config=self.tasks_config['static_analysis_symfony_task'],
        )

    @task
    def fix_code_issues_symfony_task(self) -> Task:
        return Task(
            config=self.tasks_config['fix_code_issues_symfony_task'],
        )


    @task
    def update_dependencies_task(self) -> Task:
        return Task(
            config=self.tasks_config['update_dependencies_task'],
        )

    @task
    def static_analysis_dependencies_task(self) -> Task:
        return Task(
            config=self.tasks_config['static_analysis_dependencies_task'],
        )

    @task
    def fix_code_issues_dependencies_task(self) -> Task:
        return Task(
            config=self.tasks_config['fix_code_issues_dependencies_task'],
        )


    @task
    def report_static_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['report_static_analysis_task'],
            output_file='report_static_analysis.md'
        )

    @task
    def report_dependency_management_task(self) -> Task:
        return Task(
            config=self.tasks_config['report_dependency_management_task'],
            output_file='report_dependency_management.md'
        )


    @crew
    def crew(self) -> Crew:
        """Creates the UpdateCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            planning=True,
            verbose=True,
            memory=True,    
            output_log_file="log.txt",
            planning_llm="gpt-4o"
        )
