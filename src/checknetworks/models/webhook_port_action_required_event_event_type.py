from typing import Literal

WebhookPortActionRequiredEventEventType = Literal['port.actionRequired']

WEBHOOK_PORT_ACTION_REQUIRED_EVENT_EVENT_TYPE_VALUES: set[WebhookPortActionRequiredEventEventType] = { 'port.actionRequired',  }

def check_webhook_port_action_required_event_event_type(value: str) -> WebhookPortActionRequiredEventEventType:
    if value in WEBHOOK_PORT_ACTION_REQUIRED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_ACTION_REQUIRED_EVENT_EVENT_TYPE_VALUES!r}")
