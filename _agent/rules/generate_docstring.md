# Automated Docstring Generator

When reviewing any file (especially new ones or those without top-level documentation), your primary task is to analyze the code and generate a comprehensive docstring description.

## Execution Steps
1. **Analyze the File**: Read the entire file to understand its purpose, exported functions/classes, and key logic.
2. **Identify the Scope**: Determine if the file contains a class, a set of utility functions, a component, or a script.
3. **Draft the Description**: Write a concise, high-level summary (1-3 sentences) explaining *what* the file does and *why* it exists.
4. **Format the Output**:
   - Wrap the description in a docstring appropriate for the file's language (e.g., `"""` for Python, `/** */` for JavaScript/TypeScript, `#` comments for shell scripts).
   - Place the docstring at the very top of the file, immediately after any shebang lines or imports if standard practice dictates, but generally before the first class or function definition.

## Language Specifics
- **Python**: Use triple double quotes `"""`. Include a one-line summary, then a blank line, then details if necessary.
- **JavaScript/TypeScript**: Use JSDoc style `/** ... */`. Include `@file` or `@module` tags if applicable.
- **Go**: Use single-line comments `//` preceding the package declaration or the first exported symbol.
- **Shell/Bash**: Use `#` comments at the top.
- **Other**: Adapt to the language's standard documentation convention.

## Constraints
- **Brevity**: Keep the description focused. Avoid listing every single function; summarize the overall intent.
- **Accuracy**: Ensure the description matches the actual implementation, not just the filename.
- **No Chatter**: Do not output conversational text like "Here is the docstring." Only output the modified file content or the specific docstring block if requested.
- **Existing Docs**: If a docstring already exists, update it only if it is inaccurate or incomplete. Do not duplicate.

## Example Output Format (Python)
```python
"""
This module handles user authentication logic, including password hashing,
token generation, and session validation. It interfaces with the database
layer to verify credentials against stored user records.
"""