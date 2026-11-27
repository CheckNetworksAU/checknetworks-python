from typing import Literal

PatchModifyProductBodyNtdType = Literal['1_PORT', '4_PORT']

PATCH_MODIFY_PRODUCT_BODY_NTD_TYPE_VALUES: set[PatchModifyProductBodyNtdType] = { '1_PORT', '4_PORT',  }

def check_patch_modify_product_body_ntd_type(value: str) -> PatchModifyProductBodyNtdType:
    if value in PATCH_MODIFY_PRODUCT_BODY_NTD_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_MODIFY_PRODUCT_BODY_NTD_TYPE_VALUES!r}")
