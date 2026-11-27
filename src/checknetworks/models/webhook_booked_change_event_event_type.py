from typing import Literal

WebhookBookedChangeEventEventType = Literal['bookedChange.applied', 'bookedChange.cancelled']

WEBHOOK_BOOKED_CHANGE_EVENT_EVENT_TYPE_VALUES: set[WebhookBookedChangeEventEventType] = { 'bookedChange.applied', 'bookedChange.cancelled',  }

def check_webhook_booked_change_event_event_type(value: str) -> WebhookBookedChangeEventEventType:
    if value in WEBHOOK_BOOKED_CHANGE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BOOKED_CHANGE_EVENT_EVENT_TYPE_VALUES!r}")
