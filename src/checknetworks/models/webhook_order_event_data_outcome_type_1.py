from typing import Literal

WebhookOrderEventDataOutcomeType1 = Literal['Cancelled', 'Completed', 'Failed', 'Rejected']

WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_1_VALUES: set[WebhookOrderEventDataOutcomeType1] = { 'Cancelled', 'Completed', 'Failed', 'Rejected',  }

def check_webhook_order_event_data_outcome_type_1(value: str) -> WebhookOrderEventDataOutcomeType1:
    if value in WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_1_VALUES!r}")
