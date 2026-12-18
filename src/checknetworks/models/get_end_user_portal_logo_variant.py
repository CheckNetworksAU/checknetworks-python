from typing import Literal

GetEndUserPortalLogoVariant = Literal['dark', 'light', 'status', 'status-dark']

GET_END_USER_PORTAL_LOGO_VARIANT_VALUES: set[GetEndUserPortalLogoVariant] = { 'dark', 'light', 'status', 'status-dark',  }

def check_get_end_user_portal_logo_variant(value: str) -> GetEndUserPortalLogoVariant:
    if value in GET_END_USER_PORTAL_LOGO_VARIANT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_END_USER_PORTAL_LOGO_VARIANT_VALUES!r}")
