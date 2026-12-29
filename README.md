# Quisentrax

**Open Intelligence. Evidence-Driven Discovery.**

Quisentrax is an open-source AI research and data intelligence platform designed to collect, process, organize, analyze, and synthesize information into structured, evidence-backed insights.

It combines data engineering, retrieval-augmented generation (RAG), and agentic AI workflows to transform fragmented information into reliable, traceable knowledge.

> **Project status:** Early development. The initial Python and FastAPI foundation is under construction. Capabilities described in the roadmap are planned, not necessarily implemented.

## Vision

Build an extensible, self-hostable intelligence platform supporting the complete research lifecycle:

1. Define research questions and objectives.
2. Discover and collect information from permitted web sources, documents, and APIs.
3. Extract, normalize, deduplicate, and preserve source material.
4. Organize information for keyword and semantic retrieval.
5. Analyze evidence, identify patterns, contradictions, and knowledge gaps.
6. Generate structured reports with traceable citations.

## Core Capabilities

Planned capabilities include:

- **Data acquisition:** Web crawling, URL ingestion, document processing, and external API integrations.
- **Data processing:** Extraction, normalization, deduplication, and metadata enrichment.
- **Knowledge management:** Persistent source storage, provenance tracking, and document organization.
- **Semantic retrieval:** Embeddings, vector search, and retrieval-augmented generation (RAG).
- **Agentic research:** AI agents for planning, investigation, analysis, and synthesis.
- **Evidence verification:** Source-grounded answers and citation generation.
- **Multi-agent orchestration:** Specialized agents collaborating on complex research tasks.
- **Extensibility:** Model Context Protocol (MCP) integrations and external tools.
- **Evaluation and observability:** Measuring research quality, agent performance, and system reliability.

## Architecture Principles

- **Evidence first:** Important claims should be traceable to supporting sources.
- **Transparency:** Research processes and intermediate results should be inspectable.
- **Human control:** Users remain in control of research scope and consequential actions.
- **Modularity:** Components should have clear responsibilities and interfaces.
- **Deterministic processing:** Use conventional software for predictable data transformations and LLMs where reasoning adds value.
- **Provider independence:** Avoid unnecessary dependence on a single LLM provider.
- **Self-hostability:** Prioritize accessible local development and deployment.

## Technology Stack

| Layer | Technology |
| --- | --- |
| Language | Python |
| Package management | uv |
| API | FastAPI |
| Validation | Pydantic |
| ORM | SQLModel / SQLAlchemy |
| Migrations | Alembic |
| Database | PostgreSQL |
| Vector search | pgvector |
| Background processing | Redis and Python task queue |
| AI orchestration | To be evaluated |
| Testing | Pytest |
| Linting and formatting | Ruff |

Technology choices may evolve as requirements are validated.

## Getting Started

See [DEVELOPMENT.md](DEVELOPMENT.md) for prerequisites, environment setup, running the application, and development commands.

## Development Roadmap

1. **Platform foundation:** API, configuration, database, migrations, and project management.
2. **Data acquisition:** Source management, URL fetching, and document ingestion.
3. **Processing pipeline:** Extraction, normalization, deduplication, and provenance.
4. **Knowledge and retrieval:** Chunking, embeddings, vector search, and RAG.
5. **Research workflows:** Planning, evidence synthesis, verification, and report generation.
6. **Advanced AI capabilities:** Multi-agent collaboration, MCP integrations, evaluation, observability, and workflow improvement.

## Contributing

We welcome contributions!

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes.

For engineering setup and architecture conventions, see [DEVELOPMENT.md](DEVELOPMENT.md).

## Responsible Data Collection

Quisentrax is intended to collect and process information responsibly.

Users and deployments must respect applicable laws, copyright, website terms, robots directives, rate limits, privacy requirements, and source-specific access restrictions.

The platform must not be used to bypass authentication, paywalls, or technical access controls.

## License

Quisentrax is licensed under the Apache License 2.0. See [LICENSE](LICENSE) for details.
