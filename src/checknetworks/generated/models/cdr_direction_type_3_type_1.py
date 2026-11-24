from typing import Literal

CdrDirectionType3Type1 = Literal['inbound', 'internal', 'outbound']

CDR_DIRECTION_TYPE_3_TYPE_1_VALUES: set[CdrDirectionType3Type1] = { 'inbound', 'internal', 'outbound',  }

def check_cdr_direction_type_3_type_1(value: str) -> CdrDirectionType3Type1:
    if value in CDR_DIRECTION_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_DIRECTION_TYPE_3_TYPE_1_VALUES!r}")
