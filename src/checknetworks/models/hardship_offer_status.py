from typing import Literal

HardshipOfferStatus = Literal['accepted', 'declined', 'lapsed', 'open', 'superseded', 'withdrawn']

HARDSHIP_OFFER_STATUS_VALUES: set[HardshipOfferStatus] = { 'accepted', 'declined', 'lapsed', 'open', 'superseded', 'withdrawn',  }

def check_hardship_offer_status(value: str) -> HardshipOfferStatus:
    if value in HARDSHIP_OFFER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_OFFER_STATUS_VALUES!r}")
