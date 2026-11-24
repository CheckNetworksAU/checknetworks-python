from typing import Literal

WebhookVoiceRecordingEventEventType = Literal['voice.recording.ready']

WEBHOOK_VOICE_RECORDING_EVENT_EVENT_TYPE_VALUES: set[WebhookVoiceRecordingEventEventType] = { 'voice.recording.ready',  }

def check_webhook_voice_recording_event_event_type(value: str) -> WebhookVoiceRecordingEventEventType:
    if value in WEBHOOK_VOICE_RECORDING_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_RECORDING_EVENT_EVENT_TYPE_VALUES!r}")
