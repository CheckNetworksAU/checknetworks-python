from typing import Literal

WebhookServiceHandoffEventDataChange = Literal['applied', 'failed', 'live']

WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_CHANGE_VALUES: set[WebhookServiceHandoffEventDataChange] = { 'applied', 'failed', 'live',  }

def check_webhook_service_handoff_event_data_change(value: str) -> WebhookServiceHandoffEventDataChange:
    if value in WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_CHANGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_CHANGE_VALUES!r}")
