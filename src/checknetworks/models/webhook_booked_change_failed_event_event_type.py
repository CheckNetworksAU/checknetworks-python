from typing import Literal

WebhookBookedChangeFailedEventEventType = Literal['bookedChange.failed']

WEBHOOK_BOOKED_CHANGE_FAILED_EVENT_EVENT_TYPE_VALUES: set[WebhookBookedChangeFailedEventEventType] = { 'bookedChange.failed',  }

def check_webhook_booked_change_failed_event_event_type(value: str) -> WebhookBookedChangeFailedEventEventType:
    if value in WEBHOOK_BOOKED_CHANGE_FAILED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BOOKED_CHANGE_FAILED_EVENT_EVENT_TYPE_VALUES!r}")
