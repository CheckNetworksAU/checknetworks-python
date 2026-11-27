from typing import Literal

WebhookVoiceHoldEventEventType = Literal['voice.hold.placed', 'voice.hold.released']

WEBHOOK_VOICE_HOLD_EVENT_EVENT_TYPE_VALUES: set[WebhookVoiceHoldEventEventType] = { 'voice.hold.placed', 'voice.hold.released',  }

def check_webhook_voice_hold_event_event_type(value: str) -> WebhookVoiceHoldEventEventType:
    if value in WEBHOOK_VOICE_HOLD_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_HOLD_EVENT_EVENT_TYPE_VALUES!r}")
