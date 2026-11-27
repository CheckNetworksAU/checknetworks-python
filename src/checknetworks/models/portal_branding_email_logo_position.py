from typing import Literal

PortalBrandingEmailLogoPosition = Literal['signature', 'top']

PORTAL_BRANDING_EMAIL_LOGO_POSITION_VALUES: set[PortalBrandingEmailLogoPosition] = { 'signature', 'top',  }

def check_portal_branding_email_logo_position(value: str) -> PortalBrandingEmailLogoPosition:
    if value in PORTAL_BRANDING_EMAIL_LOGO_POSITION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORTAL_BRANDING_EMAIL_LOGO_POSITION_VALUES!r}")
