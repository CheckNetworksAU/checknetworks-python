from typing import Literal

WebhookPrivateNetworkSiteEventEventType = Literal['privateNetwork.siteChanged']

WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_EVENT_TYPE_VALUES: set[WebhookPrivateNetworkSiteEventEventType] = { 'privateNetwork.siteChanged',  }

def check_webhook_private_network_site_event_event_type(value: str) -> WebhookPrivateNetworkSiteEventEventType:
    if value in WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_EVENT_TYPE_VALUES!r}")
