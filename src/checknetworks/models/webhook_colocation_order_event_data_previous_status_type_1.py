from typing import Literal

WebhookColocationOrderEventDataPreviousStatusType1 = Literal['submitted']

WEBHOOK_COLOCATION_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_1_VALUES: set[WebhookColocationOrderEventDataPreviousStatusType1] = { 'submitted',  }

def check_webhook_colocation_order_event_data_previous_status_type_1(value: str) -> WebhookColocationOrderEventDataPreviousStatusType1:
    if value in WEBHOOK_COLOCATION_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_COLOCATION_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_1_VALUES!r}")
