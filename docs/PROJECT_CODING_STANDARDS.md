# PROJECT CODING STANDARDS

## 1. Document Control

| Field            | Description                        |
| ---------------- | ---------------------------------- |
| Document Name    | Project Coding Standards           |
| Project Name     | [Project Name]                     |
| Document Version | [Version]                          |
| Status           | [Draft / Active / Deprecated]      |
| Last Updated     | [YYYY-MM-DD]                       |
| Maintained By    | [Individual / Team / Organization] |

## 2. Purpose and Scope

### 2.1 Purpose

This document defines the programming conventions, implementation rules, and code quality standards specific to this project's codebase.

Its purpose is to maintain consistency, readability, and maintainability across the implementation.

### 2.2 Applicability

These standards apply to relevant implementation artifacts, including:

- Application source code.
- Tests and test utilities.
- Scripts and automation code.
- Project-specific configuration code.

Only include standards relevant to the project's actual implementation.

### 2.3 Relationship with Other Documents

| Document                             | Responsibility                                  |
| ------------------------------------ | ----------------------------------------------- |
| `AGENTS.md`                          | Instructions and workflow for AI coding agents. |
| `SOFTWARE_DEVELOPMENT_GUIDELINES.md` | General software engineering principles.        |
| `PROJECT_SPECIFICATION.md`           | Project requirements and specifications.        |
| `README.md`                          | Project overview, setup, and usage.             |
| `docs/adr/`                          | Architectural and technical decision records.   |

This document complements these references and does not replace their responsibilities.

## 3. General Coding Conventions

### 3.1 Naming Conventions

Define naming conventions for relevant code elements.

| Element            | Convention   | Example   |
| ------------------ | ------------ | --------- |
| Variables          | [Convention] | [Example] |
| Constants          | [Convention] | [Example] |
| Functions          | [Convention] | [Example] |
| Classes            | [Convention] | [Example] |
| Modules / Files    | [Convention] | [Example] |
| Interfaces / Types | [Convention] | [Example] |
| Packages           | [Convention] | [Example] |

### 3.2 Formatting and Style

- Indentation: [Spaces / Tabs; width]
- Maximum line length: [Value]
- Quote style: [Single / Double]
- Trailing commas: [Required / Optional / Prohibited]
- Import organization: [Rules]
- Other formatting conventions: [Rules]

### 3.3 Comments and Documentation

- Document public APIs and important interfaces.
- Explain non-obvious implementation decisions.
- Avoid redundant comments that merely restate the code.
- Follow the applicable language-specific documentation conventions.
- Specify required documentation formats where applicable.

## 4. Language-Specific Standards

Create a subsection for each programming language used in the project.

### 4.1 [Programming Language]

**Version and Compatibility**

- Required language version: [Version]
- Compatibility requirements: [Constraints]

**Coding Conventions**

- Naming conventions: [Rules]
- Type annotations or declarations: [Rules]
- Function and class definitions: [Rules]
- Error handling: [Rules]
- Documentation conventions: [Rules]
- Language-specific implementation practices: [Rules]

**Code Quality Tools**

- Linter: [Tool and configuration]
- Formatter: [Tool and configuration]
- Static analysis: [Tool and configuration]
- Type checker: [Tool and configuration, if applicable]

**Additional Rules**

- [Project-specific language rules]

### 4.2 [Additional Programming Language]

[Repeat the subsection when applicable.]

## 5. Framework and Library Conventions

Define implementation conventions for frameworks and major libraries.

### 5.1 [Framework / Library]

- Required usage patterns: [Rules]
- Component or module implementation conventions: [Rules]
- State and data management conventions: [Rules]
- Error handling conventions: [Rules]
- Configuration usage: [Rules]
- Prohibited or discouraged practices: [Rules]

### 5.2 [Additional Framework / Library]

[Repeat the subsection when applicable.]

## 6. Code Organization and Dependency Conventions

### 6.1 Module and Component Conventions

Define implementation-level conventions that complement the architecture documented in the PSD.

- Keep modules and components focused on clearly defined responsibilities.
- Maintain appropriate separation of concerns.
- Avoid unnecessary coupling between modules.
- Follow established project interfaces and architectural boundaries.
- Place shared functionality according to established project conventions.

### 6.2 Dependency Conventions

- Prefer existing project dependencies when appropriate.
- Avoid unnecessary or duplicate dependencies.
- Follow established dependency boundaries and import conventions.
- Avoid circular dependencies.
- Justify significant new dependencies before introducing them.

## 7. Error Handling and Logging Conventions

Define implementation-specific practices for handling errors and recording application events.

- Specify appropriate exception or error types.
- Define consistent error propagation and handling patterns.
- Avoid silently suppressing errors.
- Define logging levels and message formats.
- Use structured logging where appropriate.
- Never expose credentials, secrets, or sensitive information in logs.

Additional project-specific conventions: [Rules]

## 8. Testing Code Conventions

This section defines how tests should be written and organized. Testing scope, required verification activities, and acceptance criteria are defined in the PSD.

### 8.1 Test Organization

- Test directory conventions: [Rules]
- Test file naming: [Convention]
- Test function or method naming: [Convention]
- Test data and fixture organization: [Rules]

### 8.2 Test Implementation

- Define conventions for test structure and readability.
- Specify mocking and dependency isolation practices.
- Define test setup and teardown conventions.
- Avoid unnecessary dependencies between individual tests.
- Follow the project's selected testing framework conventions.

### 8.3 Additional Testing Conventions

[Project-specific rules]

## 9. Project-Specific Implementation Restrictions

Document coding practices that are prohibited or discouraged specifically within this project.

Examples:

- Avoid deprecated language or framework features.
- Do not introduce alternative implementations of existing shared functionality without justification.
- Avoid unnecessary global state.
- Do not bypass established module interfaces.
- Do not suppress static analysis warnings without justification.
- Avoid implementation patterns known to cause compatibility or maintainability issues.

Additional project-specific restrictions: [Rules]

## 10. Exceptions and Deviations

- Deviations from these standards MUST have a clear justification.
- Significant deviations SHOULD be documented and reviewed.
- Temporary exceptions SHOULD include a resolution plan when applicable.
- Approved exceptions MUST NOT violate mandatory security, legal, or organizational requirements.

## 11. References and Supporting Materials

Reference relevant official documentation and existing project configuration files.

| Reference                         | Description                                 |
| --------------------------------- | ------------------------------------------- |
| [Official Language Documentation] | Language reference.                         |
| [Framework Documentation]         | Framework reference.                        |
| [Linter Configuration]            | Linting rules and configuration.            |
| [Formatter Configuration]         | Formatting rules and configuration.         |
| [Type Checker Configuration]      | Type checking configuration, if applicable. |
| [Other References]                | Additional supporting materials.            |

## 12. Document Revision History

| Version | Date         | Changes          | Author   |
| ------- | ------------ | ---------------- | -------- |
| 1.0.0   | [YYYY-MM-DD] | Initial document | [Author] |
