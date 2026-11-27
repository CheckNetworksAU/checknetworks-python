from typing import Literal

CdrDirectionType1 = Literal['inbound', 'internal', 'outbound']

CDR_DIRECTION_TYPE_1_VALUES: set[CdrDirectionType1] = { 'inbound', 'internal', 'outbound',  }

def check_cdr_direction_type_1(value: str) -> CdrDirectionType1:
    if value in CDR_DIRECTION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_DIRECTION_TYPE_1_VALUES!r}")
