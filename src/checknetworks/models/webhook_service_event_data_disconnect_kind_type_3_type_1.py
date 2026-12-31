from typing import Literal

WebhookServiceEventDataDisconnectKindType3Type1 = Literal['other', 'transfer', 'transferReversal']

WEBHOOK_SERVICE_EVENT_DATA_DISCONNECT_KIND_TYPE_3_TYPE_1_VALUES: set[WebhookServiceEventDataDisconnectKindType3Type1] = { 'other', 'transfer', 'transferReversal',  }

def check_webhook_service_event_data_disconnect_kind_type_3_type_1(value: str) -> WebhookServiceEventDataDisconnectKindType3Type1:
    if value in WEBHOOK_SERVICE_EVENT_DATA_DISCONNECT_KIND_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_EVENT_DATA_DISCONNECT_KIND_TYPE_3_TYPE_1_VALUES!r}")
