# Day 9 – Project Instructions

## Technology Stack
- Python 3.12
- uv package manager
- FastAPI
- Uvicorn
- HTTPX
- Pytest
- Pytest-cov

## Coding Standards
- Use Python type hints.
- Use dataclasses for domain models.
- Follow modular project structure.
- Keep business logic separate from API and storage.
- Use meaningful variable and function names.
- Handle errors using custom exceptions.
- Do not add dependencies without approval.

## Ticket Service Requirements
- Implement immutable Ticket dataclass.
- Implement Status enum.
- Implement Repository Protocol.
- Implement MemoryRepository.
- Implement TicketService.
- Support create, list, filter and update_status.
- Allow only valid status transitions:
  open → in_progress → resolved → closed.
- Reject invalid transitions, missing tickets, blank titles and invalid priorities.

## Testing Commands
- uv run python -m pytest -q
- uv run python -m pytest -q --cov=tickets --cov-report=term-missing

## AI Coding Rules
- First prepare a plan.
- Wait for approval before implementation.
- Modify only approved files.
- Review Git diff after modifications.
- Run tests after implementation.
- Never fabricate test results.
