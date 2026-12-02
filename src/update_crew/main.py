#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from update_crew.crew import UpdateCrew
from update_crew.command_logger import CommandLogger

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'library': 'input-mapping',
        'repository_root': '/path/to/your/repository/root/',
        'path': '{library}/',
        'service_name': '{library}-service',
        'php_version': '8.3',
    }
    
    try:
        crew_output = UpdateCrew().crew().kickoff(inputs=inputs)

        # Print the type of tasks_output and its content
        if crew_output.tasks_output:
            print(f"Type of tasks_output: {type(crew_output.tasks_output)}")
            print(f"Value of tasks_output: {crew_output.tasks_output}")

        print(CommandLogger().dump_commands())

    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs"
    }
    try:
        UpdateCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        UpdateCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }
    try:
        UpdateCrew().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
