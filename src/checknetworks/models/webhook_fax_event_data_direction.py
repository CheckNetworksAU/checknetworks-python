from typing import Literal

WebhookFaxEventDataDirection = Literal['inbound', 'outbound']

WEBHOOK_FAX_EVENT_DATA_DIRECTION_VALUES: set[WebhookFaxEventDataDirection] = { 'inbound', 'outbound',  }

def check_webhook_fax_event_data_direction(value: str) -> WebhookFaxEventDataDirection:
    if value in WEBHOOK_FAX_EVENT_DATA_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_FAX_EVENT_DATA_DIRECTION_VALUES!r}")
