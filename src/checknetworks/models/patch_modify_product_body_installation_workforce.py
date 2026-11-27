from typing import Literal

PatchModifyProductBodyInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User']

PATCH_MODIFY_PRODUCT_BODY_INSTALLATION_WORKFORCE_VALUES: set[PatchModifyProductBodyInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User',  }

def check_patch_modify_product_body_installation_workforce(value: str) -> PatchModifyProductBodyInstallationWorkforce:
    if value in PATCH_MODIFY_PRODUCT_BODY_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_MODIFY_PRODUCT_BODY_INSTALLATION_WORKFORCE_VALUES!r}")
