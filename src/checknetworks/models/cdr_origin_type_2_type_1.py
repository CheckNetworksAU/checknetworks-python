from typing import Literal

CdrOriginType2Type1 = Literal['entra_otp']

CDR_ORIGIN_TYPE_2_TYPE_1_VALUES: set[CdrOriginType2Type1] = { 'entra_otp',  }

def check_cdr_origin_type_2_type_1(value: str) -> CdrOriginType2Type1:
    if value in CDR_ORIGIN_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_ORIGIN_TYPE_2_TYPE_1_VALUES!r}")
