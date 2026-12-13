
from dataclasses import dataclass, replace
from enum import Enum
from typing import Protocol


class Status(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"


class TicketError(Exception):
    """Base exception for ticket service errors."""


class TicketNotFoundError(TicketError):
    """Raised when a ticket does not exist."""


class InvalidTicketError(TicketError):
    """Raised when ticket data is invalid."""


class InvalidStatusTransitionError(TicketError):
    """Raised when a status transition is not allowed."""


@dataclass(frozen=True)
class Ticket:
    id: int
    title: str
    description: str
    priority: str
    status: Status = Status.OPEN


class Repository(Protocol):
    def save(self, ticket: Ticket) -> None:
        ...

    def get(self, ticket_id: int) -> Ticket | None:
        ...

    def list_all(self) -> list[Ticket]:
        ...

    def delete(self, ticket_id: int) -> bool:
        ...


class MemoryRepository:
    def __init__(self) -> None:
        self._tickets: dict[int, Ticket] = {}

    def save(self, ticket: Ticket) -> None:
        self._tickets[ticket.id] = ticket

    def get(self, ticket_id: int) -> Ticket | None:
        return self._tickets.get(ticket_id)

    def list_all(self) -> list[Ticket]:
        return list(self._tickets.values())

    def delete(self, ticket_id: int) -> bool:
        if ticket_id not in self._tickets:
            return False

        del self._tickets[ticket_id]
        return True


class TicketService:
    VALID_PRIORITIES = {"low", "medium", "high"}

    TRANSITIONS = {
        Status.OPEN: Status.IN_PROGRESS,
        Status.IN_PROGRESS: Status.RESOLVED,
        Status.RESOLVED: Status.CLOSED,
    }

    def __init__(self, repository: Repository) -> None:
        self.repository = repository
        self._next_id = 1

    def create(
        self,
        title: str,
        description: str = "",
        priority: str = "medium",
    ) -> Ticket:
        if not title or not title.strip():
            raise InvalidTicketError("Ticket title cannot be blank.")

        if priority not in self.VALID_PRIORITIES:
            raise InvalidTicketError("Invalid priority.")

        ticket = Ticket(
            id=self._next_id,
            title=title.strip(),
            description=description,
            priority=priority,
        )

        self.repository.save(ticket)
        self._next_id += 1
        return ticket

    def list_tickets(self) -> list[Ticket]:
        return self.repository.list_all()

    def filter_tickets(
        self,
        status: Status | None = None,
        priority: str | None = None,
    ) -> list[Ticket]:
        tickets = self.repository.list_all()

        if status is not None:
            tickets = [
                ticket for ticket in tickets
                if ticket.status == status
            ]

        if priority is not None:
            tickets = [
                ticket for ticket in tickets
                if ticket.priority == priority
            ]

        return tickets

    def update_status(
        self,
        ticket_id: int,
        new_status: Status,
    ) -> Ticket:
        ticket = self.repository.get(ticket_id)

        if ticket is None:
            raise TicketNotFoundError(
                f"Ticket {ticket_id} not found."
            )

        expected_status = self.TRANSITIONS.get(ticket.status)

        if expected_status != new_status:
            raise InvalidStatusTransitionError(
                f"Cannot change status from {ticket.status.value} "
                f"to {new_status.value}."
            )

        updated_ticket = replace(ticket, status=new_status)
        self.repository.save(updated_ticket)
        return updated_ticket

    def delete_ticket(self, ticket_id: int) -> None:
        deleted = self.repository.delete(ticket_id)

        if not deleted:
            raise TicketNotFoundError(
                f"Ticket {ticket_id} not found."
            )
