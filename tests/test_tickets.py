
import pytest

from day_9_python_web_apis_ai_workflows.tickets import (
    Status,
    Ticket,
    MemoryRepository,
    TicketService,
    InvalidTicketError,
    TicketNotFoundError,
    InvalidStatusTransitionError,
)


@pytest.fixture
def service():
    return TicketService(MemoryRepository())


def test_create_ticket(service):
    ticket = service.create("Login issue")

    assert ticket.id == 1
    assert ticket.title == "Login issue"
    assert ticket.status == Status.OPEN


def test_create_ticket_with_details(service):
    ticket = service.create("Network issue", "Internet is slow", "high")

    assert ticket.description == "Internet is slow"
    assert ticket.priority == "high"


def test_create_ticket_trims_title(service):
    ticket = service.create("  Printer issue  ")

    assert ticket.title == "Printer issue"


def test_create_ticket_rejects_blank_title(service):
    with pytest.raises(InvalidTicketError):
        service.create("   ")


def test_create_ticket_rejects_invalid_priority(service):
    with pytest.raises(InvalidTicketError):
        service.create("Login issue", priority="urgent")


def test_list_tickets(service):
    service.create("Ticket 1")
    service.create("Ticket 2")

    assert len(service.list_tickets()) == 2


def test_filter_tickets_by_status(service):
    first = service.create("Ticket 1")
    service.create("Ticket 2")

    service.update_status(first.id, Status.IN_PROGRESS)

    result = service.filter_tickets(status=Status.OPEN)

    assert len(result) == 1
    assert result[0].title == "Ticket 2"


def test_filter_tickets_by_priority(service):
    service.create("Low priority", priority="low")
    service.create("High priority", priority="high")

    result = service.filter_tickets(priority="high")

    assert len(result) == 1
    assert result[0].title == "High priority"


def test_valid_status_transitions(service):
    ticket = service.create("Login issue")

    ticket = service.update_status(ticket.id, Status.IN_PROGRESS)
    assert ticket.status == Status.IN_PROGRESS

    ticket = service.update_status(ticket.id, Status.RESOLVED)
    assert ticket.status == Status.RESOLVED

    ticket = service.update_status(ticket.id, Status.CLOSED)
    assert ticket.status == Status.CLOSED


def test_invalid_status_transition(service):
    ticket = service.create("Login issue")

    with pytest.raises(InvalidStatusTransitionError):
        service.update_status(ticket.id, Status.CLOSED)


def test_missing_ticket(service):
    with pytest.raises(TicketNotFoundError):
        service.update_status(999, Status.IN_PROGRESS)


def test_ticket_is_immutable(service):
    ticket = service.create("Login issue")

    with pytest.raises(AttributeError):
        ticket.title = "Changed title"


def test_delete_ticket(service):
    ticket = service.create("Delete Test")

    service.delete_ticket(ticket.id)

    assert service.list_tickets() == []


def test_delete_missing_ticket(service):
    with pytest.raises(TicketNotFoundError):
        service.delete_ticket(999)
