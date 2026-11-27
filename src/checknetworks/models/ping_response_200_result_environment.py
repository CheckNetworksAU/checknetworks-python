from typing import Literal

PingResponse200ResultEnvironment = Literal['live', 'sandbox']

PING_RESPONSE_200_RESULT_ENVIRONMENT_VALUES: set[PingResponse200ResultEnvironment] = { 'live', 'sandbox',  }

def check_ping_response_200_result_environment(value: str) -> PingResponse200ResultEnvironment:
    if value in PING_RESPONSE_200_RESULT_ENVIRONMENT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PING_RESPONSE_200_RESULT_ENVIRONMENT_VALUES!r}")
