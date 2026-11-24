from typing import Literal

WebhookPortActionRequiredEventDataDirection = Literal['in', 'out']

WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_DIRECTION_VALUES: set[WebhookPortActionRequiredEventDataDirection] = { 'in', 'out',  }

def check_webhook_port_action_required_event_data_direction(value: str) -> WebhookPortActionRequiredEventDataDirection:
    if value in WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_DIRECTION_VALUES!r}")
