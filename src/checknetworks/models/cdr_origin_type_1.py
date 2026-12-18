from typing import Literal

CdrOriginType1 = Literal['entra_otp']

CDR_ORIGIN_TYPE_1_VALUES: set[CdrOriginType1] = { 'entra_otp',  }

def check_cdr_origin_type_1(value: str) -> CdrOriginType1:
    if value in CDR_ORIGIN_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_ORIGIN_TYPE_1_VALUES!r}")
