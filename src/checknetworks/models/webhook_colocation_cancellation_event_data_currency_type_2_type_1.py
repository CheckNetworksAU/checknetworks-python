from typing import Literal

WebhookColocationCancellationEventDataCurrencyType2Type1 = Literal['AUD']

WEBHOOK_COLOCATION_CANCELLATION_EVENT_DATA_CURRENCY_TYPE_2_TYPE_1_VALUES: set[WebhookColocationCancellationEventDataCurrencyType2Type1] = { 'AUD',  }

def check_webhook_colocation_cancellation_event_data_currency_type_2_type_1(value: str) -> WebhookColocationCancellationEventDataCurrencyType2Type1:
    if value in WEBHOOK_COLOCATION_CANCELLATION_EVENT_DATA_CURRENCY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_COLOCATION_CANCELLATION_EVENT_DATA_CURRENCY_TYPE_2_TYPE_1_VALUES!r}")
