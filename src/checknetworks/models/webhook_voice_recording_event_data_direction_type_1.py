from typing import Literal

WebhookVoiceRecordingEventDataDirectionType1 = Literal['inbound', 'internal', 'outbound']

WEBHOOK_VOICE_RECORDING_EVENT_DATA_DIRECTION_TYPE_1_VALUES: set[WebhookVoiceRecordingEventDataDirectionType1] = { 'inbound', 'internal', 'outbound',  }

def check_webhook_voice_recording_event_data_direction_type_1(value: str) -> WebhookVoiceRecordingEventDataDirectionType1:
    if value in WEBHOOK_VOICE_RECORDING_EVENT_DATA_DIRECTION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_RECORDING_EVENT_DATA_DIRECTION_TYPE_1_VALUES!r}")
