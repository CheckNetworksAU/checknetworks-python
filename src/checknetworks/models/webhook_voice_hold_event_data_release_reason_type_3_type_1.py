from typing import Literal

WebhookVoiceHoldEventDataReleaseReasonType3Type1 = Literal['cap_raised', 'midnight', 'released']

WEBHOOK_VOICE_HOLD_EVENT_DATA_RELEASE_REASON_TYPE_3_TYPE_1_VALUES: set[WebhookVoiceHoldEventDataReleaseReasonType3Type1] = { 'cap_raised', 'midnight', 'released',  }

def check_webhook_voice_hold_event_data_release_reason_type_3_type_1(value: str) -> WebhookVoiceHoldEventDataReleaseReasonType3Type1:
    if value in WEBHOOK_VOICE_HOLD_EVENT_DATA_RELEASE_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_HOLD_EVENT_DATA_RELEASE_REASON_TYPE_3_TYPE_1_VALUES!r}")
