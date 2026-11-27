from typing import Literal

PatchModifyProductBodyStabilityProfile = Literal['', 'Repair', 'Stable', 'Standard']

PATCH_MODIFY_PRODUCT_BODY_STABILITY_PROFILE_VALUES: set[PatchModifyProductBodyStabilityProfile] = { '', 'Repair', 'Stable', 'Standard',  }

def check_patch_modify_product_body_stability_profile(value: str) -> PatchModifyProductBodyStabilityProfile:
    if value in PATCH_MODIFY_PRODUCT_BODY_STABILITY_PROFILE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_MODIFY_PRODUCT_BODY_STABILITY_PROFILE_VALUES!r}")
