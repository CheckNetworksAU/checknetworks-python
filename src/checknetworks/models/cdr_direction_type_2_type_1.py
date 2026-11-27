from typing import Literal

CdrDirectionType2Type1 = Literal['inbound', 'internal', 'outbound']

CDR_DIRECTION_TYPE_2_TYPE_1_VALUES: set[CdrDirectionType2Type1] = { 'inbound', 'internal', 'outbound',  }

def check_cdr_direction_type_2_type_1(value: str) -> CdrDirectionType2Type1:
    if value in CDR_DIRECTION_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_DIRECTION_TYPE_2_TYPE_1_VALUES!r}")
