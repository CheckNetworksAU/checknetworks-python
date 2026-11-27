from typing import Literal

WebhookTrunkEventDataServiceType = Literal['voice']

WEBHOOK_TRUNK_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookTrunkEventDataServiceType] = { 'voice',  }

def check_webhook_trunk_event_data_service_type(value: str) -> WebhookTrunkEventDataServiceType:
    if value in WEBHOOK_TRUNK_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRUNK_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
