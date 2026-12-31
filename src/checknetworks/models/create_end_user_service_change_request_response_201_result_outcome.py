from typing import Literal

CreateEndUserServiceChangeRequestResponse201ResultOutcome = Literal['notice', 'ordered', 'requested']

CREATE_END_USER_SERVICE_CHANGE_REQUEST_RESPONSE_201_RESULT_OUTCOME_VALUES: set[CreateEndUserServiceChangeRequestResponse201ResultOutcome] = { 'notice', 'ordered', 'requested',  }

def check_create_end_user_service_change_request_response_201_result_outcome(value: str) -> CreateEndUserServiceChangeRequestResponse201ResultOutcome:
    if value in CREATE_END_USER_SERVICE_CHANGE_REQUEST_RESPONSE_201_RESULT_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_SERVICE_CHANGE_REQUEST_RESPONSE_201_RESULT_OUTCOME_VALUES!r}")
