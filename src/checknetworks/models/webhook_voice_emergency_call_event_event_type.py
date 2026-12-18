from typing import Literal

WebhookVoiceEmergencyCallEventEventType = Literal['voice.emergencyCall']

WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_EVENT_TYPE_VALUES: set[WebhookVoiceEmergencyCallEventEventType] = { 'voice.emergencyCall',  }

def check_webhook_voice_emergency_call_event_event_type(value: str) -> WebhookVoiceEmergencyCallEventEventType:
    if value in WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_EVENT_TYPE_VALUES!r}")
