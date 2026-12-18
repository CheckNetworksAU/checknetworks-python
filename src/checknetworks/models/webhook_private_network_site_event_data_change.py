from typing import Literal

WebhookPrivateNetworkSiteEventDataChange = Literal['added', 'cut', 'path', 'removed', 'restored']

WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_DATA_CHANGE_VALUES: set[WebhookPrivateNetworkSiteEventDataChange] = { 'added', 'cut', 'path', 'removed', 'restored',  }

def check_webhook_private_network_site_event_data_change(value: str) -> WebhookPrivateNetworkSiteEventDataChange:
    if value in WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_DATA_CHANGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_DATA_CHANGE_VALUES!r}")
