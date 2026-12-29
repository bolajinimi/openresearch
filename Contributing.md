# Contributing to Quisentrax

Thank you for your interest in contributing to Quisentrax!

We welcome bug reports, feature proposals, documentation improvements, tests, and code contributions.

## 1. Before You Start

- Check existing issues before opening a new one.
- For substantial changes, open an issue to discuss the proposed approach first.
- Avoid duplicating work already assigned to another contributor.

## 2. Development Setup

Follow [DEVELOPMENT.md](DEVELOPMENT.md) to install dependencies and configure your local environment.

## 3. Branching Strategy

Create branches from the latest `main`.

Use descriptive branch names:

| Type | Example |
| --- | --- |
| Feature | `feature/OR-001-project-setup` |
| Bug fix | `fix/OR-005-ingestion-error` |
| Documentation | `docs/update-readme` |
| Maintenance | `chore/update-dependencies` |

Do not commit directly to `main`.

## 4. Making Changes

- Keep changes focused and reasonably small.
- Follow the existing project architecture.
- Add or update tests for behavior changes.
- Update documentation where necessary.
- Avoid introducing dependencies without a clear justification.
- Never commit credentials, `.env` files, or sensitive data.

## 5. Code Quality

Before opening a pull request, run:

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

All relevant checks should pass.

## 6. Commit Messages

Use conventional commit prefixes where practical:

- `feat:` New functionality
- `fix:` Bug fixes
- `docs:` Documentation
- `test:` Test changes
- `refactor:` Code restructuring
- `chore:` Maintenance

Examples:

```text
feat: add research project management
fix: handle invalid source URLs
docs: update development guide
test: add ingestion service tests
```

## 7. Pull Requests

Submit pull requests against `main`.

A good pull request should:

1. Have a clear, descriptive title.
2. Explain the motivation and implementation.
3. Reference the related issue.
4. Include appropriate tests.
5. Include documentation changes where needed.
6. Pass required CI checks.
7. Address reviewer feedback.

Use GitHub closing keywords where appropriate:

```text
Closes #123
```

This automatically closes the referenced issue when the PR is merged into the repository's default branch.

## 8. Review Process

Maintainers review contributions for:

- Correctness and acceptance criteria.
- Architecture and maintainability.
- Security and privacy implications.
- Test coverage.
- Performance where relevant.
- Documentation quality.

Contributors should address requested changes before approval and merge.

## 9. Questions and Discussions

If you're unsure about an implementation, open an issue or ask for clarification before committing to a significant architectural decision.

We value thoughtful discussion and collaborative engineering.

Thank you for helping build Quisentrax!
