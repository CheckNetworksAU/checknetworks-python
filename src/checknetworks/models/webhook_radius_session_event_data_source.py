from typing import Literal

WebhookRadiusSessionEventDataSource = Literal['opticomm']

WEBHOOK_RADIUS_SESSION_EVENT_DATA_SOURCE_VALUES: set[WebhookRadiusSessionEventDataSource] = { 'opticomm',  }

def check_webhook_radius_session_event_data_source(value: str) -> WebhookRadiusSessionEventDataSource:
    if value in WEBHOOK_RADIUS_SESSION_EVENT_DATA_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_RADIUS_SESSION_EVENT_DATA_SOURCE_VALUES!r}")
