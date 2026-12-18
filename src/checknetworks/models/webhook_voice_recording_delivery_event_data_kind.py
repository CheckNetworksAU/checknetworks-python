from typing import Literal

WebhookVoiceRecordingDeliveryEventDataKind = Literal['s3', 'sftp']

WEBHOOK_VOICE_RECORDING_DELIVERY_EVENT_DATA_KIND_VALUES: set[WebhookVoiceRecordingDeliveryEventDataKind] = { 's3', 'sftp',  }

def check_webhook_voice_recording_delivery_event_data_kind(value: str) -> WebhookVoiceRecordingDeliveryEventDataKind:
    if value in WEBHOOK_VOICE_RECORDING_DELIVERY_EVENT_DATA_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_RECORDING_DELIVERY_EVENT_DATA_KIND_VALUES!r}")
