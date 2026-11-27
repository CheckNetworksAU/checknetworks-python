from typing import Literal

WebhookTrunkPlanChangeEventDataServiceType = Literal['voice']

WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookTrunkPlanChangeEventDataServiceType] = { 'voice',  }

def check_webhook_trunk_plan_change_event_data_service_type(value: str) -> WebhookTrunkPlanChangeEventDataServiceType:
    if value in WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
