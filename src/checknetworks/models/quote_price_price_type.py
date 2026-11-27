from typing import Literal

QuotePricePriceType = Literal['oneOff', 'recurring']

QUOTE_PRICE_PRICE_TYPE_VALUES: set[QuotePricePriceType] = { 'oneOff', 'recurring',  }

def check_quote_price_price_type(value: str) -> QuotePricePriceType:
    if value in QUOTE_PRICE_PRICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_PRICE_PRICE_TYPE_VALUES!r}")
