from typing import Literal

TicketMessageKind = Literal['event', 'reply']

TICKET_MESSAGE_KIND_VALUES: set[TicketMessageKind] = { 'event', 'reply',  }

def check_ticket_message_kind(value: str) -> TicketMessageKind:
    if value in TICKET_MESSAGE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_MESSAGE_KIND_VALUES!r}")
