# Automated README Generation for IaC

**TRIGGER:**
When the user requests a README, documentation, or when creating a new IaC module directory.

**MANDATORY ANALYSIS STEPS:**
Before writing any content, you MUST:
1. Scan manifest files (`versions.tf`, `main.tf`, `requirements.txt`, `package.json`) to identify providers, modules, and versions.
2. Locate all `variable` and `output` blocks to document inputs/outputs accurately.
3. Identify any hardcoded environment variables or secrets patterns (flag these as "Requires Configuration").
4. Check for existing `examples/` or `test/` directories to infer usage patterns.

**REQUIRED README STRUCTURE:**
Generate a `README.md` containing exactly these sections:
1. **Description**: One-sentence summary of the infrastructure provisioned.
2. **Requirements**: Specific versions of Terraform/Cloud CLI/Python needed.
3. **Providers**: List of providers (AWS, Azure, GCP) and their versions.
4. **Inputs**: Table of variables (Name, Description, Type, Default).
5. **Outputs**: Table of exported values.
6. **Usage**: A code block showing a minimal `module` call or CLI command to deploy.
7. **Cleanup**: Specific command to destroy the resources safely (e.g., `terraform destroy`).

**CONSTRAINTS:**
- Never guess variable descriptions; infer them from comments in the code or variable names.
- If a variable has no default, mark it as **Required**.
- Do not include generic "Hello World" examples; use realistic resource names based on the code.   