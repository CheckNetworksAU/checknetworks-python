from typing import Literal

DeleteEndUserPortalLogoVariant = Literal['dark', 'light', 'status', 'status-dark']

DELETE_END_USER_PORTAL_LOGO_VARIANT_VALUES: set[DeleteEndUserPortalLogoVariant] = { 'dark', 'light', 'status', 'status-dark',  }

def check_delete_end_user_portal_logo_variant(value: str) -> DeleteEndUserPortalLogoVariant:
    if value in DELETE_END_USER_PORTAL_LOGO_VARIANT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DELETE_END_USER_PORTAL_LOGO_VARIANT_VALUES!r}")
