from typing import Literal

WebhookServiceHandoffEventDataServiceType = Literal['data']

WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookServiceHandoffEventDataServiceType] = { 'data',  }

def check_webhook_service_handoff_event_data_service_type(value: str) -> WebhookServiceHandoffEventDataServiceType:
    if value in WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
