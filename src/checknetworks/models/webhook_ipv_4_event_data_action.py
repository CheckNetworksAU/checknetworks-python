from typing import Literal

WebhookIpv4EventDataAction = Literal['add', 'remove']

WEBHOOK_IPV_4_EVENT_DATA_ACTION_VALUES: set[WebhookIpv4EventDataAction] = { 'add', 'remove',  }

def check_webhook_ipv_4_event_data_action(value: str) -> WebhookIpv4EventDataAction:
    if value in WEBHOOK_IPV_4_EVENT_DATA_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_IPV_4_EVENT_DATA_ACTION_VALUES!r}")
