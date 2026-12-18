from typing import Literal

WebhookInterconnectEventDataPortState = Literal['down', 'up']

WEBHOOK_INTERCONNECT_EVENT_DATA_PORT_STATE_VALUES: set[WebhookInterconnectEventDataPortState] = { 'down', 'up',  }

def check_webhook_interconnect_event_data_port_state(value: str) -> WebhookInterconnectEventDataPortState:
    if value in WEBHOOK_INTERCONNECT_EVENT_DATA_PORT_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_INTERCONNECT_EVENT_DATA_PORT_STATE_VALUES!r}")
