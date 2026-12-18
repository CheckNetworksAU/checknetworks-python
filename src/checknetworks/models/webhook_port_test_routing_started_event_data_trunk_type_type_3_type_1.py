from typing import Literal

WebhookPortTestRoutingStartedEventDataTrunkTypeType3Type1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk']

WEBHOOK_PORT_TEST_ROUTING_STARTED_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES: set[WebhookPortTestRoutingStartedEventDataTrunkTypeType3Type1] = { 'residentialLine', 'teamsDirectRouting', 'trunk',  }

def check_webhook_port_test_routing_started_event_data_trunk_type_type_3_type_1(value: str) -> WebhookPortTestRoutingStartedEventDataTrunkTypeType3Type1:
    if value in WEBHOOK_PORT_TEST_ROUTING_STARTED_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_TEST_ROUTING_STARTED_EVENT_DATA_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES!r}")
