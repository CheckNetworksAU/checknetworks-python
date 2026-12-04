from typing import Literal

SetPsaWhoBillsResponse200ResultWhoBills = Literal['psa', 'us']

SET_PSA_WHO_BILLS_RESPONSE_200_RESULT_WHO_BILLS_VALUES: set[SetPsaWhoBillsResponse200ResultWhoBills] = { 'psa', 'us',  }

def check_set_psa_who_bills_response_200_result_who_bills(value: str) -> SetPsaWhoBillsResponse200ResultWhoBills:
    if value in SET_PSA_WHO_BILLS_RESPONSE_200_RESULT_WHO_BILLS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_PSA_WHO_BILLS_RESPONSE_200_RESULT_WHO_BILLS_VALUES!r}")
