from crewai.tools import BaseTool
from typing import Type, Literal
from pydantic import BaseModel, Field
import subprocess
from ..command_logger import CommandLogger

class StaticAnalysisToolInput(BaseModel):
    """Input schema for StaticAnalysisTool."""
    repository_root: str = Field(..., description="Path to the repository root directory")
    service_name: str = Field(..., description="Name of the Docker Compose service to run the PHP Composer script in")
    script: Literal["phpcs", "phpstan", "phpcbf"] = Field(..., description="PHP Composer script to run (phpcs, or phpstan, or phpcbf), usually no parameters are needed")

class StaticAnalysisTool(BaseTool):
    name: str = "Static Analysis Tool"
    description: str = (
        "Runs a static analysis command in a specified docker compose service."
    )
    args_schema: Type[BaseModel] = StaticAnalysisToolInput

    def _run(self, service_name: str, script: str, repository_root: str) -> str:
        try:
            # Split the command into parts for subprocess
            command_parts = script.split()
            
            # Construct the full docker compose command
            full_command = ["docker", "compose", "run", "--rm", service_name, "composer", *command_parts]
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
                output=f"exit code: {result.returncode}\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}"
            )
            
            return f"exit code: {result.returncode}\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        except subprocess.CalledProcessError as e:
            # Log the failed command execution
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="failure",
                output=f"Error running command: {e.stderr}"
            )
            return f"Error running command: {e.stderr}"
        except Exception as e:
            # Log the unexpected error
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="error",
                output=f"Unexpected error: {str(e)}"
            )
            return f"Unexpected error: {str(e)}"
