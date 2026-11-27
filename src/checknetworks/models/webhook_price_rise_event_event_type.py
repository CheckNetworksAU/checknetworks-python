from typing import Literal

WebhookPriceRiseEventEventType = Literal['priceRise.noticed']

WEBHOOK_PRICE_RISE_EVENT_EVENT_TYPE_VALUES: set[WebhookPriceRiseEventEventType] = { 'priceRise.noticed',  }

def check_webhook_price_rise_event_event_type(value: str) -> WebhookPriceRiseEventEventType:
    if value in WEBHOOK_PRICE_RISE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PRICE_RISE_EVENT_EVENT_TYPE_VALUES!r}")
