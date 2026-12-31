from typing import Literal

CreateEndUserPortalSessionBodyLanding = Literal['bill', 'bills', 'dashboard', 'hardship', 'payment-methods', 'service', 'tickets']

CREATE_END_USER_PORTAL_SESSION_BODY_LANDING_VALUES: set[CreateEndUserPortalSessionBodyLanding] = { 'bill', 'bills', 'dashboard', 'hardship', 'payment-methods', 'service', 'tickets',  }

def check_create_end_user_portal_session_body_landing(value: str) -> CreateEndUserPortalSessionBodyLanding:
    if value in CREATE_END_USER_PORTAL_SESSION_BODY_LANDING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_PORTAL_SESSION_BODY_LANDING_VALUES!r}")
