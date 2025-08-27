# Data Flow Diagram Generation

This document outlines the process for auto-generating data flow diagrams from the project's Pydantic models and skill manifests.

## 1. Goal

The primary goal is to create a visual, always-up-to-date representation of how data flows between agents and skills. This enhances our ability to reason about the architecture, onboard new developers (human or AI), and identify potential bottlenecks or integration issues.

## 2. Tooling

We will use a combination of Python scripting and the **Graphviz** library to generate the diagrams.

- **`pydantic`**: To introspect the data models.
- **`graphviz`**: To render the directed graphs.
- **`json`**: To parse the `manifest.json` files.

A new development dependency will be added to `pyproject.toml`:
```toml
[project.optional-dependencies]
dev = [
    # ... existing dependencies
    "graphviz>=0.20.1",
]
```

## 3. Process

A Python script (`scripts/generate_diagrams.py`) will be created to perform the following steps:

1.  **Scan for Models**: Recursively scan the `src/agentic_news/models/` directory to find all Pydantic models.
2.  **Scan for Skills**: Scan the `skills/` directory to find all `manifest.json` files.
3.  **Build the Graph**:
    -   Create a new directed graph using Graphviz.
    -   For each Pydantic model, create a `node` with a shape representing a data structure (e.g., a record shape).
    -   For each skill, create a `node` with a shape representing a process (e.g., an ellipse).
    -   Parse the `parameters` and `output` sections of each skill's manifest.
    -   Create `edges` from the input data models to the skill process.
    -   Create `edges` from the skill process to the output data models.
4.  **Render the Diagram**:
    -   Render the graph to a file (e.g., `docs/architecture/data_flow.svg`).
    -   The SVG format is chosen because it's a vector format that scales well and can be easily embedded in Markdown.

## 4. Diagram Conventions

-   **Data Models**: Rectangular nodes with field names and types.
-   **Skills/Agents**: Elliptical or diamond-shaped nodes.
-   **Edges**: Arrows indicating the direction of data flow, labeled with the data model name.
-   **Colors**: Use different colors to represent different domains (e.g., raw data, processed data, agent commands).

## 5. Automation

This script will be integrated into our development workflow:

-   **Pre-commit Hook**: A pre-commit hook can be added to automatically re-generate the diagram whenever a model or manifest file changes, ensuring it's always in sync.
-   **CI/CD Pipeline**: The CI/CD pipeline will run the script to verify that the committed diagram is up-to-date, failing the build if it's not.

## 6. Example Output

The script would generate a diagram similar to this conceptual example:

```mermaid
graph TD
    subgraph "Data Ingestion"
        A[RSS_Feed_Item] --> B{RSS_Agent};
        C[Web_Page_Content] --> D{Web_Scraper_Agent};
    end

    subgraph "Orchestration"
        B --> E{Orchestrator};
        D --> E;
    end

    subgraph "Processing & Storage"
        E --> F[Processed_Article];
        F --> G[Azure_Blob_Storage];
    end

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#f9f,stroke:#333,stroke-width:2px
    style F fill:#ccf,stroke:#333,stroke-width:2px
```

This auto-generated diagram will be embedded in the main architecture documentation to provide a living view of the system's data architecture.
