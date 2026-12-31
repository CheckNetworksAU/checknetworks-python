from typing import Literal

WebhookBtdMountingChangeEventDataOrderType = Literal['enterpriseEthernet']

WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_ORDER_TYPE_VALUES: set[WebhookBtdMountingChangeEventDataOrderType] = { 'enterpriseEthernet',  }

def check_webhook_btd_mounting_change_event_data_order_type(value: str) -> WebhookBtdMountingChangeEventDataOrderType:
    if value in WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_ORDER_TYPE_VALUES!r}")
