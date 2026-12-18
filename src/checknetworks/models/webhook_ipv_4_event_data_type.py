from typing import Literal

WebhookIpv4EventDataType = Literal['dynamic', 'static']

WEBHOOK_IPV_4_EVENT_DATA_TYPE_VALUES: set[WebhookIpv4EventDataType] = { 'dynamic', 'static',  }

def check_webhook_ipv_4_event_data_type(value: str) -> WebhookIpv4EventDataType:
    if value in WEBHOOK_IPV_4_EVENT_DATA_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_IPV_4_EVENT_DATA_TYPE_VALUES!r}")
