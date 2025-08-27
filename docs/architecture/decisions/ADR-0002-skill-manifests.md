# ADR-0002: Skill Manifests for Enhanced Discoverability

### Status
Accepted

### Date
2025-08-26

### Context
To optimize for human-agent and agent-agent collaboration, we need a standardized, machine-readable way for any participant (human or AI) to discover and understand the capabilities of available skills. Relying solely on code comments or separate documentation makes automated discovery and validation difficult.

### Decision
Implement a `manifest.json` file for every skill within the project. This manifest will serve as a declarative contract, explicitly defining the skill's metadata, parameters, dependencies, and operational boundaries.

**Manifest Structure:**
- **`name`**: Unique identifier for the skill.
- **`description`**: Human-readable summary of the skill's purpose.
- **`version`**: Semantic versioning for the skill.
- **`entry_point`**: The main Python file for the skill.
- **`parameters`**: An array of objects defining each input, its type, and whether it's required or secret.
- **`output`**: The expected data type and description of the skill's result.
- **`dependencies`**: Required Python packages.
- **`permissions`**: Declarative security boundaries (e.g., network access, allowed endpoints).
- **`cost`**: Estimated resource consumption (e.g., tokens, cost per run).

A `skill_template` directory will be created to serve as a golden path for developing new skills.

### Consequences

#### Positive
- **Enhanced Discoverability**: Agents and developers can programmatically find and understand skills without parsing code.
- **Improved Tooling**: Enables auto-generation of documentation, data flow diagrams, and even client code.
- **Stronger Contracts**: The manifest acts as a clear contract, making integration and testing more reliable.
- **Better Security**: Explicit permissions make it easier to enforce security policies and conduct audits.
- **Simplified Orchestration**: An orchestrator agent can use manifests to dynamically plan and validate workflows.

#### Negative
- **Increased Overhead**: Developers must maintain the `manifest.json` file in addition to the skill's code.
- **Synchronization Risk**: The manifest and the code could become out of sync if not managed carefully (mitigated by automated checks).

#### Neutral
- Requires a skill registration and discovery mechanism to be built into the orchestrator.

### Compliance
- Aligns with enterprise best practices for service-oriented architecture and API contracts.
- Supports cost optimization by making resource consumption explicit.
- Enhances security by declaring required permissions upfront.

### Implementation
1.  Create a `skill_template` directory containing a `manifest.json` and a `skill.py` template.
2.  Update the project's development guidelines to require a manifest for all new skills.
3.  Implement a "skill loader" in the orchestrator that reads these manifests to register and validate skills.
4.  Develop a script to validate that the code and manifest for a skill are in sync (e.g., checking function signatures against declared parameters).
5.  (Future) Build a tool to auto-generate a data flow diagram or documentation from the collection of manifests.

### Alternatives Considered
- **Code-based Docstrings**: Parsing Python docstrings is possible but less reliable and standardized than a dedicated JSON file.
- **Central Registry**: A single large file listing all skills would be harder to manage and could lead to merge conflicts. A decentralized, per-skill manifest is more scalable.
- **OpenAPI/Swagger Specs**: While powerful, this is too heavyweight for individual skills and better suited for larger service APIs.

### Related Decisions
- ADR-0001: Multi-Agent Architecture with Azure Agent Service
- ADR-0003: Dapr Integration for State Management and Observability (to be created)
