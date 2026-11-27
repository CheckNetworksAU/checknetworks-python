from typing import Literal

WebhookDelegationEventDataAction = Literal['confirmAuthority', 'confirmPort', 'pickAppointment']

WEBHOOK_DELEGATION_EVENT_DATA_ACTION_VALUES: set[WebhookDelegationEventDataAction] = { 'confirmAuthority', 'confirmPort', 'pickAppointment',  }

def check_webhook_delegation_event_data_action(value: str) -> WebhookDelegationEventDataAction:
    if value in WEBHOOK_DELEGATION_EVENT_DATA_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DELEGATION_EVENT_DATA_ACTION_VALUES!r}")
