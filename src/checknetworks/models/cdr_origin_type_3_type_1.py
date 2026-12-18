from typing import Literal

CdrOriginType3Type1 = Literal['entra_otp']

CDR_ORIGIN_TYPE_3_TYPE_1_VALUES: set[CdrOriginType3Type1] = { 'entra_otp',  }

def check_cdr_origin_type_3_type_1(value: str) -> CdrOriginType3Type1:
    if value in CDR_ORIGIN_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_ORIGIN_TYPE_3_TYPE_1_VALUES!r}")
