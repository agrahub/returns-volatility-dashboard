# AGENTS.md

## 1. Project Context

- **Project Name:** [Project Name]
- **Project Description:** [Brief project description]
- **Project Specification:** `docs/PROJECT_SPECIFICATION.md`

Before performing significant work, understand the relevant project context and existing implementation.

## 2. Documentation References

Consult the following documents when relevant to the task.

| Document                             | When to Consult                                                        |
| ------------------------------------ | ---------------------------------------------------------------------- |
| `README.md`                          | Understanding the project, installation, configuration, and usage.     |
| `docs/PROJECT_SPECIFICATION.md`      | Understanding requirements, scope, constraints, and expected behavior. |
| `docs/PROJECT_CODING_STANDARDS.md`   | Understanding project-specific coding conventions.                     |
| `docs/adr/`                          | Understanding existing architectural and technical decisions.          |
| `SOFTWARE_DEVELOPMENT_GUIDELINES.md` | Understanding general software engineering principles.                 |

Do not read every document indiscriminately. Consult only the information necessary for the task.

If a referenced document is unavailable, do not assume its contents. Continue using available information and identify the missing reference when relevant.

## 3. Task Execution Workflow

For each task, follow this general workflow:

### 3.1 Understand

- Identify the requested outcome and scope.
- Inspect the relevant existing implementation.
- Consult applicable project documentation.
- Identify dependencies, constraints, and potential impacts.
- Clarify significant ambiguities before proceeding.

### 3.2 Plan

- Determine the necessary changes.
- Identify affected files and components.
- Consider existing implementations before introducing new ones.
- Avoid unnecessary changes outside the requested scope.

### 3.3 Implement

- Follow the applicable project documentation and established conventions.
- Preserve existing functionality unless a change is explicitly required.
- Avoid introducing unrelated modifications.
- Do not make assumptions about undocumented behavior when clarification is necessary.

### 3.4 Verify

- Run relevant tests and quality checks.
- Inspect the resulting changes.
- Investigate failures rather than ignoring them.
- Verify that the implementation satisfies the requested outcome.

### 3.5 Report

Provide a concise completion summary containing:

- Changes implemented.
- Important files modified or created.
- Tests and verification performed, including their results.
- Remaining issues, assumptions, or limitations.

## 4. Documentation and Decision Management

- Consult the PSD before implementing significant changes to project requirements or scope.
- Consult relevant ADRs before modifying established architectural decisions.
- Create an ADR for significant new architectural or technical decisions.
- Update the PSD when documented requirements or project scope change.
- Update the README when project setup, configuration, or usage instructions change.
- Follow PCS for implementation-specific coding conventions.

Avoid duplicating information already maintained in other project documents.

## 5. Change and Operation Boundaries

- Limit changes to the requested scope.
- Do not overwrite or delete existing work without justification.
- Do not introduce unnecessary dependencies or architectural changes.
- Do not commit, push, publish, deploy, or perform destructive operations without explicit authorization.
- Do not claim that an action or verification succeeded unless it was actually completed.

## 6. Completion Criteria

A task is complete when:

- The requested implementation or modification has been performed.
- Relevant verification has been completed.
- Necessary documentation updates have been made.
- Remaining issues and limitations have been reported.

If any of these conditions cannot be satisfied, clearly communicate what remains incomplete.
