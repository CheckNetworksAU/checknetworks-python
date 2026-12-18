from typing import Literal

PutEndUserPortalLogoVariant = Literal['dark', 'light', 'status', 'status-dark']

PUT_END_USER_PORTAL_LOGO_VARIANT_VALUES: set[PutEndUserPortalLogoVariant] = { 'dark', 'light', 'status', 'status-dark',  }

def check_put_end_user_portal_logo_variant(value: str) -> PutEndUserPortalLogoVariant:
    if value in PUT_END_USER_PORTAL_LOGO_VARIANT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PUT_END_USER_PORTAL_LOGO_VARIANT_VALUES!r}")
