from typing import Literal

WebhookPortActionRequiredEventDataWaitingOn = Literal['wholesaler']

WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_WAITING_ON_VALUES: set[WebhookPortActionRequiredEventDataWaitingOn] = { 'wholesaler',  }

def check_webhook_port_action_required_event_data_waiting_on(value: str) -> WebhookPortActionRequiredEventDataWaitingOn:
    if value in WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_WAITING_ON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_WAITING_ON_VALUES!r}")
