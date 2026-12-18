from typing import Literal

WebhookOrderEventDataTrunkTypeType2Type1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk']

WEBHOOK_ORDER_EVENT_DATA_TRUNK_TYPE_TYPE_2_TYPE_1_VALUES: set[WebhookOrderEventDataTrunkTypeType2Type1] = { 'residentialLine', 'teamsDirectRouting', 'trunk',  }

def check_webhook_order_event_data_trunk_type_type_2_type_1(value: str) -> WebhookOrderEventDataTrunkTypeType2Type1:
    if value in WEBHOOK_ORDER_EVENT_DATA_TRUNK_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_TRUNK_TYPE_TYPE_2_TYPE_1_VALUES!r}")
