from typing import Literal

WebhookVoiceRecordingEventDataDirectionType3Type1 = Literal['inbound', 'internal', 'outbound']

WEBHOOK_VOICE_RECORDING_EVENT_DATA_DIRECTION_TYPE_3_TYPE_1_VALUES: set[WebhookVoiceRecordingEventDataDirectionType3Type1] = { 'inbound', 'internal', 'outbound',  }

def check_webhook_voice_recording_event_data_direction_type_3_type_1(value: str) -> WebhookVoiceRecordingEventDataDirectionType3Type1:
    if value in WEBHOOK_VOICE_RECORDING_EVENT_DATA_DIRECTION_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_RECORDING_EVENT_DATA_DIRECTION_TYPE_3_TYPE_1_VALUES!r}")
