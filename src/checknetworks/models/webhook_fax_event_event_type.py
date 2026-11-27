from typing import Literal

WebhookFaxEventEventType = Literal['fax.failed', 'fax.received', 'fax.sent']

WEBHOOK_FAX_EVENT_EVENT_TYPE_VALUES: set[WebhookFaxEventEventType] = { 'fax.failed', 'fax.received', 'fax.sent',  }

def check_webhook_fax_event_event_type(value: str) -> WebhookFaxEventEventType:
    if value in WEBHOOK_FAX_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_FAX_EVENT_EVENT_TYPE_VALUES!r}")
