from typing import Literal

EndUserTypeType3Type1 = Literal['Business', 'Residential']

END_USER_TYPE_TYPE_3_TYPE_1_VALUES: set[EndUserTypeType3Type1] = { 'Business', 'Residential',  }

def check_end_user_type_type_3_type_1(value: str) -> EndUserTypeType3Type1:
    if value in END_USER_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_TYPE_TYPE_3_TYPE_1_VALUES!r}")
