from typing import Literal

WebhookTransitOrderEventDataPreviousStatusType3Type1 = Literal['awaiting_approval', 'awaiting_connection', 'cancelled', 'completed', 'connected', 'exception', 'placed', 'staging', 'validating']

WEBHOOK_TRANSIT_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_3_TYPE_1_VALUES: set[WebhookTransitOrderEventDataPreviousStatusType3Type1] = { 'awaiting_approval', 'awaiting_connection', 'cancelled', 'completed', 'connected', 'exception', 'placed', 'staging', 'validating',  }

def check_webhook_transit_order_event_data_previous_status_type_3_type_1(value: str) -> WebhookTransitOrderEventDataPreviousStatusType3Type1:
    if value in WEBHOOK_TRANSIT_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRANSIT_ORDER_EVENT_DATA_PREVIOUS_STATUS_TYPE_3_TYPE_1_VALUES!r}")
