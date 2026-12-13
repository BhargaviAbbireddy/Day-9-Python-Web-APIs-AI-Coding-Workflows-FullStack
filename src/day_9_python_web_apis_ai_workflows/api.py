
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from day_9_python_web_apis_ai_workflows.tickets import (
    Status,
    TicketService,
    MemoryRepository,
    TicketNotFoundError,
    InvalidTicketError,
    InvalidStatusTransitionError,
)

app = FastAPI(
    title="Day 9 Ticket Management API",
    description="REST API for managing support tickets",
    version="1.0.0",
)

service = TicketService(MemoryRepository())


class TicketCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = ""
    priority: str = "medium"


class StatusUpdate(BaseModel):
    status: Status


def ticket_response(ticket):
    return {
        "id": ticket.id,
        "title": ticket.title,
        "description": ticket.description,
        "priority": ticket.priority,
        "status": ticket.status.value,
    }


@app.post("/tickets", status_code=status.HTTP_201_CREATED)
def create_ticket(data: TicketCreate):
    try:
        ticket = service.create(
            data.title,
            data.description,
            data.priority,
        )
        return ticket_response(ticket)
    except InvalidTicketError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@app.get("/tickets")
def list_tickets(
    ticket_status: Status | None = None,
    priority: str | None = None,
):
    return [
        ticket_response(ticket)
        for ticket in service.filter_tickets(ticket_status, priority)
    ]


@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):
    ticket = service.repository.get(ticket_id)

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return ticket_response(ticket)


@app.put("/tickets/{ticket_id}/status")
def update_ticket_status(ticket_id: int, data: StatusUpdate):
    try:
        ticket = service.update_status(ticket_id, data.status)
        return ticket_response(ticket)
    except TicketNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except InvalidStatusTransitionError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@app.delete("/tickets/{ticket_id}", status_code=204)
def delete_ticket(ticket_id: int):
    try:
        service.delete_ticket(ticket_id)
        return None
    except TicketNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
