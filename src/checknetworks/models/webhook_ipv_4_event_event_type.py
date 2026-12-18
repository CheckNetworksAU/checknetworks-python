from typing import Literal

WebhookIpv4EventEventType = Literal['data.ipv4.approved', 'data.ipv4.declined']

WEBHOOK_IPV_4_EVENT_EVENT_TYPE_VALUES: set[WebhookIpv4EventEventType] = { 'data.ipv4.approved', 'data.ipv4.declined',  }

def check_webhook_ipv_4_event_event_type(value: str) -> WebhookIpv4EventEventType:
    if value in WEBHOOK_IPV_4_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_IPV_4_EVENT_EVENT_TYPE_VALUES!r}")
