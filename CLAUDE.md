# Claude Code Project Instructions

## Project
Day 9 - Python Web APIs and AI Coding Workflows.

## Environment
- Python 3.12
- Use uv for dependency management.
- Use FastAPI for REST APIs.
- Use pytest for automated testing.

## Coding Standards
- Use Python type hints.
- Use dataclasses for domain models.
- Keep business logic separate from API routes.
- Use meaningful names and custom exceptions.
- Avoid unnecessary dependencies.

## Ticket Service
- Use immutable Ticket dataclass.
- Support open, in_progress, resolved, and closed statuses.
- Validate ticket titles and priorities.
- Allow only sequential status transitions.
- Handle missing tickets appropriately.

## Safety Rules
- Explain the plan before modifying files.
- Ask for approval before making changes.
- Modify only approved files.
- Review git diff after changes.
- Run automated tests after changes.
- Never fabricate test results.
