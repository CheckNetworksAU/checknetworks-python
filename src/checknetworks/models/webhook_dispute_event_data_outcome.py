from typing import Literal

WebhookDisputeEventDataOutcome = Literal['rejected', 'resolved_credited', 'resolved_no_change']

WEBHOOK_DISPUTE_EVENT_DATA_OUTCOME_VALUES: set[WebhookDisputeEventDataOutcome] = { 'rejected', 'resolved_credited', 'resolved_no_change',  }

def check_webhook_dispute_event_data_outcome(value: str) -> WebhookDisputeEventDataOutcome:
    if value in WEBHOOK_DISPUTE_EVENT_DATA_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DISPUTE_EVENT_DATA_OUTCOME_VALUES!r}")
