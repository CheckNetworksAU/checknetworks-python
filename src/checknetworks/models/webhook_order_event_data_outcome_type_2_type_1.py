from typing import Literal

WebhookOrderEventDataOutcomeType2Type1 = Literal['Cancelled', 'Completed', 'Failed', 'Rejected']

WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_2_TYPE_1_VALUES: set[WebhookOrderEventDataOutcomeType2Type1] = { 'Cancelled', 'Completed', 'Failed', 'Rejected',  }

def check_webhook_order_event_data_outcome_type_2_type_1(value: str) -> WebhookOrderEventDataOutcomeType2Type1:
    if value in WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_2_TYPE_1_VALUES!r}")
