from typing import Literal

WebhookVoiceCallEventEventType = Literal['voice.call.completed']

WEBHOOK_VOICE_CALL_EVENT_EVENT_TYPE_VALUES: set[WebhookVoiceCallEventEventType] = { 'voice.call.completed',  }

def check_webhook_voice_call_event_event_type(value: str) -> WebhookVoiceCallEventEventType:
    if value in WEBHOOK_VOICE_CALL_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_CALL_EVENT_EVENT_TYPE_VALUES!r}")
