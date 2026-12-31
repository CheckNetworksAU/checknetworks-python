from typing import Literal

EndUserEntityTypeType2Type1 = Literal['company', 'government', 'other', 'partnership', 'sole_trader', 'trust']

END_USER_ENTITY_TYPE_TYPE_2_TYPE_1_VALUES: set[EndUserEntityTypeType2Type1] = { 'company', 'government', 'other', 'partnership', 'sole_trader', 'trust',  }

def check_end_user_entity_type_type_2_type_1(value: str) -> EndUserEntityTypeType2Type1:
    if value in END_USER_ENTITY_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_ENTITY_TYPE_TYPE_2_TYPE_1_VALUES!r}")
