from typing import Literal

WebhookPortObjectionWindowOpenedEventDataDirection = Literal['out']

WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_DIRECTION_VALUES: set[WebhookPortObjectionWindowOpenedEventDataDirection] = { 'out',  }

def check_webhook_port_objection_window_opened_event_data_direction(value: str) -> WebhookPortObjectionWindowOpenedEventDataDirection:
    if value in WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_DATA_DIRECTION_VALUES!r}")
