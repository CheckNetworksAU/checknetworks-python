from typing import Literal

WebhookScamDisruptedEventDataChannel = Literal['call', 'sms']

WEBHOOK_SCAM_DISRUPTED_EVENT_DATA_CHANNEL_VALUES: set[WebhookScamDisruptedEventDataChannel] = { 'call', 'sms',  }

def check_webhook_scam_disrupted_event_data_channel(value: str) -> WebhookScamDisruptedEventDataChannel:
    if value in WEBHOOK_SCAM_DISRUPTED_EVENT_DATA_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SCAM_DISRUPTED_EVENT_DATA_CHANNEL_VALUES!r}")
