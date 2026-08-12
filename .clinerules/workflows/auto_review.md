# Workflow: Auto Code Review

**Trigger:** `on_file_save` (or `on_pr_open`)

**Objective:** Automatically run a code review and notify the user of critical issues.

**Steps:**
1. Detect the changed file.
2. Run a static analysis check.
3. If critical issues are found, post a comment in the chat or the file.
4. Suggest a fix but wait for user confirmation before applying.