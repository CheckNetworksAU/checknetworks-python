from typing import Literal

PatchEndUserPortalBrandingBodyEmailLogoPosition = Literal['signature', 'top']

PATCH_END_USER_PORTAL_BRANDING_BODY_EMAIL_LOGO_POSITION_VALUES: set[PatchEndUserPortalBrandingBodyEmailLogoPosition] = { 'signature', 'top',  }

def check_patch_end_user_portal_branding_body_email_logo_position(value: str) -> PatchEndUserPortalBrandingBodyEmailLogoPosition:
    if value in PATCH_END_USER_PORTAL_BRANDING_BODY_EMAIL_LOGO_POSITION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_END_USER_PORTAL_BRANDING_BODY_EMAIL_LOGO_POSITION_VALUES!r}")
