from typing import Literal

WebhookIpndRecordRejectedEventEventType = Literal['ipnd.recordRejected']

WEBHOOK_IPND_RECORD_REJECTED_EVENT_EVENT_TYPE_VALUES: set[WebhookIpndRecordRejectedEventEventType] = { 'ipnd.recordRejected',  }

def check_webhook_ipnd_record_rejected_event_event_type(value: str) -> WebhookIpndRecordRejectedEventEventType:
    if value in WEBHOOK_IPND_RECORD_REJECTED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_IPND_RECORD_REJECTED_EVENT_EVENT_TYPE_VALUES!r}")
