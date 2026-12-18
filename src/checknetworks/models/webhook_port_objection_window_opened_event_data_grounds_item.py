from typing import Literal

WebhookPortObjectionWindowOpenedEventDataGroundsItem = Literal['001', '003', '004', '005']

WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_GROUNDS_ITEM_VALUES: set[WebhookPortObjectionWindowOpenedEventDataGroundsItem] = { '001', '003', '004', '005',  }

def check_webhook_port_objection_window_opened_event_data_grounds_item(value: str) -> WebhookPortObjectionWindowOpenedEventDataGroundsItem:
    if value in WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_GROUNDS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_GROUNDS_ITEM_VALUES!r}")
