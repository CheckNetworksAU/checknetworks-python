from typing import Literal

WebhookPortObjectionWindowOpenedEventDataTrunkTypeType3Type1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk']

WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES: set[WebhookPortObjectionWindowOpenedEventDataTrunkTypeType3Type1] = { 'residentialLine', 'teamsDirectRouting', 'trunk',  }

def check_webhook_port_objection_window_opened_event_data_trunk_type_type_3_type_1(value: str) -> WebhookPortObjectionWindowOpenedEventDataTrunkTypeType3Type1:
    if value in WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES!r}")
