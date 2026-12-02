from typing import Literal

WebhookVpnUserEventEventType = Literal['vpn.userReady', 'vpn.userRemoved']

WEBHOOK_VPN_USER_EVENT_EVENT_TYPE_VALUES: set[WebhookVpnUserEventEventType] = { 'vpn.userReady', 'vpn.userRemoved',  }

def check_webhook_vpn_user_event_event_type(value: str) -> WebhookVpnUserEventEventType:
    if value in WEBHOOK_VPN_USER_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VPN_USER_EVENT_EVENT_TYPE_VALUES!r}")
