from typing import Literal

PatchModifyProductBodyPortId = Literal[1, 2, 3, 4]

PATCH_MODIFY_PRODUCT_BODY_PORT_ID_VALUES: set[PatchModifyProductBodyPortId] = { 1, 2, 3, 4,  }

def check_patch_modify_product_body_port_id(value: int) -> PatchModifyProductBodyPortId:
    if value in PATCH_MODIFY_PRODUCT_BODY_PORT_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_MODIFY_PRODUCT_BODY_PORT_ID_VALUES!r}")
