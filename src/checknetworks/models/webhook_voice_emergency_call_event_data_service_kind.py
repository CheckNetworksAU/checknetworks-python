from typing import Literal

WebhookVoiceEmergencyCallEventDataServiceKind = Literal['residentialLine', 'teamsDirectRouting', 'trunk', 'voiceApplication']

WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_DATA_SERVICE_KIND_VALUES: set[WebhookVoiceEmergencyCallEventDataServiceKind] = { 'residentialLine', 'teamsDirectRouting', 'trunk', 'voiceApplication',  }

def check_webhook_voice_emergency_call_event_data_service_kind(value: str) -> WebhookVoiceEmergencyCallEventDataServiceKind:
    if value in WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_DATA_SERVICE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_DATA_SERVICE_KIND_VALUES!r}")
