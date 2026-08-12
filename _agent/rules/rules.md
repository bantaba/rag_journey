# Rule File Standards

Ensure all rule files in this project follow a consistent location, naming, and format structure.

## 1. File Location
- **Mandatory Location**: All rule files must be placed in the `_agent/rules/` directory at the project root.
- **Subdirectories**: Use subdirectories to group related rules by domain (e.g., `_agent/rules/security/`, `_agent/rules/code-quality/`).
- **Prohibited**: Do not place rule files in the project root or other directories.

## 2. Naming Conventions
- **Extension**: Always use the `.md` extension.
- **Format**: Use `kebab-case` for filenames (e.g., `code-standards.md`, `security-rules.md`).
- **Naming**: Make names descriptive of the rule's specific purpose.

## 3. File Format & Structure
Every rule file must start with a valid YAML frontmatter block followed by Markdown content.

### Required Frontmatter Fields
```yaml
---
rule_id: unique-name-here
version: 1.0.0
priority: high | medium | low
description: A clear, one-sentence summary of the rule's purpose.
globs: "*.md" # File patterns this rule applies to
status: active | deprecated
last_updated: YYYY-MM-DD
---