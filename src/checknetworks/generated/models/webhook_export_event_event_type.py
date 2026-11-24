from typing import Literal

WebhookExportEventEventType = Literal['export.failed', 'export.ready']

WEBHOOK_EXPORT_EVENT_EVENT_TYPE_VALUES: set[WebhookExportEventEventType] = { 'export.failed', 'export.ready',  }

def check_webhook_export_event_event_type(value: str) -> WebhookExportEventEventType:
    if value in WEBHOOK_EXPORT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_EXPORT_EVENT_EVENT_TYPE_VALUES!r}")
