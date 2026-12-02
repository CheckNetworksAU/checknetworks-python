from typing import Literal

WebhookOrderEventDataOutcomeType3Type1 = Literal['Cancelled', 'Completed', 'Failed', 'Rejected']

WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_3_TYPE_1_VALUES: set[WebhookOrderEventDataOutcomeType3Type1] = { 'Cancelled', 'Completed', 'Failed', 'Rejected',  }

def check_webhook_order_event_data_outcome_type_3_type_1(value: str) -> WebhookOrderEventDataOutcomeType3Type1:
    if value in WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_OUTCOME_TYPE_3_TYPE_1_VALUES!r}")
