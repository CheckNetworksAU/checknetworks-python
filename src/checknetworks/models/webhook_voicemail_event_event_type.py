from typing import Literal

WebhookVoicemailEventEventType = Literal['voice.voicemail.received']

WEBHOOK_VOICEMAIL_EVENT_EVENT_TYPE_VALUES: set[WebhookVoicemailEventEventType] = { 'voice.voicemail.received',  }

def check_webhook_voicemail_event_event_type(value: str) -> WebhookVoicemailEventEventType:
    if value in WEBHOOK_VOICEMAIL_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICEMAIL_EVENT_EVENT_TYPE_VALUES!r}")
