from typing import Literal

TransitOrderAcceptedPrefixesType0AcceptedItemRpki = Literal['not_found', 'valid']

TRANSIT_ORDER_ACCEPTED_PREFIXES_TYPE_0_ACCEPTED_ITEM_RPKI_VALUES: set[TransitOrderAcceptedPrefixesType0AcceptedItemRpki] = { 'not_found', 'valid',  }

def check_transit_order_accepted_prefixes_type_0_accepted_item_rpki(value: str) -> TransitOrderAcceptedPrefixesType0AcceptedItemRpki:
    if value in TRANSIT_ORDER_ACCEPTED_PREFIXES_TYPE_0_ACCEPTED_ITEM_RPKI_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_ACCEPTED_PREFIXES_TYPE_0_ACCEPTED_ITEM_RPKI_VALUES!r}")
