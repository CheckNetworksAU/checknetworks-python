from typing import Literal

WebhookNumberOrderEventDataBlockSize = Literal[1, 10, 100]

WEBHOOK_NUMBER_ORDER_EVENT_DATA_BLOCK_SIZE_VALUES: set[WebhookNumberOrderEventDataBlockSize] = { 1, 10, 100,  }

def check_webhook_number_order_event_data_block_size(value: int) -> WebhookNumberOrderEventDataBlockSize:
    if value in WEBHOOK_NUMBER_ORDER_EVENT_DATA_BLOCK_SIZE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_NUMBER_ORDER_EVENT_DATA_BLOCK_SIZE_VALUES!r}")
