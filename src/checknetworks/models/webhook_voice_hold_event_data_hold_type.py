from typing import Literal

WebhookVoiceHoldEventDataHoldType = Literal['callingPattern', 'dailySpendCap', 'internationalCap', 'spendVelocity']

WEBHOOK_VOICE_HOLD_EVENT_DATA_HOLD_TYPE_VALUES: set[WebhookVoiceHoldEventDataHoldType] = { 'callingPattern', 'dailySpendCap', 'internationalCap', 'spendVelocity',  }

def check_webhook_voice_hold_event_data_hold_type(value: str) -> WebhookVoiceHoldEventDataHoldType:
    if value in WEBHOOK_VOICE_HOLD_EVENT_DATA_HOLD_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_HOLD_EVENT_DATA_HOLD_TYPE_VALUES!r}")
