from typing import Literal

WebhookServiceChangedEventDataChangesItemField = Literal['burstLimitMbps', 'burstPolicy', 'commitMbps', 'portSpeedMbps']

WEBHOOK_SERVICE_CHANGED_EVENT_DATA_CHANGES_ITEM_FIELD_VALUES: set[WebhookServiceChangedEventDataChangesItemField] = { 'burstLimitMbps', 'burstPolicy', 'commitMbps', 'portSpeedMbps',  }

def check_webhook_service_changed_event_data_changes_item_field(value: str) -> WebhookServiceChangedEventDataChangesItemField:
    if value in WEBHOOK_SERVICE_CHANGED_EVENT_DATA_CHANGES_ITEM_FIELD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_CHANGED_EVENT_DATA_CHANGES_ITEM_FIELD_VALUES!r}")
