from typing import Literal

EndUserTypeType2Type1 = Literal['Business', 'Residential']

END_USER_TYPE_TYPE_2_TYPE_1_VALUES: set[EndUserTypeType2Type1] = { 'Business', 'Residential',  }

def check_end_user_type_type_2_type_1(value: str) -> EndUserTypeType2Type1:
    if value in END_USER_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_TYPE_TYPE_2_TYPE_1_VALUES!r}")
