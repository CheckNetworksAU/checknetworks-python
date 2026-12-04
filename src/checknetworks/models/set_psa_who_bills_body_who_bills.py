from typing import Literal

SetPsaWhoBillsBodyWhoBills = Literal['psa', 'us']

SET_PSA_WHO_BILLS_BODY_WHO_BILLS_VALUES: set[SetPsaWhoBillsBodyWhoBills] = { 'psa', 'us',  }

def check_set_psa_who_bills_body_who_bills(value: str) -> SetPsaWhoBillsBodyWhoBills:
    if value in SET_PSA_WHO_BILLS_BODY_WHO_BILLS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_PSA_WHO_BILLS_BODY_WHO_BILLS_VALUES!r}")
