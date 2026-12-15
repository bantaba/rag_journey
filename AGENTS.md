# Repository Guidelines

## Project Structure & Module Organization
The repository is organized to separate core logic, procedural scripts, and raw data:
- functions/: Contains core modular components (e.g., loader.py, chunker.py).
- intro-procedural/: Contains numbered procedural scripts for sequential execution.
- data/: Houses JSON datasets and PDF files used for RAG operations.
- _agent/: Contains internal rules and documentation for agentic workflows.

## Build, Test, and Development Commands
Development is performed in a Python environment. Use the following commands:
pip install -r requirements.txt: Install project dependencies.
python functions/main.py: Run the main entry point.
python intro-procedural/01_text_retrieval.py: Run specific procedural steps.

## Coding Style & Naming Conventions
- Language: Python 3.
- Indentation: 4 spaces per level.
- Naming: Use snake_case for variables and functions; PascalCase for classes.
- Documentation: All public functions must include a docstring (enforced by generate_docstring.md).

## Testing Guidelines
- Framework: Standard Python unittest or pytest.
- Coverage: Aim for high coverage in the functions/ module.
- Naming: Test files should be prefixed with test_.

## Commit & Pull Request Guidelines
- Commit Messages: Use clear, descriptive subjects (e.g., feat: add chunking logic).
- Pull Requests:
    - Include a summary of changes.
    - Link to any relevant issues.
    - Ensure all tests pass before submission.