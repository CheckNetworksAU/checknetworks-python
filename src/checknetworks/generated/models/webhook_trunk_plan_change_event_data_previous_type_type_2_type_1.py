from typing import Literal

WebhookTrunkPlanChangeEventDataPreviousTypeType2Type1 = Literal['payg', 'ultimate']

WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_PREVIOUS_TYPE_TYPE_2_TYPE_1_VALUES: set[WebhookTrunkPlanChangeEventDataPreviousTypeType2Type1] = { 'payg', 'ultimate',  }

def check_webhook_trunk_plan_change_event_data_previous_type_type_2_type_1(value: str) -> WebhookTrunkPlanChangeEventDataPreviousTypeType2Type1:
    if value in WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_PREVIOUS_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_DATA_PREVIOUS_TYPE_TYPE_2_TYPE_1_VALUES!r}")
