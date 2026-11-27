from typing import Literal

WebhookEndUserCreditNoteEventEventType = Literal['endUser.creditNote.issued']

WEBHOOK_END_USER_CREDIT_NOTE_EVENT_EVENT_TYPE_VALUES: set[WebhookEndUserCreditNoteEventEventType] = { 'endUser.creditNote.issued',  }

def check_webhook_end_user_credit_note_event_event_type(value: str) -> WebhookEndUserCreditNoteEventEventType:
    if value in WEBHOOK_END_USER_CREDIT_NOTE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_CREDIT_NOTE_EVENT_EVENT_TYPE_VALUES!r}")
