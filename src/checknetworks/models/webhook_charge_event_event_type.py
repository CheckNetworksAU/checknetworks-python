from typing import Literal

WebhookChargeEventEventType = Literal['charge.raised']

WEBHOOK_CHARGE_EVENT_EVENT_TYPE_VALUES: set[WebhookChargeEventEventType] = { 'charge.raised',  }

def check_webhook_charge_event_event_type(value: str) -> WebhookChargeEventEventType:
    if value in WEBHOOK_CHARGE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_CHARGE_EVENT_EVENT_TYPE_VALUES!r}")
