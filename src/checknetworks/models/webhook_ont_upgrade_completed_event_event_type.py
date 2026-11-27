from typing import Literal

WebhookOntUpgradeCompletedEventEventType = Literal['ontUpgrade.completed']

WEBHOOK_ONT_UPGRADE_COMPLETED_EVENT_EVENT_TYPE_VALUES: set[WebhookOntUpgradeCompletedEventEventType] = { 'ontUpgrade.completed',  }

def check_webhook_ont_upgrade_completed_event_event_type(value: str) -> WebhookOntUpgradeCompletedEventEventType:
    if value in WEBHOOK_ONT_UPGRADE_COMPLETED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ONT_UPGRADE_COMPLETED_EVENT_EVENT_TYPE_VALUES!r}")
