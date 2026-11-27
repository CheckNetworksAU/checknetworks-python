from typing import Literal

PatchModifyProductBodySpeedAndDuplex = Literal['100Mbps, Auto Duplex (Half/Full)', 'Auto Negotiation (10/100/1000Mbps, Half/Full Duplex)']

PATCH_MODIFY_PRODUCT_BODY_SPEED_AND_DUPLEX_VALUES: set[PatchModifyProductBodySpeedAndDuplex] = { '100Mbps, Auto Duplex (Half/Full)', 'Auto Negotiation (10/100/1000Mbps, Half/Full Duplex)',  }

def check_patch_modify_product_body_speed_and_duplex(value: str) -> PatchModifyProductBodySpeedAndDuplex:
    if value in PATCH_MODIFY_PRODUCT_BODY_SPEED_AND_DUPLEX_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_MODIFY_PRODUCT_BODY_SPEED_AND_DUPLEX_VALUES!r}")
