from typing import Literal

WebhookTrunkPlanChangeEventDataPreviousTypeType3Type1 = Literal['payg', 'ultimate']

WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_PREVIOUS_TYPE_TYPE_3_TYPE_1_VALUES: set[WebhookTrunkPlanChangeEventDataPreviousTypeType3Type1] = { 'payg', 'ultimate',  }

def check_webhook_trunk_plan_change_event_data_previous_type_type_3_type_1(value: str) -> WebhookTrunkPlanChangeEventDataPreviousTypeType3Type1:
    if value in WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_PREVIOUS_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_PREVIOUS_TYPE_TYPE_3_TYPE_1_VALUES!r}")
