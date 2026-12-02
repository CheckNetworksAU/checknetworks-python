from typing import Literal

WebhookPortTestRoutingStartedEventEventType = Literal['port.testRoutingStarted']

WEBHOOK_PORT_TEST_ROUTING_STARTED_EVENT_EVENT_TYPE_VALUES: set[WebhookPortTestRoutingStartedEventEventType] = { 'port.testRoutingStarted',  }

def check_webhook_port_test_routing_started_event_event_type(value: str) -> WebhookPortTestRoutingStartedEventEventType:
    if value in WEBHOOK_PORT_TEST_ROUTING_STARTED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_TEST_ROUTING_STARTED_EVENT_EVENT_TYPE_VALUES!r}")
