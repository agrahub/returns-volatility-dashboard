# SOFTWARE DEVELOPMENT GUIDELINES (SDG)

> **Document purpose:** Establish a consistent, technology-agnostic engineering philosophy, development practices, and quality standards applicable across all software development projects.
>
> **Scope:** All software projects, regardless of programming language, framework, architecture, platform, application domain, or development methodology.
>
> **Document classification:** General Engineering Guidelines
>
> **Document status:** Active
>
> **Applicability:** Project-independent

---

# 1. Introduction

## 1.1. Purpose

This document establishes a unified set of software engineering guidelines intended to promote consistency, reliability, maintainability, security, and overall software quality across different development projects.

It defines fundamental engineering principles and development practices that should be followed throughout the software development lifecycle.

These guidelines are intended to remain applicable regardless of technological changes or differences between individual projects.

## 1.2. Scope

These guidelines apply to, but are not limited to:

- Desktop applications.
- Web applications and websites.
- Mobile applications.
- Backend services and APIs.
- Libraries, frameworks, and developer tools.
- Command-line applications.
- Embedded software and firmware.
- Data engineering and data processing systems.
- Machine learning and scientific computing software.
- Financial and quantitative software systems.
- Distributed systems and cloud applications.

## 1.3. Normative Terminology

The following terminology defines the level of obligation associated with each guideline.

| Term                | Interpretation                                                                 |
| ------------------- | ------------------------------------------------------------------------------ |
| MUST / MUST NOT     | Mandatory requirement or prohibition.                                          |
| SHOULD / SHOULD NOT | Strong recommendation that may be deviated from with sufficient justification. |
| MAY                 | Optional practice that can be adopted when appropriate.                        |

## 1.4. Guiding Philosophy

Software development should prioritize:

1. Correctness over premature optimization.
2. Simplicity over unnecessary complexity.
3. Maintainability over short-term convenience.
4. Reliability over superficial functionality.
5. Security and privacy throughout development.
6. Explicit design decisions over undocumented assumptions.
7. Automated verification over reliance on manual inspection alone.
8. Consistency over individual coding preferences.

---

# 2. Fundamental Engineering Principles

All software development activities SHOULD be guided by the following principles.

## 2.1. SOLID Principles

Apply SOLID principles where object-oriented design is appropriate.

| Principle                             | Description                                                                                                        |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Single Responsibility Principle (SRP) | A module or class should have one well-defined responsibility.                                                     |
| Open/Closed Principle (OCP)           | Software entities should be extensible without requiring unnecessary modification of existing behavior.            |
| Liskov Substitution Principle (LSP)   | Subtypes should be usable wherever their base types are expected without violating correctness.                    |
| Interface Segregation Principle (ISP) | Interfaces should remain focused rather than forcing consumers to depend on unnecessary functionality.             |
| Dependency Inversion Principle (DIP)  | High-level components should depend on abstractions rather than concrete implementation details where appropriate. |

SOLID principles MUST NOT be applied mechanically when they introduce unnecessary abstractions or complexity.

## 2.2. DRY — Don't Repeat Yourself

- Avoid unnecessary duplication of logic, knowledge, and business rules.
- Extract shared functionality when multiple components genuinely require the same behavior.
- Maintain a single authoritative source for shared information whenever practical.
- Do not introduce abstractions solely to eliminate trivial duplication.

## 2.3. KISS — Keep It Simple, Stupid

- Prefer straightforward and understandable implementations.
- Avoid unnecessary layers, abstractions, dependencies, and configuration.
- Choose the simplest solution that adequately satisfies the requirements.
- Complexity MUST be justified by actual requirements or constraints.

## 2.4. YAGNI — You Aren't Gonna Need It

- Implement functionality based on established requirements rather than speculative future needs.
- Avoid unnecessary extensibility and premature generalization.
- Introduce additional capabilities when supported by actual use cases.

## 2.5. Separation of Concerns

- Distinct responsibilities SHOULD be separated into appropriate components.
- Business logic SHOULD remain independent of unrelated infrastructure concerns where practical.
- Presentation, data access, processing, and external communication SHOULD have clearly defined boundaries when applicable.
- Changes in one responsibility SHOULD NOT unnecessarily affect unrelated components.

## 2.6. High Cohesion and Low Coupling

- Components SHOULD maintain closely related responsibilities.
- Dependencies between components SHOULD be minimized and explicitly defined.
- Interfaces between components SHOULD be stable and understandable.
- Avoid unnecessary circular dependencies.

## 2.7. Composition Over Inheritance

- Prefer composition when it provides simpler and more flexible relationships between components.
- Use inheritance when a genuine subtype relationship exists.
- Avoid deep and unnecessarily complex inheritance hierarchies.

## 2.8. Principle of Least Surprise

- Implementations SHOULD behave consistently with their documented interfaces and expected behavior.
- Avoid unexpected side effects.
- Use predictable naming, conventions, and error behavior.

---

# 3. Requirements & Design Principles

## 3.1. Requirements Understanding

- Development MUST be based on understood requirements.
- Functional and non-functional requirements SHOULD be distinguished.
- Ambiguous requirements MUST be clarified before they become critical implementation assumptions.
- Requirements SHOULD be verifiable whenever practical.
- Significant changes in requirements SHOULD be documented.

## 3.2. Design Before Implementation

- Significant architectural decisions SHOULD be considered before implementation.
- System boundaries, responsibilities, and interfaces SHOULD be established early enough to guide development.
- Design complexity SHOULD remain proportional to project complexity.
- Detailed design documentation MAY be omitted for straightforward implementations.

## 3.3. Explicit Assumptions

- Important assumptions MUST be identified.
- Technical constraints SHOULD be documented.
- Decisions with significant long-term consequences SHOULD have documented rationale.
- Unknowns and unresolved technical questions SHOULD NOT be silently treated as established facts.

## 3.4. Traceability

Where applicable, maintain traceability between:

- Requirements.
- Architectural and technical decisions.
- Implementation components.
- Test cases.
- Validation results.

Significant requirements SHOULD be traceable to corresponding verification activities.

---

# 4. Software Architecture & Design

## 4.1. Architectural Principles

- Architecture MUST address the actual requirements and constraints of the project.
- Components MUST have clearly defined responsibilities.
- Dependencies SHOULD be explicit and controlled.
- Architectural complexity SHOULD remain proportional to system requirements.
- Architectural decisions with substantial consequences SHOULD be recorded.

## 4.2. Modularity

- Software SHOULD be organized into cohesive and manageable components.
- Components SHOULD expose well-defined interfaces.
- Internal implementation details SHOULD be encapsulated.
- Components SHOULD avoid unnecessary knowledge of unrelated internal implementations.

## 4.3. Abstraction

- Abstractions SHOULD represent meaningful concepts or boundaries.
- Avoid abstractions that merely relocate complexity.
- Abstractions SHOULD simplify usage or reduce meaningful coupling.
- Unnecessary abstraction layers MUST NOT be introduced without justification.

## 4.4. Interface Design

- Interfaces SHOULD be explicit, consistent, and predictable.
- Inputs and outputs MUST have clearly defined expectations.
- Interface contracts SHOULD specify relevant constraints and failure behavior.
- Breaking interface changes SHOULD be documented.

## 4.5. Architecture Scalability

- Scalability considerations SHOULD reflect realistic project requirements.
- Avoid introducing distributed infrastructure or complex architectural patterns without justification.
- Prefer solutions that can evolve without requiring unnecessary architectural rewrites.

---

# 5. Programming Paradigms & Implementation Practices

## 5.1. Paradigm Selection

Programming paradigms SHOULD be selected based on the problem domain, implementation requirements, and characteristics of the chosen technology.

Supported paradigms include:

| Paradigm                          | General Application                                                       |
| --------------------------------- | ------------------------------------------------------------------------- |
| Procedural                        | Sequential processing and straightforward operations.                     |
| Object-Oriented Programming (OOP) | Systems involving encapsulated state, behavior, and object relationships. |
| Functional Programming            | Transformations, composition, immutability, and predictable computations. |
| Declarative Programming           | Describing desired outcomes rather than implementation procedures.        |
| Event-Driven Programming          | Systems responding to events and asynchronous interactions.               |
| Reactive Programming              | Systems involving asynchronous data streams and propagation of changes.   |
| Concurrent / Parallel Programming | Systems requiring overlapping or simultaneous execution.                  |

### General Rules

- Select paradigms based on technical suitability rather than popularity.
- Multiple paradigms MAY coexist within a project.
- Avoid mixing paradigms without a clear reason.
- Use the paradigm that produces the clearest and most maintainable solution.
- Do not force object-oriented or functional abstractions into problems that do not benefit from them.

## 5.2. Code Readability

- Code MUST be understandable to another competent developer.
- Use meaningful and descriptive names.
- Avoid ambiguous abbreviations and unexplained identifiers.
- Keep functions and methods focused on well-defined responsibilities.
- Avoid excessively long functions when decomposition improves clarity.
- Avoid deeply nested control structures where simpler alternatives exist.
- Use comments to explain reasoning, constraints, and non-obvious behavior rather than restating code.

## 5.3. Naming Conventions

- Follow the established conventions of the selected programming language and ecosystem.
- Maintain consistent naming within the project.
- Names SHOULD communicate purpose and responsibility.
- Avoid inconsistent naming styles for equivalent concepts.
- Use descriptive names for public interfaces and externally consumed components.

## 5.4. Code Organization

- Organize source code according to meaningful responsibilities.
- Avoid unnecessarily large modules or files.
- Keep unrelated functionality separated.
- Avoid circular dependencies.
- Keep public interfaces distinct from internal implementation details where practical.
- Maintain a predictable project structure.

## 5.5. Type Safety

- Use available type systems and static type checking where appropriate.
- Define explicit interfaces and data contracts.
- Avoid unnecessary dynamic typing and implicit conversions.
- Validate data at system boundaries.
- Do not rely exclusively on static types for runtime input validation.

## 5.6. Immutability & State Management

- Prefer immutable data where it simplifies reasoning and prevents unintended modification.
- Keep mutable state controlled and localized.
- Avoid unnecessary global state.
- Make state transitions explicit.
- Prevent shared mutable state from introducing concurrency or consistency problems.

## 5.7. Side Effects

- Side effects SHOULD be limited to clearly identifiable boundaries.
- Functions SHOULD have predictable behavior.
- Avoid hidden modifications to external state.
- Operations involving files, databases, networks, or hardware SHOULD have explicit responsibilities and failure handling.

## 5.8. Magic Values & Configuration

- Avoid unexplained hardcoded values.
- Extract meaningful constants when doing so improves readability or maintainability.
- Configuration SHOULD be separated from implementation logic where appropriate.
- Sensitive configuration MUST NOT be embedded directly in source code.

---

# 6. Error Handling & Logging

## 6.1. Error Handling

- Errors MUST NOT be silently ignored when they affect correctness or reliability.
- Use appropriate error mechanisms provided by the selected language or platform.
- Handle expected failures explicitly.
- Avoid catching overly broad exceptions unless there is a justified recovery or containment strategy.
- Preserve useful error context when propagating failures.
- Error messages SHOULD help identify the nature and location of a problem.
- Avoid exposing sensitive internal information through externally visible errors.

## 6.2. Input Validation

- Validate untrusted input at appropriate system boundaries.
- Validate data types, formats, ranges, and constraints.
- Do not assume external data is valid.
- Reject invalid input safely and predictably.
- Validate data received from APIs, files, databases, users, and external devices as applicable.

## 6.3. Logging

- Logging SHOULD provide useful information about system behavior.
- Use appropriate severity levels, such as DEBUG, INFO, WARNING, ERROR, and CRITICAL, when supported.
- Avoid excessive or redundant logging.
- Logs MUST NOT expose passwords, authentication tokens, private keys, or other sensitive information.
- Logging behavior SHOULD be configurable where appropriate.
- Production logging SHOULD avoid unnecessary performance overhead.

## 6.4. Failure Recovery

- Critical operations SHOULD consider recovery and failure-handling strategies.
- Operations involving external systems SHOULD account for timeouts and communication failures.
- Retry mechanisms SHOULD use appropriate limits and backoff strategies.
- Operations that may be repeated SHOULD consider idempotency where applicable.

---

# 7. Security & Privacy

Security MUST be considered throughout the software development lifecycle rather than treated as a final development phase.

## 7.1. Secure Development

- Follow the principle of least privilege.
- Validate and sanitize untrusted input appropriately.
- Use established cryptographic implementations rather than custom cryptographic algorithms.
- Avoid insecure defaults.
- Keep security-sensitive functionality isolated and controlled.
- Apply secure communication protocols where applicable.

## 7.2. Secrets Management

- Credentials, API keys, tokens, and private keys MUST NOT be committed to version control.
- Use appropriate environment variables, secret managers, or secure platform-specific storage.
- Restrict access to secrets based on necessity.
- Rotate compromised or exposed credentials promptly.

## 7.3. Dependency Security

- Use trusted dependency sources.
- Keep dependencies reasonably up to date.
- Monitor known security vulnerabilities.
- Remove unused dependencies.
- Review dependencies before introducing them into critical systems.

## 7.4. Data Privacy

- Collect and process only data necessary for the intended functionality.
- Protect sensitive and personal information.
- Avoid unnecessary retention of sensitive data.
- Apply appropriate access controls.
- Follow applicable privacy and data protection regulations.

## 7.5. Security Testing

Where applicable, perform:

- Dependency vulnerability scanning.
- Static security analysis.
- Authentication and authorization testing.
- Input validation testing.
- Security configuration reviews.
- Penetration testing for systems with corresponding security requirements.

---

# 8. Data Management & Integrity

## 8.1. Data Integrity

- Data MUST be handled according to its defined structure and constraints.
- Validate data before critical processing or persistence.
- Avoid unintended data loss or corruption.
- Preserve consistency across related data operations.
- Use appropriate integrity constraints where supported.

## 8.2. Data Modeling

- Data structures SHOULD reflect the actual problem domain.
- Avoid unnecessary duplication of authoritative data.
- Define clear ownership of data.
- Document important schemas and data contracts.

## 8.3. Data Persistence

- Select storage mechanisms based on actual access patterns and requirements.
- Critical persistent data SHOULD have appropriate backup and recovery strategies.
- Database and storage changes SHOULD be managed through controlled migrations where applicable.
- Avoid destructive data modifications without appropriate safeguards.

## 8.4. Data Processing

For systems involving numerical, scientific, financial, or analytical computations:

- Define input and output units explicitly.
- Document important assumptions and calculation methods.
- Consider numerical precision and floating-point limitations.
- Validate algorithms against appropriate reference cases.
- Preserve reproducibility where applicable.
- Avoid unexplained transformations or undocumented processing steps.

---

# 9. Testing & Quality Assurance

## 9.1. Testing Philosophy

Testing MUST be treated as an integral part of software development.

Testing SHOULD provide evidence that the software behaves according to its requirements and expected operating conditions.

## 9.2. Testing Levels

Use appropriate testing levels based on project complexity.

| Testing Type        | Purpose                                                         |
| ------------------- | --------------------------------------------------------------- |
| Unit Testing        | Verify individual functions, methods, or components.            |
| Integration Testing | Verify interactions between components.                         |
| System Testing      | Verify the complete system against its requirements.            |
| Acceptance Testing  | Verify whether the solution satisfies stakeholder expectations. |
| Regression Testing  | Detect unintended behavior changes after modifications.         |
| Performance Testing | Evaluate speed, resource consumption, and system capacity.      |
| Security Testing    | Identify security weaknesses and vulnerabilities.               |

## 9.3. Testing Requirements

- Critical functionality MUST have appropriate verification.
- Tests SHOULD be repeatable and deterministic where practical.
- Tests MUST NOT depend unnecessarily on uncontrolled external conditions.
- Expected results SHOULD be defined.
- Test failures MUST be investigated rather than routinely ignored.
- Regression tests SHOULD be added for significant defects.
- Test data SHOULD avoid unnecessary exposure of real sensitive information.

## 9.4. Test Coverage

- Test coverage SHOULD be monitored where tooling supports it.
- Coverage metrics MUST NOT be treated as the sole indicator of software quality.
- Prioritize critical business logic, edge cases, failure conditions, and security-sensitive functionality.
- Avoid writing meaningless tests solely to increase coverage percentages.

## 9.5. Manual Testing

Manual testing MAY complement automated testing when human observation, usability assessment, physical interaction, or specialized equipment is required.

---

# 10. Code Quality & Static Analysis

## 10.1. Formatting

- Maintain consistent source code formatting.
- Use established formatters where available.
- Avoid unnecessary formatting differences between contributors.
- Follow ecosystem conventions.

## 10.2. Linting

- Use appropriate linters where available.
- Address meaningful warnings and errors.
- Suppress individual warnings only when justified.
- Avoid globally disabling useful quality checks to accommodate isolated problems.

## 10.3. Static Analysis

- Use static analysis tools where appropriate.
- Investigate potential defects and unsafe patterns.
- Apply type checking where supported.
- Review warnings in the context of actual project risks.

## 10.4. Code Complexity

- Avoid unnecessary complexity and deeply nested logic.
- Decompose complex operations into understandable units.
- Monitor maintainability issues in critical components.
- Optimize based on evidence rather than assumptions.

## 10.5. Technical Debt

- Recognize and document meaningful technical debt.
- Avoid accumulating unresolved defects without awareness.
- Prioritize technical debt based on its impact and maintenance cost.
- Refactoring SHOULD preserve established behavior unless a change is intentional.

---

# 11. Dependency & Package Management

## 11.1. Dependency Selection

- Introduce dependencies only when they provide meaningful value.
- Prefer maintained and trustworthy packages.
- Evaluate licensing, security, compatibility, and maintenance status.
- Avoid unnecessary dependency duplication.

## 11.2. Version Management

- Specify dependency versions or acceptable version ranges appropriately.
- Use lockfiles where supported and appropriate.
- Maintain reproducible dependency resolution.
- Document significant runtime and build requirements.

## 11.3. Dependency Maintenance

- Remove unused dependencies.
- Monitor important updates and security advisories.
- Evaluate breaking changes before upgrading.
- Avoid uncontrolled automatic upgrades in critical environments.

## 11.4. Third-Party Code

- Respect applicable licenses and attribution requirements.
- Do not assume third-party software is secure or reliable merely because it is widely used.
- Review third-party components according to their importance and exposure.

---

# 12. Version Control & Collaboration

## 12.1. Version Control

- Source code MUST be maintained under an appropriate version control system.
- Git SHOULD be used for projects where distributed version control is suitable.
- Commit history SHOULD remain understandable.
- Generated artifacts, temporary files, credentials, and unnecessary local configuration MUST NOT be committed.

## 12.2. Commit Practices

- Commits SHOULD represent logically related changes.
- Commit messages MUST communicate the purpose of the change.
- Avoid excessively large commits that combine unrelated modifications.
- Avoid committing broken or incomplete changes to protected stable branches.

Conventional Commits MAY be adopted when appropriate.

## 12.3. Branching

- Branching strategies SHOULD match project complexity.
- Changes SHOULD be isolated when practical.
- Stable branches SHOULD be protected against uncontrolled modifications.
- Avoid introducing unnecessary branching complexity in small projects.

## 12.4. Code Review

- Significant changes SHOULD be reviewed before integration.
- Reviews SHOULD examine correctness, maintainability, security, and adherence to requirements.
- Feedback SHOULD be objective and technically justified.
- Reviewers SHOULD prioritize meaningful issues over personal stylistic preferences.

## 12.5. Collaboration

- Technical decisions SHOULD be communicated clearly.
- Development responsibilities SHOULD be understood.
- Avoid undocumented changes to shared interfaces or system behavior.
- Collaboration practices SHOULD support traceability and accountability.

---

# 13. Automation & Continuous Integration

## 13.1. Development Automation

- Repetitive development tasks SHOULD be automated where practical.
- Build, testing, formatting, and validation workflows SHOULD be reproducible.
- Automation MUST NOT introduce unnecessary complexity.

## 13.2. Continuous Integration

Where CI is applicable:

- Validate changes automatically.
- Run relevant automated tests.
- Perform appropriate linting and static analysis.
- Verify build and dependency integrity.
- Prevent known critical failures from being silently integrated.

## 13.3. Continuous Delivery & Deployment

- Deployment processes SHOULD be repeatable.
- Production releases SHOULD have appropriate validation.
- Deployment configuration SHOULD be controlled and documented.
- Rollback or recovery procedures SHOULD exist for systems where deployment failures could cause significant impact.

---

# 14. Documentation Standards

## 14.1. General Documentation

- Documentation MUST be accurate and relevant.
- Important technical behavior SHOULD be documented.
- Documentation SHOULD be updated when significant functionality or interfaces change.
- Avoid documenting implementation details that are obvious from clear code.

## 14.2. Code Documentation

- Public interfaces SHOULD have appropriate documentation.
- Functions and modules SHOULD be documented when their purpose or usage is not self-evident.
- Document parameters, return values, exceptions, constraints, and side effects where relevant.
- Comments SHOULD explain reasoning, assumptions, and non-obvious behavior.

## 14.3. Technical Decisions

- Significant architectural and technical decisions SHOULD be recorded.
- The rationale behind important choices SHOULD be preserved.
- Superseded decisions SHOULD remain traceable where historical context matters.

## 14.4. User Documentation

- User-facing functionality SHOULD have appropriate instructions.
- Installation and configuration procedures SHOULD be documented.
- Known limitations SHOULD be communicated.
- Usage examples SHOULD reflect actual supported behavior.

---

# 15. Performance & Resource Management

## 15.1. Performance Engineering

- Performance requirements SHOULD be identified where relevant.
- Optimize based on measurement and profiling.
- Avoid premature optimization that unnecessarily complicates the implementation.
- Consider computational, memory, storage, network, and energy constraints where applicable.

## 15.2. Resource Management

- Release resources appropriately.
- Avoid unnecessary memory allocation and resource consumption.
- Handle files, connections, processes, and hardware resources safely.
- Consider resource limitations of the target environment.

## 15.3. Optimization

- Preserve correctness when optimizing.
- Measure the impact of significant optimizations.
- Prefer improvements that produce measurable benefits.
- Document non-obvious optimization techniques and their constraints.

---

# 16. Reliability & Maintainability

## 16.1. Reliability

- Software SHOULD behave predictably under expected operating conditions.
- Critical failure scenarios SHOULD be considered.
- Important operations SHOULD have appropriate failure handling.
- Reliability requirements SHOULD be verified where applicable.

## 16.2. Maintainability

- Code SHOULD be structured to facilitate future modifications.
- Avoid unnecessary coupling.
- Keep dependencies and responsibilities understandable.
- Remove obsolete and unused code when appropriate.
- Prefer explicit behavior over hidden conventions.

## 16.3. Compatibility

- Consider compatibility with supported environments and dependencies.
- Breaking changes SHOULD be documented.
- Compatibility requirements SHOULD be verified before releases where relevant.

## 16.4. Refactoring

- Refactoring SHOULD preserve existing behavior unless an intentional functional change is being made.
- Refactoring SHOULD be supported by appropriate tests.
- Avoid large-scale refactoring without a clear objective.
- Remove obsolete abstractions and unnecessary complexity.

---

# 17. Accessibility & Usability

For software with human-facing interfaces:

- Interfaces SHOULD be understandable and predictable.
- Important functionality SHOULD be accessible to intended users.
- Provide meaningful feedback for user actions.
- Handle invalid input with understandable messages.
- Consider accessibility requirements and applicable standards.
- Avoid relying exclusively on color, sound, or other single sensory indicators to communicate important information.
- Usability SHOULD be evaluated against the needs of intended users.

---

# 18. Ethical & Responsible Development

- Software MUST be developed and used in accordance with applicable laws and regulations.
- Avoid deceptive functionality and undisclosed data collection.
- Consider potential harm arising from software behavior.
- Document important limitations and known risks.
- Ensure that automated decisions are appropriately evaluated when they can materially affect people.
- Consider fairness, transparency, accountability, and human oversight where relevant.
- Do not misrepresent software capabilities, accuracy, or validation results.

---

# 19. Release & Maintenance Practices

## 19.1. Release Preparation

Before a release:

- Verify relevant requirements.
- Run appropriate tests.
- Review known critical defects.
- Confirm dependency and configuration integrity.
- Update relevant documentation.
- Record significant changes.

## 19.2. Versioning

- Use a consistent versioning strategy.
- Semantic Versioning MAY be adopted for software with versioned public interfaces.
- Clearly communicate breaking changes.
- Maintain a record of significant changes.

## 19.3. Maintenance

- Monitor reported defects and security issues.
- Address compatibility problems.
- Maintain supported dependencies.
- Review technical debt periodically.
- Establish an appropriate maintenance strategy based on project requirements.

---

# 20. Compliance & Exceptions

## 20.1. General Compliance

These guidelines establish the default engineering expectations for all applicable projects.

Projects SHOULD follow these guidelines throughout their development lifecycle.

## 20.2. Project-Specific Standards

Individual projects MAY establish additional technical requirements to address:

- Programming language conventions.
- Framework-specific practices.
- Industry-specific regulations.
- Hardware limitations.
- Performance requirements.
- Domain-specific safety requirements.
- Specialized testing and validation procedures.

Additional project-specific standards SHOULD complement these guidelines rather than contradict their fundamental principles.

## 20.3. Exceptions

Deviations from mandatory guidelines MUST be justified.

Significant exceptions SHOULD be documented with:

- The guideline being deviated from.
- The reason for the deviation.
- Potential consequences and risks.
- Mitigation measures, where applicable.
- Relevant approval or decision references.

Architectural or technical exceptions with substantial consequences SHOULD be recorded in an ADR.

## 20.4. Review & Evolution

These guidelines SHOULD be reviewed periodically to account for:

- Changes in established software engineering practices.
- Emerging security threats.
- Changes in relevant standards.
- Significant improvements in development tooling.
- Lessons learned from completed projects.

Changes to this document MUST be deliberate and version-controlled.

---

# 21. References & Industry Standards

The following references provide foundations and further guidance for the practices described in this document.

| Reference                     | Subject                                            |
| ----------------------------- | -------------------------------------------------- |
| ISO/IEC 12207                 | Software life cycle processes.                     |
| ISO/IEC 25010                 | Software and systems quality models.               |
| ISO/IEC/IEEE 29148            | Requirements engineering.                          |
| ISO/IEC 5055                  | Automated source code quality measurement.         |
| ISO/IEC 27001                 | Information security management systems.           |
| ISO/IEC 27034                 | Application security.                              |
| ISO/IEC/IEEE 42010            | Architecture description.                          |
| OWASP ASVS                    | Application security verification.                 |
| OWASP Secure Coding Practices | Secure software development practices.             |
| SEI CERT Coding Standards     | Secure coding conventions for supported languages. |
| RFC 2119                      | Key words for interpreting normative requirements. |
| Semantic Versioning 2.0.0     | Software versioning conventions.                   |

These references are supporting resources, not a declaration of compliance with the listed standards.

---

# 22. Document Control & Revision History

## 22.1. Document Information

| Attribute        | Details                                    |
| ---------------- | ------------------------------------------ |
| Document Name    | Software Development Guidelines            |
| Abbreviation     | SDG                                        |
| Document Version | 1.0.0                                      |
| Status           | Active                                     |
| Classification   | Project-Independent Engineering Guidelines |
| Scope            | All software development projects          |
| Owner            | [Maintainer / Organization]                |
| Initial Release  | [YYYY-MM-DD]                               |
| Last Updated     | [YYYY-MM-DD]                               |

## 22.2. Revision History

| Version | Date         | Description      |
| ------- | ------------ | ---------------- |
| 1.0.0   | [YYYY-MM-DD] | Initial release. |

---

**END OF DOCUMENT**
