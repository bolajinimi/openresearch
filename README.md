# OpenResearch

**An open-source, agentic research intelligence platform.**

OpenResearch aims to turn large volumes of information into structured, evidence-backed research. It will help people collect information from the web and documents, process and organize that information, retrieve relevant evidence, and produce transparent research reports with traceable citations.

> **Project status:** Early development / product foundation. The roadmap describes intended capabilities; not all features are implemented yet.

## Vision

Build a self-hostable, API-first platform for the research lifecycle:

1. Define a research question and objectives.
2. Discover and collect information from permitted web sources, documents, and APIs.
3. Extract, normalize, deduplicate, and store source material.
4. Organize knowledge for search and retrieval.
5. Analyze evidence, compare findings, and identify gaps or contradictions.
6. Generate structured reports with citations back to source material.

## Product principles

- **Evidence first:** important claims should be traceable to their supporting sources.
- **Transparent research:** make source material and research execution inspectable.
- **Human control:** keep users in control of scope, source selection, and consequential actions.
- **Composable architecture:** expose capabilities through clear APIs and modular components.
- **Practical AI:** use deterministic software for predictable data processing and LLMs where semantic reasoning adds value.
- **Self-hostable:** prioritize an approachable local development and deployment experience.

## Planned capabilities

- Research project and source management
- Web and document ingestion
- Extraction, normalization, and deduplication pipelines
- Persistent source storage and provenance
- Embeddings, semantic retrieval, and RAG
- Agentic research planning and execution
- Evidence verification and citation generation
- Evaluation, observability, and workflow improvement
- Extensible integrations, including MCP

These are roadmap items, not claims about the current implementation.

## Initial technology direction

The initial implementation is expected to use:

- Python and [uv](https://docs.astral.sh/uv/) for development and dependency management
- [FastAPI](https://fastapi.tiangolo.com/) and Pydantic for the API and validation
- PostgreSQL for application and source data
- SQLModel / SQLAlchemy and Alembic for persistence and migrations
- pgvector for vector search
- Trafilatura and other fit-for-purpose parsers for content extraction
- Redis-backed background processing as ingestion workloads grow
- Provider-independent LLM integrations

Specific components may change as requirements are validated.

## Development roadmap

The project is being developed incrementally:

1. **Platform foundation:** API, configuration, database, migrations, and project management.
2. **Data acquisition:** source management, URL fetching, and document ingestion.
3. **Processing pipeline:** extraction, normalization, deduplication, and provenance.
4. **Knowledge and retrieval:** chunking, embeddings, vector search, and RAG.
5. **Research workflows:** planning, evidence synthesis, verification, and report generation.
6. **Advanced capabilities:** multi-agent collaboration, MCP integrations, evaluation, and observability.

## Getting started

The project is currently in its foundation phase. Setup instructions will be added as the first runnable application and development environment are committed.

## Responsible data collection

OpenResearch is intended to collect and process information responsibly. Deployments and users must respect applicable laws, copyright, website terms, robots directives, rate limits, privacy requirements, and source-specific access restrictions. Do not use the platform to bypass authentication, paywalls, or technical access controls.

## Contributing

Contributions, bug reports, and thoughtful feature proposals will be welcome as the project becomes runnable. Until contribution guidelines are published, please open an issue to discuss substantial changes before submitting a pull request.

## License

The project license is to be finalized before the first public release. Until a license is added, no permissions beyond those granted by applicable law should be assumed.
