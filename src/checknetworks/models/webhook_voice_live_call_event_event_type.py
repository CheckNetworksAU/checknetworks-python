from typing import Literal

WebhookVoiceLiveCallEventEventType = Literal['voice.call.answered', 'voice.call.ringing', 'voice.call.started']

WEBHOOK_VOICE_LIVE_CALL_EVENT_EVENT_TYPE_VALUES: set[WebhookVoiceLiveCallEventEventType] = { 'voice.call.answered', 'voice.call.ringing', 'voice.call.started',  }

def check_webhook_voice_live_call_event_event_type(value: str) -> WebhookVoiceLiveCallEventEventType:
    if value in WEBHOOK_VOICE_LIVE_CALL_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_LIVE_CALL_EVENT_EVENT_TYPE_VALUES!r}")
