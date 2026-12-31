from typing import Literal

WebhookRoutedPrefixEventDataStatus = Literal['Approved', 'Declined']

WEBHOOK_ROUTED_PREFIX_EVENT_DATA_STATUS_VALUES: set[WebhookRoutedPrefixEventDataStatus] = { 'Approved', 'Declined',  }

def check_webhook_routed_prefix_event_data_status(value: str) -> WebhookRoutedPrefixEventDataStatus:
    if value in WEBHOOK_ROUTED_PREFIX_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ROUTED_PREFIX_EVENT_DATA_STATUS_VALUES!r}")
