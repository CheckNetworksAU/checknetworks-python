from typing import Literal

WebhookNumberEventEventType = Literal['number.assigned', 'number.reactivated', 'number.released', 'number.suspended', 'number.unassigned']

WEBHOOK_NUMBER_EVENT_EVENT_TYPE_VALUES: set[WebhookNumberEventEventType] = { 'number.assigned', 'number.reactivated', 'number.released', 'number.suspended', 'number.unassigned',  }

def check_webhook_number_event_event_type(value: str) -> WebhookNumberEventEventType:
    if value in WEBHOOK_NUMBER_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_NUMBER_EVENT_EVENT_TYPE_VALUES!r}")
