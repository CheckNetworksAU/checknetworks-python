from typing import Literal

WebhookInvoiceEventEventType = Literal['invoice.issued', 'invoice.paid', 'invoice.voided']

WEBHOOK_INVOICE_EVENT_EVENT_TYPE_VALUES: set[WebhookInvoiceEventEventType] = { 'invoice.issued', 'invoice.paid', 'invoice.voided',  }

def check_webhook_invoice_event_event_type(value: str) -> WebhookInvoiceEventEventType:
    if value in WEBHOOK_INVOICE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_INVOICE_EVENT_EVENT_TYPE_VALUES!r}")
