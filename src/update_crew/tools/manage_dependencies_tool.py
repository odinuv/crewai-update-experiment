from crewai.tools import BaseTool
from typing import Type, Literal
from pydantic import BaseModel, Field
import subprocess
import os
from ..command_logger import CommandLogger

class ManageDependenciesToolInput(BaseModel):
    """Input schema for ManageDependenciesTool."""
    repository_root: str = Field(..., description="Path to the repository root directory")
    service_name: str = Field(..., description="Name of the Docker Compose service to run the command in")
    command: str = Field(..., description="Full composer command to run, e.g. 'composer install --dev fooBar' or 'composer update'")

class ManageDependenciesTool(BaseTool):
    name: str = "Composer Dependency Manager"
    description: str = (
        "Manages composer dependencies in a specified docker compose service."
    )
    args_schema: Type[BaseModel] = ManageDependenciesToolInput

    def _run(self, service_name: str, command: str, repository_root: str) -> str:
        try:
            # Split the command into parts for subprocess
            command_parts = command.split()
            # Construct the full docker compose command
            full_command = ["docker", "compose", "run", "--rm", service_name, *command_parts]
            command_str = ' '.join(full_command)
            
            # Log the command to be executed
            print(f"Executing command: {command_str}")
            
            # Run the command using docker compose in repository root
            result = subprocess.run(
                full_command,
                capture_output=True,
                text=True,
                check=True,
                cwd=repository_root
            )
            
            # Log the successful command execution
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="success",
                output=f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
            )
            
            return f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        except subprocess.CalledProcessError as e:
            # Log the failed command execution
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="failure",
                output=f"Error running command: {e.stderr}"
            )
            print(f"Command failed with error: {e.stderr}")
            return f"Error running command: {e.stderr}"
        except Exception as e:
            # Log the unexpected error
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="error",
                output=f"Unexpected error: {str(e)}"
            )
            print(f"Unexpected error: {str(e)}")
            return f"Unexpected error: {str(e)}"
