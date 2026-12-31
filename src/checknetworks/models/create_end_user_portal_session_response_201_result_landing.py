from typing import Literal

CreateEndUserPortalSessionResponse201ResultLanding = Literal['bill', 'bills', 'dashboard', 'hardship', 'payment-methods', 'service', 'tickets']

CREATE_END_USER_PORTAL_SESSION_RESPONSE_201_RESULT_LANDING_VALUES: set[CreateEndUserPortalSessionResponse201ResultLanding] = { 'bill', 'bills', 'dashboard', 'hardship', 'payment-methods', 'service', 'tickets',  }

def check_create_end_user_portal_session_response_201_result_landing(value: str) -> CreateEndUserPortalSessionResponse201ResultLanding:
    if value in CREATE_END_USER_PORTAL_SESSION_RESPONSE_201_RESULT_LANDING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_PORTAL_SESSION_RESPONSE_201_RESULT_LANDING_VALUES!r}")
