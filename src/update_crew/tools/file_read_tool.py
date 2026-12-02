import os
from typing import Any, Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from ..command_logger import CommandLogger

class FileReadToolSchema(BaseModel):
    """Input for FileReadTool."""
    repository_root: str = Field(..., description="Mandatory repository root directory")
    file_path: str = Field(..., description="Path to the file to read, relative to repository root")


class FileReadTool(BaseTool):
    name: str = "Read file contents"
    description: str = (
        "A tool that can be used to read the contents of a file within a repository root."
    )
    args_schema: Type[BaseModel] = FileReadToolSchema

    def _run(
        self,
        repository_root: str,
        file_path: str,
    ) -> Any:
        # Normalize paths
        if repository_root[-1] == "/":
            repository_root = repository_root[:-1]
        
        # Construct absolute file path
        absolute_path = os.path.join(repository_root, file_path.lstrip(os.path.sep))
        command_str = f"read file {file_path}"
        
        # Check if file exists
        if not os.path.exists(absolute_path):
            error_msg = f"Error: File not found at path: {absolute_path}"
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="failure",
                output=error_msg
            )
            return error_msg
            
        # Check if path is a file
        if not os.path.isfile(absolute_path):
            error_msg = f"Error: Path is not a file: {absolute_path}"
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="failure",
                output=error_msg
            )
            return error_msg
            
        # Prevent reading .env files
        if os.path.basename(file_path).startswith('.env'):
            error_msg = "Error: Reading .env files is forbidden for security reasons"
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="failure",
                output=error_msg
            )
            return error_msg
            
        try:
            with open(absolute_path, "r", encoding='utf-8') as file:
                content = file.read()
                CommandLogger().log_command(
                    tool_name=self.name,
                    command=command_str,
                    status="success",
                    output=f"File read successfully: {file_path}"
                )
                return content
        except Exception as e:
            error_msg = f"Error reading file: {str(e)}"
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="error",
                output=error_msg
            )
            return error_msg 
