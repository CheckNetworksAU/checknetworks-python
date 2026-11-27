from typing import Literal

NumberOfferSource = Literal['stock', 'supplier']

NUMBER_OFFER_SOURCE_VALUES: set[NumberOfferSource] = { 'stock', 'supplier',  }

def check_number_offer_source(value: str) -> NumberOfferSource:
    if value in NUMBER_OFFER_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_OFFER_SOURCE_VALUES!r}")
