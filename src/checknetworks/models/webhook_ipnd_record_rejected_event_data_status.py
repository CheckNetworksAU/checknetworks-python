from typing import Literal

WebhookIpndRecordRejectedEventDataStatus = Literal['fileRejected', 'rejected']

WEBHOOK_IPND_RECORD_REJECTED_EVENT_DATA_STATUS_VALUES: set[WebhookIpndRecordRejectedEventDataStatus] = { 'fileRejected', 'rejected',  }

def check_webhook_ipnd_record_rejected_event_data_status(value: str) -> WebhookIpndRecordRejectedEventDataStatus:
    if value in WEBHOOK_IPND_RECORD_REJECTED_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_IPND_RECORD_REJECTED_EVENT_DATA_STATUS_VALUES!r}")
