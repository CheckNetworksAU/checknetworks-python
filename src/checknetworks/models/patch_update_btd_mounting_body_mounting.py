from typing import Literal

PatchUpdateBtdMountingBodyMounting = Literal['Rack', 'Wall']

PATCH_UPDATE_BTD_MOUNTING_BODY_MOUNTING_VALUES: set[PatchUpdateBtdMountingBodyMounting] = { 'Rack', 'Wall',  }

def check_patch_update_btd_mounting_body_mounting(value: str) -> PatchUpdateBtdMountingBodyMounting:
    if value in PATCH_UPDATE_BTD_MOUNTING_BODY_MOUNTING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_UPDATE_BTD_MOUNTING_BODY_MOUNTING_VALUES!r}")
