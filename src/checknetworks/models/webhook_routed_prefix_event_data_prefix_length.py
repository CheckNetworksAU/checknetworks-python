from typing import Literal

WebhookRoutedPrefixEventDataPrefixLength = Literal[27, 28, 29, 30, 32]

WEBHOOK_ROUTED_PREFIX_EVENT_DATA_PREFIX_LENGTH_VALUES: set[WebhookRoutedPrefixEventDataPrefixLength] = { 27, 28, 29, 30, 32,  }

def check_webhook_routed_prefix_event_data_prefix_length(value: int) -> WebhookRoutedPrefixEventDataPrefixLength:
    if value in WEBHOOK_ROUTED_PREFIX_EVENT_DATA_PREFIX_LENGTH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ROUTED_PREFIX_EVENT_DATA_PREFIX_LENGTH_VALUES!r}")
