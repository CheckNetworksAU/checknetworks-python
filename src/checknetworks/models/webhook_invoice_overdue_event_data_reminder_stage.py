from typing import Literal

WebhookInvoiceOverdueEventDataReminderStage = Literal['reminder', 'warning']

WEBHOOK_INVOICE_OVERDUE_EVENT_DATA_REMINDER_STAGE_VALUES: set[WebhookInvoiceOverdueEventDataReminderStage] = { 'reminder', 'warning',  }

def check_webhook_invoice_overdue_event_data_reminder_stage(value: str) -> WebhookInvoiceOverdueEventDataReminderStage:
    if value in WEBHOOK_INVOICE_OVERDUE_EVENT_DATA_REMINDER_STAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_INVOICE_OVERDUE_EVENT_DATA_REMINDER_STAGE_VALUES!r}")
