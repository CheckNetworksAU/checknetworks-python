from typing import Literal

WebhookInvoiceOverdueEventEventType = Literal['invoice.overdue']

WEBHOOK_INVOICE_OVERDUE_EVENT_EVENT_TYPE_VALUES: set[WebhookInvoiceOverdueEventEventType] = { 'invoice.overdue',  }

def check_webhook_invoice_overdue_event_event_type(value: str) -> WebhookInvoiceOverdueEventEventType:
    if value in WEBHOOK_INVOICE_OVERDUE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_INVOICE_OVERDUE_EVENT_EVENT_TYPE_VALUES!r}")
