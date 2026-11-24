from typing import Literal

WebhookRadiusSessionEventEventType = Literal['data.radius.sessionRetrieved']

WEBHOOK_RADIUS_SESSION_EVENT_EVENT_TYPE_VALUES: set[WebhookRadiusSessionEventEventType] = { 'data.radius.sessionRetrieved',  }

def check_webhook_radius_session_event_event_type(value: str) -> WebhookRadiusSessionEventEventType:
    if value in WEBHOOK_RADIUS_SESSION_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_RADIUS_SESSION_EVENT_EVENT_TYPE_VALUES!r}")
