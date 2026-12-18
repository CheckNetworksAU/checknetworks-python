from typing import Literal

WebhookPortObjectionWindowOpenedEventEventType = Literal['port.objectionWindowOpened']

WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_EVENT_TYPE_VALUES: set[WebhookPortObjectionWindowOpenedEventEventType] = { 'port.objectionWindowOpened',  }

def check_webhook_port_objection_window_opened_event_event_type(value: str) -> WebhookPortObjectionWindowOpenedEventEventType:
    if value in WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PORT_OBJECTION_WINDOW_OPENED_EVENT_EVENT_TYPE_VALUES!r}")
