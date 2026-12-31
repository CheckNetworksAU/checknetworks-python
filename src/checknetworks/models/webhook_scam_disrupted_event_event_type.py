from typing import Literal

WebhookScamDisruptedEventEventType = Literal['scam.disrupted']

WEBHOOK_SCAM_DISRUPTED_EVENT_EVENT_TYPE_VALUES: set[WebhookScamDisruptedEventEventType] = { 'scam.disrupted',  }

def check_webhook_scam_disrupted_event_event_type(value: str) -> WebhookScamDisruptedEventEventType:
    if value in WEBHOOK_SCAM_DISRUPTED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SCAM_DISRUPTED_EVENT_EVENT_TYPE_VALUES!r}")
