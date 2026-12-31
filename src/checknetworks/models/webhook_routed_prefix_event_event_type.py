from typing import Literal

WebhookRoutedPrefixEventEventType = Literal['data.routedPrefix.approved', 'data.routedPrefix.declined']

WEBHOOK_ROUTED_PREFIX_EVENT_EVENT_TYPE_VALUES: set[WebhookRoutedPrefixEventEventType] = { 'data.routedPrefix.approved', 'data.routedPrefix.declined',  }

def check_webhook_routed_prefix_event_event_type(value: str) -> WebhookRoutedPrefixEventEventType:
    if value in WEBHOOK_ROUTED_PREFIX_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ROUTED_PREFIX_EVENT_EVENT_TYPE_VALUES!r}")
