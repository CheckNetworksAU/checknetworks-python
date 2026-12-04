from typing import Literal

NtdType = Literal['1_PORT', '4_PORT']

NTD_TYPE_VALUES: set[NtdType] = { '1_PORT', '4_PORT',  }

def check_ntd_type(value: str) -> NtdType:
    if value in NTD_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NTD_TYPE_VALUES!r}")
