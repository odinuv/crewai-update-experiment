# Update Crew - AI-Powered PHP Repository Modernization Experiment

An unfinished experiment using [crewAI](https://crewai.com) to automate PHP repository maintenance tasks through a multi-agent system.

## What This Experiment Does

This project experiments with using AI agents to perform automated updates on PHP codebases, specifically:

- **Repository Analysis**: Analyze Docker Compose configurations and repository structure to determine the correct service for running tools
- **Static Analysis Execution**: Run PHPCS, PHPStan, and other static analysis tools via Docker Compose services
- **Dependency Management**: Update Composer dependencies using validated commands (always starts with `composer info`)
- **PHPUnit Upgrades**: Update PHPUnit and related packages, then fix resulting code issues
- **Symfony Updates**: Upgrade Symfony framework components and resolve breaking changes
- **Code Fixing**: Automatically fix static analysis issues found in the codebase
- **Report Generation**: Produce markdown reports summarizing findings (outdated dependencies, static analysis results)

## Current State

**This is an unfinished experiment.** The project skeleton exists with agents, tasks, and custom tools defined, but may not be fully functional yet. It's designed to work with PHP repositories in the `{repository_root}` directory (specifically targeting `{library}/`).

## Requirements

- Python >=3.10 <3.13
- [UV](https://docs.astral.sh/uv/) for dependency management
- OpenAI API key (for LLM operations) - add to `.env` file

## Setup

```bash
# Install uv if not already installed
pip install uv

# Install dependencies
crewai install
```

## Running the Experiment

From the project root:

```bash
crewai run
```

This will initialize the `UpdateCrew` crew and execute the agent workflow with the default inputs configured for analyzing the `input-mapping` library.

### Available Commands

```bash
# Run the crew analysis
crewai run

# Train the crew (for fine-tuning experiments)
crewai train <iterations> <filename>

# Replay from a specific task
crewai replay <task_id>

# Test execution
crewai test <iterations> <model_name>
```

## How It Works

The experiment defines a crew of specialized AI agents in `src/update_crew/crew.py`:

| Agent | Role |
|-------|------|
| `repository_analyzer` | Examines Docker Compose and repository structure to identify correct execution services |
| `static_analysis_tool_runner` | Executes PHPStan, PHPCS tools and analyzes their output |
| `dependency_manager` | Manages Composer dependencies (install/update operations) |
| `tester` | Tests code quality and generates detailed reports |
| `code_fixer` | Fixes static analysis issues found in the codebase |
| `trouble_shooter` | Troubleshoots common execution errors |

## Customization

- **Agents**: Modify `src/update_crew/config/agents.yaml` to change agent roles and capabilities
- **Tasks**: Modify `src/update_crew/config/tasks.yaml` to adjust workflow steps
- **Custom Tools**: Extend tools in `src/update_crew/tools/` directory
- **Main Entry**: Configure inputs in `src/update_crew/main.py`

## Project Structure

```
src/update_crew/
├── crew.py              # Agent and task definitions
├── main.py              # Entry point with default configuration
├── command_logger.py    # Command logging utility
└── config/
    ├── agents.yaml      # Agent configurations
    └── tasks.yaml       # Task definitions

src/update_crew/tools/
├── directory_listing_tool.py
├── file_read_tool.py
├── manage_dependencies_tool.py
└── static_analysis_tool.py
```

## Generated Reports

The crew execution produces reports in the root folder:

- `report.md` - General output from crew execution
- `report_dependency_management.md` - Outdated dependencies analysis  
- `report_static_analysis.md` - Static analysis findings

---

**Conceptual Demonstration Only**: This project is used for demonstration and conceptual work showcasing crewAI multi-agent architecture. Not intended for production use without adaptation.

## Support & Resources

- [crewAI Documentation](https://docs.crewai.com)
- Original crewAI GitHub: https://github.com/joaomdmoura/crewai
- Join the Discord community: https://discord.com/invite/X4JWnZnxPb

## License

Part of the experimental exploration with crewAI for automated PHP repository maintenance.

---

*This project is an unfinished experiment focused on leveraging AI agents for PHP codebase modernization and maintenance tasks.*
