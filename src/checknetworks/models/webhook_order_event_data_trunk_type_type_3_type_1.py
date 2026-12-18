from typing import Literal

WebhookOrderEventDataTrunkTypeType3Type1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk']

WEBHOOK_ORDER_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES: set[WebhookOrderEventDataTrunkTypeType3Type1] = { 'residentialLine', 'teamsDirectRouting', 'trunk',  }

def check_webhook_order_event_data_trunk_type_type_3_type_1(value: str) -> WebhookOrderEventDataTrunkTypeType3Type1:
    if value in WEBHOOK_ORDER_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES!r}")
