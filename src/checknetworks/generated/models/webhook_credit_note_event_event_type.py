from typing import Literal

WebhookCreditNoteEventEventType = Literal['creditNote.issued']

WEBHOOK_CREDIT_NOTE_EVENT_EVENT_TYPE_VALUES: set[WebhookCreditNoteEventEventType] = { 'creditNote.issued',  }

def check_webhook_credit_note_event_event_type(value: str) -> WebhookCreditNoteEventEventType:
    if value in WEBHOOK_CREDIT_NOTE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_CREDIT_NOTE_EVENT_EVENT_TYPE_VALUES!r}")
