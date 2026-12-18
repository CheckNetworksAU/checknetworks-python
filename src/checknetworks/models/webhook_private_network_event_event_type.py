from typing import Literal

WebhookPrivateNetworkEventEventType = Literal['privateNetwork.created', 'privateNetwork.removed']

WEBHOOK_PRIVATE_NETWORK_EVENT_EVENT_TYPE_VALUES: set[WebhookPrivateNetworkEventEventType] = { 'privateNetwork.created', 'privateNetwork.removed',  }

def check_webhook_private_network_event_event_type(value: str) -> WebhookPrivateNetworkEventEventType:
    if value in WEBHOOK_PRIVATE_NETWORK_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PRIVATE_NETWORK_EVENT_EVENT_TYPE_VALUES!r}")
