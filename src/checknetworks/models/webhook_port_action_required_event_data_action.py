from typing import Literal

WebhookPortActionRequiredEventDataAction = Literal['enterVerificationCode', 'openPort']

WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_ACTION_VALUES: set[WebhookPortActionRequiredEventDataAction] = { 'enterVerificationCode', 'openPort',  }

def check_webhook_port_action_required_event_data_action(value: str) -> WebhookPortActionRequiredEventDataAction:
    if value in WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_ACTION_REQUIRED_EVENT_DATA_ACTION_VALUES!r}")
