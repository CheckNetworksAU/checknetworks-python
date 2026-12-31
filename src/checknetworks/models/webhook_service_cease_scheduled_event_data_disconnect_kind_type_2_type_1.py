from typing import Literal

WebhookServiceCeaseScheduledEventDataDisconnectKindType2Type1 = Literal['other', 'transfer', 'transferReversal']

WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_DATA_DISCONNECT_KIND_TYPE_2_TYPE_1_VALUES: set[WebhookServiceCeaseScheduledEventDataDisconnectKindType2Type1] = { 'other', 'transfer', 'transferReversal',  }

def check_webhook_service_cease_scheduled_event_data_disconnect_kind_type_2_type_1(value: str) -> WebhookServiceCeaseScheduledEventDataDisconnectKindType2Type1:
    if value in WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_DATA_DISCONNECT_KIND_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_DATA_DISCONNECT_KIND_TYPE_2_TYPE_1_VALUES!r}")
