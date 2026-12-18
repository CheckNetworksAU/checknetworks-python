from typing import Literal

WebhookPrivateNetworkSiteEventDataNetworkKind = Literal['manySite', 'twoSite']

WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_DATA_NETWORK_KIND_VALUES: set[WebhookPrivateNetworkSiteEventDataNetworkKind] = { 'manySite', 'twoSite',  }

def check_webhook_private_network_site_event_data_network_kind(value: str) -> WebhookPrivateNetworkSiteEventDataNetworkKind:
    if value in WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_DATA_NETWORK_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PRIVATE_NETWORK_SITE_EVENT_DATA_NETWORK_KIND_VALUES!r}")
