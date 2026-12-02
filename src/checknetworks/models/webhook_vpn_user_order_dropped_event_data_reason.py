from typing import Literal

WebhookVpnUserOrderDroppedEventDataReason = Literal['accountSuspended', 'endUserSuspended', 'externalRefTaken']

WEBHOOK_VPN_USER_ORDER_DROPPED_EVENT_DATA_REASON_VALUES: set[WebhookVpnUserOrderDroppedEventDataReason] = { 'accountSuspended', 'endUserSuspended', 'externalRefTaken',  }

def check_webhook_vpn_user_order_dropped_event_data_reason(value: str) -> WebhookVpnUserOrderDroppedEventDataReason:
    if value in WEBHOOK_VPN_USER_ORDER_DROPPED_EVENT_DATA_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VPN_USER_ORDER_DROPPED_EVENT_DATA_REASON_VALUES!r}")
