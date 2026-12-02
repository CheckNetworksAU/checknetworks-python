from typing import Literal

WebhookColocationOrderEventDataPreviousStatusType3Type1 = Literal['submitted']

WEBHOOK_COLOCATION_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_3_TYPE_1_VALUES: set[WebhookColocationOrderEventDataPreviousStatusType3Type1] = { 'submitted',  }

def check_webhook_colocation_order_event_data_previous_status_type_3_type_1(value: str) -> WebhookColocationOrderEventDataPreviousStatusType3Type1:
    if value in WEBHOOK_COLOCATION_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_COLOCATION_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_3_TYPE_1_VALUES!r}")
