from typing import Literal

WebhookVpnUserOrderDroppedEventEventType = Literal['vpn.userOrderDropped']

WEBHOOK_VPN_USER_ORDER_DROPPED_EVENT_EVENT_TYPE_VALUES: set[WebhookVpnUserOrderDroppedEventEventType] = { 'vpn.userOrderDropped',  }

def check_webhook_vpn_user_order_dropped_event_event_type(value: str) -> WebhookVpnUserOrderDroppedEventEventType:
    if value in WEBHOOK_VPN_USER_ORDER_DROPPED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VPN_USER_ORDER_DROPPED_EVENT_EVENT_TYPE_VALUES!r}")
