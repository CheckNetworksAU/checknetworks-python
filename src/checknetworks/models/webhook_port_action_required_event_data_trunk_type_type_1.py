from typing import Literal

WebhookPortActionRequiredEventDataTrunkTypeType1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk']

WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_TRUNK_TYPE_TYPE_1_VALUES: set[WebhookPortActionRequiredEventDataTrunkTypeType1] = { 'residentialLine', 'teamsDirectRouting', 'trunk',  }

def check_webhook_port_action_required_event_data_trunk_type_type_1(value: str) -> WebhookPortActionRequiredEventDataTrunkTypeType1:
    if value in WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_TRUNK_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_TRUNK_TYPE_TYPE_1_VALUES!r}")
