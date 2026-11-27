from typing import Literal

NumberOfferSource = Literal['offer', 'stock']

NUMBER_OFFER_SOURCE_VALUES: set[NumberOfferSource] = { 'offer', 'stock',  }

def check_number_offer_source(value: str) -> NumberOfferSource:
    if value in NUMBER_OFFER_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_OFFER_SOURCE_VALUES!r}")
