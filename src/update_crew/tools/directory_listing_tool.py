import os
from typing import Any, Type
import fnmatch

from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from ..command_logger import CommandLogger

class DirectoryListingToolSchema(BaseModel):
    """Input for DirectoryListingTool."""
    repository_root: str = Field(..., description="Mandatory repository root directory to list directories and files")
    list_filter: str = Field(..., description="Glob pattern to filter directories and files (e.g. 'src/*' or '*.py')")


class DirectoryListingTool(BaseTool):
    name: str = "List directories and files in repository"
    description: str = (
        "A tool that can be used to list all directories and files within a repository root."
    )
    args_schema: Type[BaseModel] = DirectoryListingToolSchema

    def _run(
        self,
        repository_root: str,
        list_filter: str,
    ) -> Any:
        if repository_root[-1] == "/":
            repository_root = repository_root[:-1]
        
        command_str = f"list files in {repository_root} with filter {list_filter}"
        
        try:
            # Get all directories and files within the repository root
            items_list = []
            for path, dirs, files in os.walk(repository_root):
                # Add directories
                for dirname in dirs:
                    full_path = f"{repository_root}/{(os.path.join(path, dirname).replace(repository_root, '').lstrip(os.path.sep))}"
                    items_list.append(full_path)
                
                # Add files
                for filename in files:
                    full_path = f"{repository_root}/{(os.path.join(path, filename).replace(repository_root, '').lstrip(os.path.sep))}"
                    items_list.append(full_path)
            
            # Remove duplicates and sort
            items_list = sorted(list(set(items_list)))
            
            # Apply filter
            items_list = [item for item in items_list if fnmatch.fnmatch(item, list_filter)]
            
            if len(items_list) > 300:
                error_msg = "Error: Too many items found (more than 300). Please use a more specific filter to narrow down the results."
                CommandLogger().log_command(
                    tool_name=self.name,
                    command=command_str,
                    status="failure",
                    output=error_msg
                )
                return error_msg
            
            items = "\n- ".join(items_list)
            result = f"Items found: \n-{items}"
            
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="success",
                output=f"Found {len(items_list)} items matching filter"
            )
            return result
            
        except Exception as e:
            error_msg = f"Error listing directory: {str(e)}"
            CommandLogger().log_command(
                tool_name=self.name,
                command=command_str,
                status="error",
                output=error_msg
            )
            return error_msg 
