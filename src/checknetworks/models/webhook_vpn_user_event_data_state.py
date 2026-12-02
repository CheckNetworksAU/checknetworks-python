from typing import Literal

WebhookVpnUserEventDataState = Literal['active', 'provisioning', 'revoked', 'suspended']

WEBHOOK_VPN_USER_EVENT_DATA_STATE_VALUES: set[WebhookVpnUserEventDataState] = { 'active', 'provisioning', 'revoked', 'suspended',  }

def check_webhook_vpn_user_event_data_state(value: str) -> WebhookVpnUserEventDataState:
    if value in WEBHOOK_VPN_USER_EVENT_DATA_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VPN_USER_EVENT_DATA_STATE_VALUES!r}")
