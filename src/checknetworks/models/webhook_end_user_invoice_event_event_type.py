from typing import Literal

WebhookEndUserInvoiceEventEventType = Literal['endUser.invoice.issued']

WEBHOOK_END_USER_INVOICE_EVENT_EVENT_TYPE_VALUES: set[WebhookEndUserInvoiceEventEventType] = { 'endUser.invoice.issued',  }

def check_webhook_end_user_invoice_event_event_type(value: str) -> WebhookEndUserInvoiceEventEventType:
    if value in WEBHOOK_END_USER_INVOICE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_INVOICE_EVENT_EVENT_TYPE_VALUES!r}")
