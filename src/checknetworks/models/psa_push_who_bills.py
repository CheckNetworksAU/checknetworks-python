from typing import Literal

PsaPushWhoBills = Literal['psa', 'us']

PSA_PUSH_WHO_BILLS_VALUES: set[PsaPushWhoBills] = { 'psa', 'us',  }

def check_psa_push_who_bills(value: str) -> PsaPushWhoBills:
    if value in PSA_PUSH_WHO_BILLS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PSA_PUSH_WHO_BILLS_VALUES!r}")
