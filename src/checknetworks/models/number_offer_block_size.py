from typing import Literal

NumberOfferBlockSize = Literal[1, 10, 100]

NUMBER_OFFER_BLOCK_SIZE_VALUES: set[NumberOfferBlockSize] = { 1, 10, 100,  }

def check_number_offer_block_size(value: int) -> NumberOfferBlockSize:
    if value in NUMBER_OFFER_BLOCK_SIZE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_OFFER_BLOCK_SIZE_VALUES!r}")
