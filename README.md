# Todo Console Application

A command-line Todo application that stores tasks in memory only (no database). Built with Python 3.13+ using clean code principles.

## Features

- Add new tasks
- Delete existing tasks
- Update task descriptions
- View all tasks
- Mark tasks as completed

## Setup

### Prerequisites

- Python 3.13+
- UV package manager

### Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Install dependencies using UV:

```bash
uv venv  # Create virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt  # If requirements.txt exists
```

Or if using UV directly:

```bash
uv sync  # If pyproject.toml exists
```

## How to Run

1. Make sure you're in the project directory
2. Activate your virtual environment
3. Run the application:

```bash
python -m src.todo.main
```

Or if the package is properly configured:

```bash
python -m todo
```

## Usage

The application provides a menu-driven interface:

1. **Add task**: Enter a description for a new task
2. **Delete task**: Remove a task by its ID
3. **Update task**: Change the description of an existing task
4. **View all tasks**: See all tasks with their completion status
5. **Mark task as completed**: Mark a task as completed by its ID
6. **Exit**: Close the application

## Project Structure

```
/src
  └── todo/
       ├── __init__.py
       ├── models.py      # Task data model
       ├── services.py    # Business logic
       ├── cli.py         # Command-line interface
       └── main.py        # Application entry point
/specs_history           # Specification iterations
README.md
CLAUDE.md
spec.md
plan.md
tasks.md
sp.constitution
```

## Architecture

- **Models**: Define the data structures (Task)
- **Services**: Handle business logic (TodoService)
- **CLI**: Manage user interactions
- **Main**: Application entry point