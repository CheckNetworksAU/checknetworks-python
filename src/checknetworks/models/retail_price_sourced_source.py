from typing import Literal

RetailPriceSourcedSource = Literal['default_markup', 'retail_book', 'service_price', 'unpriced']

RETAIL_PRICE_SOURCED_SOURCE_VALUES: set[RetailPriceSourcedSource] = { 'default_markup', 'retail_book', 'service_price', 'unpriced',  }

def check_retail_price_sourced_source(value: str) -> RetailPriceSourcedSource:
    if value in RETAIL_PRICE_SOURCED_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PRICE_SOURCED_SOURCE_VALUES!r}")
