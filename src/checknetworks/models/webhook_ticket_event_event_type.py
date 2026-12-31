from typing import Literal

WebhookTicketEventEventType = Literal['ticket.complaintAssistanceUpdated', 'ticket.created', 'ticket.csatSubmitted', 'ticket.informationRequired', 'ticket.passedToPlatform', 'ticket.quote.offered', 'ticket.replied', 'ticket.statusChanged']

WEBHOOK_TICKET_EVENT_EVENT_TYPE_VALUES: set[WebhookTicketEventEventType] = { 'ticket.complaintAssistanceUpdated', 'ticket.created', 'ticket.csatSubmitted', 'ticket.informationRequired', 'ticket.passedToPlatform', 'ticket.quote.offered', 'ticket.replied', 'ticket.statusChanged',  }

def check_webhook_ticket_event_event_type(value: str) -> WebhookTicketEventEventType:
    if value in WEBHOOK_TICKET_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TICKET_EVENT_EVENT_TYPE_VALUES!r}")
