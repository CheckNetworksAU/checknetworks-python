from typing import Literal

WebhookVoiceRecordingDeliveryEventEventType = Literal['voice.recordingDelivery.failing', 'voice.recordingDelivery.recovered']

WEBHOOK_VOICE_RECORDING_DELIVERY_EVENT_EVENT_TYPE_VALUES: set[WebhookVoiceRecordingDeliveryEventEventType] = { 'voice.recordingDelivery.failing', 'voice.recordingDelivery.recovered',  }

def check_webhook_voice_recording_delivery_event_event_type(value: str) -> WebhookVoiceRecordingDeliveryEventEventType:
    if value in WEBHOOK_VOICE_RECORDING_DELIVERY_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_RECORDING_DELIVERY_EVENT_EVENT_TYPE_VALUES!r}")
