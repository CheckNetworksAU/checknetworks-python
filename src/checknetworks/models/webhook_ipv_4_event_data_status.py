from typing import Literal

WebhookIpv4EventDataStatus = Literal['Approved', 'Declined']

WEBHOOK_IPV_4_EVENT_DATA_STATUS_VALUES: set[WebhookIpv4EventDataStatus] = { 'Approved', 'Declined',  }

def check_webhook_ipv_4_event_data_status(value: str) -> WebhookIpv4EventDataStatus:
    if value in WEBHOOK_IPV_4_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_IPV_4_EVENT_DATA_STATUS_VALUES!r}")
