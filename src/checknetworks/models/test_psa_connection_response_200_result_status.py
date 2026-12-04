from typing import Literal

TestPsaConnectionResponse200ResultStatus = Literal['connected', 'failed']

TEST_PSA_CONNECTION_RESPONSE_200_RESULT_STATUS_VALUES: set[TestPsaConnectionResponse200ResultStatus] = { 'connected', 'failed',  }

def check_test_psa_connection_response_200_result_status(value: str) -> TestPsaConnectionResponse200ResultStatus:
    if value in TEST_PSA_CONNECTION_RESPONSE_200_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEST_PSA_CONNECTION_RESPONSE_200_RESULT_STATUS_VALUES!r}")
