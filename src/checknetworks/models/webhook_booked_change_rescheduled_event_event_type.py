from typing import Literal

WebhookBookedChangeRescheduledEventEventType = Literal['bookedChange.rescheduled']

WEBHOOK_BOOKED_CHANGE_RESCHEDULED_EVENT_EVENT_TYPE_VALUES: set[WebhookBookedChangeRescheduledEventEventType] = { 'bookedChange.rescheduled',  }

def check_webhook_booked_change_rescheduled_event_event_type(value: str) -> WebhookBookedChangeRescheduledEventEventType:
    if value in WEBHOOK_BOOKED_CHANGE_RESCHEDULED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BOOKED_CHANGE_RESCHEDULED_EVENT_EVENT_TYPE_VALUES!r}")
