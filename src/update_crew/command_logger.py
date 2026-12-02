from typing import List, Dict, Optional
from datetime import datetime

class CommandLogger:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(CommandLogger, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, 'commands'):
            self.commands: List[Dict] = []
    
    def log_command(self, tool_name: str, command: str, status: str, output: Optional[str] = None) -> None:
        """Log a command execution with its details.
        
        Args:
            tool_name: Name of the tool that executed the command
            command: The actual command that was executed
            status: Status of the command execution (success/failure)
            output: Optional output from the command execution
        """
        self.commands.append({
            'timestamp': datetime.now().isoformat(),
            'tool_name': tool_name,
            'command': command,
            'status': status,
            'output': output
        })
    
    def dump_commands(self) -> List[Dict]:
        """Dump all logged commands.
        
        Returns:
            List of dictionaries containing command execution details
        """
        return self.commands.copy()
    
    def clear_commands(self) -> None:
        """Clear all logged commands."""
        self.commands.clear()
