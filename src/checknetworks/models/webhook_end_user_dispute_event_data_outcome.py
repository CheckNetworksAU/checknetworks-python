from typing import Literal

WebhookEndUserDisputeEventDataOutcome = Literal['rejected', 'resolved_credited', 'resolved_no_change']

WEBHOOK_END_USER_DISPUTE_EVENT_DATA_OUTCOME_VALUES: set[WebhookEndUserDisputeEventDataOutcome] = { 'rejected', 'resolved_credited', 'resolved_no_change',  }

def check_webhook_end_user_dispute_event_data_outcome(value: str) -> WebhookEndUserDisputeEventDataOutcome:
    if value in WEBHOOK_END_USER_DISPUTE_EVENT_DATA_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_DISPUTE_EVENT_DATA_OUTCOME_VALUES!r}")
