from typing import Literal

WebhookPortObjectionWindowOpenedEventDataTrunkTypeType1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk']

WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_TRUNK_TYPE_TYPE_1_VALUES: set[WebhookPortObjectionWindowOpenedEventDataTrunkTypeType1] = { 'residentialLine', 'teamsDirectRouting', 'trunk',  }

def check_webhook_port_objection_window_opened_event_data_trunk_type_type_1(value: str) -> WebhookPortObjectionWindowOpenedEventDataTrunkTypeType1:
    if value in WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_TRUNK_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_TRUNK_TYPE_TYPE_1_VALUES!r}")
