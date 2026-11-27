from typing import Literal

WebhookVoiceHoldEventDataUnitType3Type1 = Literal['audExGst', 'minutes']

WEBHOOK_VOICE_HOLD_EVENT_DATA_UNIT_TYPE_3_TYPE_1_VALUES: set[WebhookVoiceHoldEventDataUnitType3Type1] = { 'audExGst', 'minutes',  }

def check_webhook_voice_hold_event_data_unit_type_3_type_1(value: str) -> WebhookVoiceHoldEventDataUnitType3Type1:
    if value in WEBHOOK_VOICE_HOLD_EVENT_DATA_UNIT_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_HOLD_EVENT_DATA_UNIT_TYPE_3_TYPE_1_VALUES!r}")
