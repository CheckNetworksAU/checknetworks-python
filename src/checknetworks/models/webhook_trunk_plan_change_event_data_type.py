from typing import Literal

WebhookTrunkPlanChangeEventDataType = Literal['payg', 'ultimate']

WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_TYPE_VALUES: set[WebhookTrunkPlanChangeEventDataType] = { 'payg', 'ultimate',  }

def check_webhook_trunk_plan_change_event_data_type(value: str) -> WebhookTrunkPlanChangeEventDataType:
    if value in WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_TYPE_VALUES!r}")
