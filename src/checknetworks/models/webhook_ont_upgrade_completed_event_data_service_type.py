from typing import Literal

WebhookOntUpgradeCompletedEventDataServiceType = Literal['data']

WEBHOOK_ONT_UPGRADE_COMPLETED_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookOntUpgradeCompletedEventDataServiceType] = { 'data',  }

def check_webhook_ont_upgrade_completed_event_data_service_type(value: str) -> WebhookOntUpgradeCompletedEventDataServiceType:
    if value in WEBHOOK_ONT_UPGRADE_COMPLETED_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ONT_UPGRADE_COMPLETED_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
