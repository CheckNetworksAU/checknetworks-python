from typing import Literal

WebhookTicketEventDataUpdate = Literal['acknowledged', 'proposedResolution', 'timeframe']

WEBHOOK_TICKET_EVENT_DATA_UPDATE_VALUES: set[WebhookTicketEventDataUpdate] = { 'acknowledged', 'proposedResolution', 'timeframe',  }

def check_webhook_ticket_event_data_update(value: str) -> WebhookTicketEventDataUpdate:
    if value in WEBHOOK_TICKET_EVENT_DATA_UPDATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TICKET_EVENT_DATA_UPDATE_VALUES!r}")
